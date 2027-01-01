"""Link options for long-form video sites: quality picker, MP3 only, subtitles, thumbnail.

Flow: the user sends a link from YouTube / Vimeo / Twitch / Facebook / OK / VK ->
the bot reads the video info (nothing is downloaded and no daily download is used) ->
it shows buttons. A video or MP3 download uses one of the user's daily downloads;
subtitles and thumbnails are free.

* YouTube is for Pro users only.
* Free users: up to FREE_MAX_HEIGHT (720p), Pro: up to PRO_MAX_HEIGHT (1080p) - see pro.py.
* If the file would be bigger than what the bot may send (50MB, or ~1.9GB for Pro on a
  local Bot API server) the quality is lowered automatically.
* If reading the info fails on a non-YouTube site, main.py's normal download flow takes over.
"""
import asyncio
import glob
import html
import os
import re
import secrets
import shutil
import tempfile
import time
from types import SimpleNamespace
from urllib.parse import quote, urlparse

import requests
import yt_dlp
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackQueryHandler
import i18n_extra

PICK_HOSTS = ("youtube.com", "youtu.be", "vimeo.com", "twitch.tv", "facebook.com", "fb.watch", "ok.ru", "vk.com")
LADDER = (144, 240, 360, 480, 720, 1080)
SUB_PRIORITY = ("en", "am", "ar")
TTL = 30 * 60          # a picker stays alive for 30 minutes
MAX_ITEMS = 6          # pickers remembered per user
INFO_TIMEOUT = 60      # seconds to read the video info

TX = {
    "am": {
        "checking": "🔎 <b>ሊንኩን እየፈተሽኩ ነው...</b>",
        "pick": "🎬 <b>{title}</b>\n⏱ {dur}\n\n<b>ጥራት ይምረጡ 👇</b>\n<i>ፋይሉ ከ {cap} ከበለጠ ጥራቱ በራሱ ይቀንሳል።</i>",
        "yt_pro": "▶️ <b>YouTube ማውረድ ለ Pro አባላት ብቻ ነው።</b>\n\n💎 Pro፦ HD ጥራት፣ ረጅም ቪድዮ እና ከፍ ያለ ዕለታዊ ገደብ።",
        "yt_fail": "⚠️ <b>YouTube አሁን መድረስ አልቻለም።</b>\n\nጥቂት ቆይተው ይሞክሩ። (ከዕለታዊ ገደብዎ ምንም አልተቀነሰም)",
        "live": "⚠️ <b>የቀጥታ ስርጭት ማውረድ አይቻልም።</b>",
        "too_long": "⚠️ <b>ቪድዮው ከ {mins} ደቂቃ ይረዝማል፤ ማውረድ አይቻልም።</b>",
        "expired": "⏳ ጊዜው አልፏል። ሊንኩን እንደገና ይላኩ።",
        "busy": "⏳ እየተሰራ ነው፣ ይጠብቁ።",
        "lock": "🔒 ከ {h}p በላይ ለ Pro አባላት ብቻ ነው።",
        "lock_msg": "💎 <b>HD ጥራት ለ Pro አባላት ነው።</b>",
        "lock_btn": "🔒 {h}p · Pro",
        "down": "ℹ️ <b>ፋይሉ ከ {cap} ስለሚበልጥ ወደ {h}p ዝቅ ተደርጓል።</b>",
        "too_big": "⚠️ <b>ፋይሉ ከ {cap} በላይ ነው፤ መላክ አይቻልም።</b>\n\nዝቅተኛ ጥራት ወይም MP3 ይምረጡ።",
        "no_subs": "ℹ️ ለዚህ ቋንቋ ንዑስ ጽሁፍ አልተገኘም።",
        "thumb_fail": "⚠️ ሽፋን ፎቶውን ማግኘት አልተቻለም።",
        "mp3": "🎵 MP3", "thumb": "🖼 ሽፋን ፎቶ", "cancel": "❌ ሰርዝ", "auto": "አውቶ",
    },
    "en": {
        "checking": "🔎 <b>Checking the link...</b>",
        "pick": "🎬 <b>{title}</b>\n⏱ {dur}\n\n<b>Choose a quality 👇</b>\n<i>If the file is bigger than {cap}, the quality is lowered automatically.</i>",
        "yt_pro": "▶️ <b>YouTube downloads are for Pro members only.</b>\n\n💎 Pro: HD quality, long videos and higher daily limits.",
        "yt_fail": "⚠️ <b>YouTube is not reachable right now.</b>\n\nPlease try again later. (Nothing was taken from your daily limit)",
        "live": "⚠️ <b>Live streams cannot be downloaded.</b>",
        "too_long": "⚠️ <b>This video is longer than {mins} minutes and cannot be downloaded.</b>",
        "expired": "⏳ Expired. Please send the link again.",
        "busy": "⏳ Already working, please wait.",
        "lock": "🔒 Qualities above {h}p are for Pro members only.",
        "lock_msg": "💎 <b>HD quality is for Pro members.</b>",
        "lock_btn": "🔒 {h}p · Pro",
        "down": "ℹ️ <b>The file is bigger than {cap}, so the quality was lowered to {h}p.</b>",
        "too_big": "⚠️ <b>The file is bigger than {cap} and cannot be sent.</b>\n\nChoose a lower quality or MP3.",
        "no_subs": "ℹ️ No subtitles were found for this language.",
        "thumb_fail": "⚠️ Could not get the thumbnail.",
        "mp3": "🎵 MP3", "thumb": "🖼 Thumbnail", "cancel": "❌ Cancel", "auto": "auto",
    },
    "ar": {
        "checking": "🔎 <b>جارٍ فحص الرابط...</b>",
        "pick": "🎬 <b>{title}</b>\n⏱ {dur}\n\n<b>اختر الجودة 👇</b>\n<i>إذا كان الملف أكبر من {cap} فسيتم خفض الجودة تلقائياً.</i>",
        "yt_pro": "▶️ <b>تحميل YouTube لمشتركي Pro فقط.</b>\n\n💎 Pro: جودة HD وفيديوهات طويلة وحدود يومية أعلى.",
        "yt_fail": "⚠️ <b>تعذر الوصول إلى YouTube الآن.</b>\n\nحاول لاحقاً. (لم يُخصم شيء من حدك اليومي)",
        "live": "⚠️ <b>لا يمكن تحميل البث المباشر.</b>",
        "too_long": "⚠️ <b>الفيديو أطول من {mins} دقيقة ولا يمكن تحميله.</b>",
        "expired": "⏳ انتهت الصلاحية. أعد إرسال الرابط.",
        "busy": "⏳ جارٍ العمل، يرجى الانتظار.",
        "lock": "🔒 الجودات فوق {h}p لمشتركي Pro فقط.",
        "lock_msg": "💎 <b>جودة HD لمشتركي Pro.</b>",
        "lock_btn": "🔒 {h}p · Pro",
        "down": "ℹ️ <b>الملف أكبر من {cap} لذلك تم خفض الجودة إلى {h}p.</b>",
        "too_big": "⚠️ <b>الملف أكبر من {cap} ولا يمكن إرساله.</b>\n\nاختر جودة أقل أو MP3.",
        "no_subs": "ℹ️ لم يتم العثور على ترجمة لهذه اللغة.",
        "thumb_fail": "⚠️ تعذر الحصول على الصورة المصغرة.",
        "mp3": "🎵 MP3", "thumb": "🖼 صورة مصغرة", "cancel": "❌ إلغاء", "auto": "تلقائي",
    },
}


# ------------------------------------------------------------------
# pure helpers (no Telegram, easy to test)
# ------------------------------------------------------------------
def _host(url):
    return (urlparse(url if "://" in url else "https://" + url).hostname or "").lower()


def needs_picker(url):
    h = _host(url)
    return any(h == d or h.endswith("." + d) for d in PICK_HOSTS)


def is_youtube(url):
    h = _host(url)
    return h == "youtu.be" or h == "youtube.com" or h.endswith(".youtube.com")


def fmt_size(n):
    mb = n / 1048576
    return f"{mb / 1024:.1f}GB" if mb >= 1024 else f"{max(1, round(mb))}MB"


def fmt_dur(sec):
    s = int(sec or 0)
    h, r = divmod(s, 3600)
    m, x = divmod(r, 60)
    return f"{h}:{m:02d}:{x:02d}" if h else f"{m}:{x:02d}"


def _size(f):
    return f.get("filesize") or f.get("filesize_approx") or 0


def pick_subs(info, limit=6):
    """[(yt-dlp language key, is_automatic)] - manual subtitles first; automatic ones only as a fallback."""
    manual = [k for k in (info.get("subtitles") or {}) if k != "live_chat"]

    def rank(k):
        base = k.split("-")[0]
        return (SUB_PRIORITY.index(base) if base in SUB_PRIORITY else 99, k)
    out = [(k, False) for k in sorted(manual, key=rank)[:limit]]
    if out:
        return out
    auto = info.get("automatic_captions") or {}
    keys = [k for k in auto if k.endswith("-orig")]
    if not keys:
        keys = [k for k in (info.get("language"), "en") if k and k in auto][:1]
    return [(k, True) for k in keys[:2]]


def pick_thumb(info):
    best, score = None, -1
    for t in info.get("thumbnails") or []:
        u = t.get("url") or ""
        if not u.startswith("http") or ".webp" in u:
            continue
        s = (t.get("width") or 0) * (t.get("height") or 0)
        if s > score:
            best, score = u, s
    return best or info.get("thumbnail")


def summarize(info):
    """Everything the picker needs, taken from yt-dlp's info dict."""
    fmts = info.get("formats") or []
    audio_sz = max([_size(f) for f in fmts if f.get("vcodec") == "none" and f.get("acodec") != "none"] or [0])
    sizes = {}
    for f in fmts:
        h = f.get("height")
        if not h or f.get("vcodec") == "none" or h > 1100:
            continue
        b = max([x for x in LADDER if x <= h] or [LADDER[0]])
        sz = _size(f)
        if sz and f.get("acodec") == "none":
            sz += audio_sz                       # video-only stream: the audio is added when merged
        if b not in sizes:
            sizes[b] = sz or None
        elif sz and sz > (sizes[b] or 0):
            sizes[b] = sz
    return {
        "title": (info.get("title") or "Video").strip(),
        "duration": info.get("duration") or 0,
        "sizes": sizes,
        "subs": pick_subs(info),
        "thumb": pick_thumb(info),
        "live": bool(info.get("is_live")),
    }


def fit_height(sizes, h, cap):
    """h itself, or the biggest lower quality whose estimated size fits `cap` bytes."""
    cands = sorted((b for b in sizes if b <= h), reverse=True)
    for b in cands:
        s = sizes.get(b)
        if s is None or s <= cap * 0.95:
            return b
    return cands[-1] if cands else h


def next_lower(sizes, h):
    lower = [b for b in sizes if b < h]
    return max(lower) if lower else None


def mp3_bitrate(duration, cap):
    """Highest MP3 bitrate (kbps) that keeps the file under `cap`; None = too long even at 64k."""
    if not duration:
        return 128
    for br in (192, 128, 96, 64):
        if duration * br * 125 <= cap * 0.95:
            return br
    return None


def video_format(h):
    # H.264 first: it plays everywhere in Telegram
    return (f"bv*[height<={h}][vcodec^=avc1]+ba[ext=m4a]/bv*[height<={h}]+ba/b[height<={h}]")


def safe_name(s, default="video"):
    return re.sub(r'[\\/:*?"<>|\r\n]+', " ", s or "").strip()[:60] or default


def find_file(folder, exts=None):
    try:
        names = [f for f in os.listdir(folder) if not f.endswith((".part", ".ytdl", ".temp"))]
    except FileNotFoundError:
        return None
    if exts:
        names = [f for f in names if f.lower().endswith(exts)]
    paths = [os.path.join(folder, f) for f in names]
    return max(paths, key=os.path.getsize) if paths else None


def B(text, data, style=None):
    kw = {"text": text, "callback_data": data}
    if style:
        kw["api_kwargs"] = {"style": style}
    return InlineKeyboardButton(**kw)


def build_kb(tok, ent, cap_h, T):
    rows, row = [], []
    for b in sorted(ent["sizes"]):
        if b > cap_h:
            continue
        s = ent["sizes"][b]
        row.append(B(f"🎬 {b}p" + (f" · {fmt_size(s)}" if s else ""), f"dlx:{tok}:v:{b}", "success"))
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    locked = [b for b in ent["sizes"] if cap_h < b <= 1080]
    if locked:
        rows.append([B(T["lock_btn"].format(h=max(locked)), f"dlx:{tok}:lock", "primary")])
    mp3 = T["mp3"]
    if ent["duration"]:
        mp3 += f" · ~{fmt_size(ent['duration'] * 128 * 125)}"
    rows.append([B(mp3, f"dlx:{tok}:a", "success"), B(T["thumb"], f"dlx:{tok}:t", "primary")])
    subs = [B(f"💬 {k}" + (f" ({T['auto']})" if auto else ""), f"dlx:{tok}:s:{i}", "primary")
            for i, (k, auto) in enumerate(ent["subs"])]
    for i in range(0, len(subs), 3):
        rows.append(subs[i:i + 3])
    rows.append([B(T["cancel"], f"dlx:{tok}:x", "danger")])
    return InlineKeyboardMarkup(rows)


def share_kb(bot_username, lang=None):
    link = quote(f"https://t.me/{bot_username}?start=share", safe="")
    text = quote(i18n_extra.x(lang, "share_text", "Try this awesome Downloader Bot!🔥"), safe="")
    return InlineKeyboardMarkup([[InlineKeyboardButton(i18n_extra.x(lang, "share_btn", "🔗 Share Bot 🚀"), url=f"https://t.me/share/url?url={link}&text={text}")]])


# ------------------------------------------------------------------
# yt-dlp work (blocking: always run through asyncio.to_thread)
# ------------------------------------------------------------------
def extract(base_opts, url):
    o = base_opts(url, os.path.join(tempfile.gettempdir(), "dlx_info.%(ext)s"))
    o.pop("format_sort", None)
    o.update({"format": "bestvideo*+bestaudio/best", "ignore_no_formats_error": True, "skip_download": True})
    with yt_dlp.YoutubeDL(o) as ydl:
        info = ydl.extract_info(url, download=False)
    if info and info.get("entries"):
        info = next((e for e in info["entries"] if e), None)
    if not info:
        raise RuntimeError("no info")
    return info


def download(base_opts, url, workdir, kind, h, br):
    tpl = os.path.join(workdir, "media.%(ext)s")

    def run(fallback):
        o = base_opts(url, tpl, fallback)
        o.pop("format_sort", None)
        if kind == "v":
            o["format"] = video_format(h)
            o["merge_output_format"] = "mp4"
        else:
            o["format"] = "bestaudio/best"
            o["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": str(br)}]
        with yt_dlp.YoutubeDL(o) as ydl:
            return ydl.extract_info(url, download=True)
    try:
        return run(False)
    except Exception as ex:
        if not is_youtube(url):
            raise
        print("Dlx primary failed, YouTube fallback:", ex)
        return run(True)


def subs_dl(base_opts, url, workdir, key, auto):
    o = base_opts(url, os.path.join(workdir, "sub.%(ext)s"))
    o.pop("format_sort", None)
    o.update({
        "skip_download": True, "format": "bestvideo*+bestaudio/best", "ignore_no_formats_error": True,
        "writesubtitles": not auto, "writeautomaticsub": auto, "subtitleslangs": [key],
        "subtitlesformat": "srt/vtt/best",
        "postprocessors": [{"key": "FFmpegSubtitlesConvertor", "format": "srt", "when": "before_dl"}],
    })
    with yt_dlp.YoutubeDL(o) as ydl:
        ydl.extract_info(url, download=True)


def fetch_bytes(url, limit=10 * 1024 * 1024):
    r = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    if len(r.content) > limit:
        raise RuntimeError("too big")
    return r.content


# ------------------------------------------------------------------
# Telegram part
# ------------------------------------------------------------------
def setup(application, deps):
    """deps: see DLX_DEPS in main.py. Returns an object with `.offer(update, context, url)`."""
    pro = deps.pro
    sem = {"info": None}
    SEND = dict(read_timeout=600, write_timeout=600, connect_timeout=30, pool_timeout=30)

    def lang_of(uid):
        lg = deps.get_lang(uid)
        return lg if lg in TX else "am"

    def T(uid, key, **kw):
        return TX[lang_of(uid)][key].format(**kw)

    async def edit(msg, text, kb=None):
        try:
            await msg.edit_text(text, parse_mode="HTML", reply_markup=kb)
        except Exception:
            pass

    async def delete(msg):
        try:
            await msg.delete()
        except Exception:
            pass

    def store(context):
        st = context.user_data.setdefault("dlx", {})
        now = time.time()
        for k in [k for k, v in st.items() if now - v["ts"] > TTL]:
            st.pop(k, None)
        while len(st) >= MAX_ITEMS:
            st.pop(min(st, key=lambda k: st[k]["ts"]), None)
        return st

    async def offer(update, context, url):
        """True = handled here (picker shown / blocked). False = main.py should download as usual."""
        msg = update.message
        uid = update.effective_user.id
        if not msg or not needs_picker(url):
            return False
        yt = is_youtube(url)
        try:
            if yt and not await asyncio.to_thread(pro.is_pro_sync, uid):
                await msg.reply_text(T(uid, "yt_pro"), parse_mode="HTML", reply_markup=deps.pro_kb())
                return True
            status = await msg.reply_text(T(uid, "checking"), parse_mode="HTML")
            try:
                if sem["info"] is None:
                    sem["info"] = asyncio.Semaphore(2)
                async with sem["info"]:
                    info = await asyncio.wait_for(asyncio.to_thread(extract, deps.base_opts, url), INFO_TIMEOUT)
            except Exception as ex:
                print("Dlx info failed:", ex)
                if yt:
                    await edit(status, T(uid, "yt_fail"))
                    return True
                await delete(status)
                return False
            s = summarize(info)
            if s["live"]:
                await edit(status, T(uid, "live"))
                return True
            maxs = await asyncio.to_thread(pro.dl_max_seconds, uid)
            if maxs and s["duration"] and s["duration"] > maxs:
                await edit(status, T(uid, "too_long", mins=maxs // 60))
                return True
            cap_h = (await asyncio.to_thread(pro.height_cap, uid)) or 99999
            upload_cap = await asyncio.to_thread(pro.max_upload, uid)
            ent = dict(s, url=url, ts=time.time(), busy=False)
            tok = secrets.token_hex(3)
            store(context)[tok] = ent
            text = T(uid, "pick", title=html.escape(s["title"][:120]), dur=fmt_dur(s["duration"]), cap=fmt_size(upload_cap))
            kb = build_kb(tok, ent, cap_h, TX[lang_of(uid)])
            try:
                await status.edit_text(text, parse_mode="HTML", reply_markup=kb)
            except Exception:
                await msg.reply_text(text, parse_mode="HTML", reply_markup=kb)
            return True
        except Exception as ex:
            print("Dlx offer error:", ex)
            return yt                      # YouTube must never fall into the old flow

    async def send_thumb(uid, chat_id, ent, context):
        try:
            data = await asyncio.to_thread(fetch_bytes, ent["thumb"])
            try:
                await context.bot.send_photo(chat_id, data, caption=ent["title"][:200], **SEND)
            except Exception:
                await context.bot.send_document(chat_id, data, filename="thumbnail.jpg", **SEND)
        except Exception as ex:
            print("Dlx thumb error:", ex)
            await context.bot.send_message(chat_id, T(uid, "thumb_fail"))

    async def send_subs(uid, chat_id, ent, idx, context):
        key, auto = ent["subs"][idx]
        workdir = tempfile.mkdtemp(prefix=f"dl_{uid}_")
        try:
            await asyncio.to_thread(subs_dl, deps.base_opts, ent["url"], workdir, key, auto)
            files = sorted(glob.glob(os.path.join(workdir, "*.srt"))) or sorted(glob.glob(os.path.join(workdir, "*.vtt")))
            if not files:
                await context.bot.send_message(chat_id, T(uid, "no_subs"))
                return
            for f in files[:2]:
                ext = os.path.splitext(f)[1]
                with open(f, "rb") as fh:
                    await context.bot.send_document(chat_id, fh, filename=f"{safe_name(ent['title'], 'subtitles')}.{key}{ext}", **SEND)
        except Exception as ex:
            print("Dlx subs error:", ex)
            await context.bot.send_message(chat_id, T(uid, "no_subs"))
        finally:
            shutil.rmtree(workdir, ignore_errors=True)

    async def send_media(uid, chat_id, ent, kind, h, context):
        url = ent["url"]
        if is_youtube(url) and not await asyncio.to_thread(pro.is_pro_sync, uid):
            await context.bot.send_message(chat_id, T(uid, "yt_pro"), parse_mode="HTML", reply_markup=deps.pro_kb())
            return
        upload_cap = await asyncio.to_thread(pro.max_upload, uid)
        cap_txt = fmt_size(upload_cap)
        use_h, br = h, None
        if kind == "v":
            cap_h = (await asyncio.to_thread(pro.height_cap, uid)) or 99999
            if h > cap_h or h not in ent["sizes"]:
                await context.bot.send_message(chat_id, T(uid, "lock_msg"), parse_mode="HTML", reply_markup=deps.pro_kb())
                return
            use_h = fit_height(ent["sizes"], h, upload_cap)
        else:
            br = mp3_bitrate(ent["duration"], upload_cap)
            if br is None:
                await context.bot.send_message(chat_id, T(uid, "too_big", cap=cap_txt), parse_mode="HTML")
                return
        if not await deps.take_quota(uid):
            await context.bot.send_message(
                chat_id, deps.get_trans(uid, "limit_reached").format(limit=await deps.limit_now(uid)),
                parse_mode="HTML", reply_markup=deps.pro_kb())
            return
        status = await context.bot.send_message(chat_id, deps.get_trans(uid, "loading"), parse_mode="HTML")
        if kind == "v" and use_h != h:
            await edit(status, T(uid, "down", cap=cap_txt, h=use_h))
        workdir = tempfile.mkdtemp(prefix=f"dl_{uid}_")      # main() removes leftovers on restart
        outcome, info, path = "fail", None, None
        try:
            async with deps.slot(uid):
                cur, tries = use_h, 0
                while True:
                    info = await asyncio.to_thread(download, deps.base_opts, url, workdir, kind, cur, br)
                    path = find_file(workdir, (".mp3",) if kind == "a" else None)
                    if kind != "v" or not path or os.path.getsize(path) <= upload_cap or tries >= 2:
                        break
                    nxt = next_lower(ent["sizes"], cur)
                    if nxt is None:
                        break
                    os.remove(path)
                    cur, tries = nxt, tries + 1
            if not path:
                raise RuntimeError("no file")
            if os.path.getsize(path) > upload_cap:
                outcome = "big"
            else:
                await context.bot.send_chat_action(chat_id, "upload_document")
                bot_username = deps.bot_username(context)
                title = (info or {}).get("title") or ent["title"]
                dur = int((info or {}).get("duration") or ent["duration"] or 0) or None
                kb = share_kb(bot_username, lang_of(uid))
                with open(path, "rb") as fh:
                    if kind == "a":
                        await context.bot.send_audio(
                            chat_id, fh, title=title[:64], performer="🎧 Mame Posts Bot",
                            filename=f"{safe_name(title, 'audio')}.mp3", duration=dur, reply_markup=kb, parse_mode="HTML",
                            caption=deps.get_trans(uid, "video_converted").format(bot_username=bot_username), **SEND)
                    else:
                        caption = deps.get_trans(uid, "video_downloaded").format(bot_username=bot_username)
                        try:
                            await context.bot.send_video(
                                chat_id, fh, caption=caption, parse_mode="HTML", supports_streaming=True, duration=dur,
                                width=(info or {}).get("width"), height=(info or {}).get("height"), reply_markup=kb, **SEND)
                        except Exception as ex:
                            print("Dlx send_video failed, document fallback:", ex)
                            fh.seek(0)
                            await context.bot.send_document(
                                chat_id, fh, filename=f"{safe_name(title)}.mp4", caption=caption,
                                parse_mode="HTML", reply_markup=kb, **SEND)
                outcome = "ok"
        except Exception as ex:
            print("Dlx download error:", ex)
        finally:
            shutil.rmtree(workdir, ignore_errors=True)
        if outcome == "ok":
            await deps.count_stat(uid, "converts" if kind == "a" else "downloads", url)
            await delete(status)
            return
        await deps.refund_quota(uid)
        if outcome == "big":
            await edit(status, T(uid, "too_big", cap=cap_txt))
        else:
            await edit(status, deps.get_trans(uid, "fail_download"))

    async def on_pick(update, context):
        q = update.callback_query
        uid = q.from_user.id
        parts = q.data.split(":")
        tok, kind = parts[1], parts[2]
        arg = parts[3] if len(parts) > 3 else ""
        st = context.user_data.get("dlx", {})
        ent = st.get(tok)
        if kind == "x":
            st.pop(tok, None)
            await q.answer()
            await delete(q.message)
            return
        if not ent or time.time() - ent["ts"] > TTL:
            await q.answer(T(uid, "expired"), show_alert=True)
            return
        if kind == "lock":
            cap_h = (await asyncio.to_thread(pro.height_cap, uid)) or 99999
            await q.answer(T(uid, "lock", h=cap_h), show_alert=True)
            await q.message.reply_text(T(uid, "lock_msg"), parse_mode="HTML", reply_markup=deps.pro_kb())
            return
        if ent["busy"]:
            await q.answer(T(uid, "busy"))
            return
        await q.answer()
        ent["busy"] = True
        chat_id = q.message.chat_id
        try:
            if kind == "t":
                await send_thumb(uid, chat_id, ent, context)
            elif kind == "s" and arg.isdigit() and int(arg) < len(ent["subs"]):
                await send_subs(uid, chat_id, ent, int(arg), context)
            elif kind == "v" and arg.isdigit():
                await send_media(uid, chat_id, ent, "v", int(arg), context)
            elif kind == "a":
                await send_media(uid, chat_id, ent, "a", 0, context)
        except Exception as ex:
            print("Dlx pick error:", ex)
        finally:
            ent["busy"] = False

    application.add_handler(
        CallbackQueryHandler(on_pick, pattern=r"^dlx:[0-9a-f]{6}:(v:\d+|a|t|s:\d+|x|lock)$", block=False), group=-2)
    return SimpleNamespace(offer=offer)
