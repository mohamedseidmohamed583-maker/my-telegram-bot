"""Other services for the @mame_posts bot.

* "Other services" sub-menu (more services can be added here later)
* Photo -> PDF   (up to 10 photos, "original quality" or "scan" look)
* Daily gift     (+2 extra downloads every day, +10 more on every 7th day in a row)

Nothing the user sends is stored: only Telegram file ids are kept in memory while the
user is collecting photos; the photos are downloaded when the PDF is made and thrown
away right after.
"""
import asyncio
import html
import io
import os
import random
import re
import shutil
import subprocess
import tempfile
import time
from datetime import timedelta
from urllib.parse import quote

try:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
    HAVE_PIL = True
except ImportError:             # Pillow missing -> only the PDF tool is switched off, the bot keeps running
    HAVE_PIL = False
    print("⚠️ Pillow is not installed: add 'pillow' to requirements.txt to enable Photo -> PDF")
try:
    import segno
    HAVE_QR = True
except ImportError:             # segno missing -> only the QR button is hidden, the bot keeps running
    HAVE_QR = False
    print("⚠️ segno is not installed: add 'segno' to requirements.txt to enable the QR Code maker")
from telegram import InlineKeyboardMarkup
from telegram.ext import ApplicationHandlerStop, CallbackQueryHandler, CommandHandler, MessageHandler, filters

from growth import Bt, attempt, bump_stat, eat_day, utcnow
import pro

MAX_PHOTOS = int(os.environ.get("PDF_MAX_PHOTOS", "10"))
PDF_DAILY = int(os.environ.get("PDF_DAILY_LIMIT", "5"))
PDF_TTL = 30 * 60                       # a half finished PDF is forgotten after 30 minutes
MAX_FILE = 20 * 1024 * 1024             # Telegram bots cannot download bigger files
MAX_PDF = 49 * 1024 * 1024              # Telegram bots cannot upload bigger files
DAILY_LIMIT = int(os.environ.get("DAILY_LIMIT", "10"))
GIFT_BONUS = int(os.environ.get("GIFT_BONUS", "2"))
VM_DAILY = int(os.environ.get("VOICE_DAILY_LIMIT", "15"))     # Voice <-> MP3 conversions per user per day
VM_TTL = 30 * 60
VM_MAX_MIN = int(os.environ.get("VOICE_MAX_MINUTES", "10"))      # longest audio we convert
STREAK_BONUS = int(os.environ.get("GIFT_STREAK_BONUS", "10"))
STREAK_DAYS = 7
QR_DAILY = int(os.environ.get("QR_DAILY_LIMIT", "20"))          # QR codes per user per day
QR_MAX = int(os.environ.get("QR_MAX_CHARS", "300"))             # longest text we accept
QR_TTL = 30 * 60
STK_DAILY = int(os.environ.get("STICKER_DAILY_LIMIT", "20"))     # photo -> sticker per user per day
STK_TTL = 30 * 60
CUT_DAILY = int(os.environ.get("CUT_DAILY_LIMIT", "15"))          # audio cuts per user per day
CUT_TTL = 30 * 60
CUT_IOS_MAX = 40                                                  # iPhone ringtones: 40 seconds at most
# Help center (FAQ): topic ids in the order they appear, and the tool each topic can open
FAQ_IDS = ["dl", "v2a", "ads", "pdf", "fancy", "vm", "cut", "qr", "stk", "gift", "inv", "add", "help"]
FAQ_ICON = {"dl": "dl_ic", "v2a": "v2a_ic", "ads": "ads_ic", "pdf": "photo", "fancy": "pen", "vm": "mic1",
            "cut": "cut_btn", "qr": "qr_cam", "stk": "art", "gift": "gift", "inv": "inv_ic", "add": "add_ic",
            "help": "faq_tv"}
FAQ_TRY = {"ads": "cmd_order", "pdf": "pdf_start", "fancy": "fancy_start", "vm": "vm_start", "cut": "cut_start",
           "qr": "qr_start", "stk": "stk_start", "gift": "cmd_gift", "inv": "cmd_invite"}
CUT_AUDIO_EXT = (".mp3", ".m4a", ".wav", ".ogg", ".oga", ".opus", ".flac", ".aac", ".wma", ".amr")
STK_MAX_BYTES = 500 * 1024                                       # Telegram: static sticker <= 512 KB
QR_COLORS = {"k": "#000000", "b": "#0b3d91", "g": "#0a6b2f", "r": "#b3001b"}

# ---------------- premium emoji ----------------
EM = {
    "svc": ("5305677335310147047", "🙂"),
    "photo": ("5257974976094412956", "🖼"),
    "pdf": ("5258477770735885832", "📄"),
    "trash": ("5258130763148172425", "🗑"),
    "cross": ("5260342697075416641", "❌"),
    "wait": ("6050887597486513073", "⏳"),
    "done": ("5305749202997911340", "✔️"),
    "again": ("6005843436479975944", "🔁"),
    "link": ("5042101437237036298", "🔗"),
    "rocket": ("5379614492936122870", "🚀"),
    "gift": ("5041975203853239332", "🎁"),
    "ok": ("5260463209562776385", "✅"),
    "pen": ("5305789043114549850", "✍️"),
    "art": ("5904516155715883760", "🎨"),
    "hundred": ("5042297717242463211", "💯"),
    "mic1": ("5321004106494526877", "🎤"),
    "mic2": ("5990251773187593445", "🎤"),
    "hp": ("5307705891313721642", "🎧"),
    "qr_cam": ("5884290437459480896", "📸"),     # button icon
    "qr_tv": ("5373330964372004748", "📺"),      # title
    "cut_btn": ("5318804172705910750", "✂️"),    # Audio cutter button icon
    "cut_tv": ("5039771357349413873", "🎶"),     # Audio cutter title
    "faq_tv": ("5301138602850267819", "🆘"),      # Help center title
    "dl_ic": ("5305466057278923962", "📥"),      # FAQ: downloads
    "v2a_ic": ("5305289658677108341", "📹"),     # FAQ: video -> audio
    "ads_ic": ("5267442591548320083", "📢"),     # FAQ: advertising (same icon as the main menu button)
    "inv_ic": ("5782917763186037361", "👥"),     # FAQ: invite friends (same icon as the main menu button)
    "add_ic": ("5305545479814161889", "➕"),     # FAQ: add the bot (same icon as the main menu button)
    "n1": ("5249495615435448837", "1️⃣"),
    "n2": ("5249127583982824805", "2️⃣"),
    "n3": ("5249246039180846362", "3️⃣"),
    "n4": ("5249153972261889340", "4️⃣"),
    "warn": ("5039665997506675838", "⚠️"),
    "clip": ("5197269100878907942", "📋"),
    "cal": ("5287606810168028257", "📅"),
    "bulb": ("5783007540887425475", "💡"),
    "lock": ("5305439862273383192", "🔒"),
    "fire": ("5039644681583985437", "🔥"),
    "chat": ("5040036030414062506", "💬"),
}
ICON = {k: v[0] for k, v in EM.items()}
ICON["back"] = "5248948801674159296"


def em(key):
    cid, ch = EM[key]
    if not cid:
        return ch
    return f'<tg-emoji emoji-id="{cid}">{ch}</tg-emoji>'


EMJ = {k: em(k) for k in EM}

# ---------------- Audio cutter engine ----------------
def parse_clock(tok):
    """'45' / '12.5' / '1:05' / '1:02:03' -> seconds (None when it is not a time)"""
    tok = (tok or "").strip().replace(",", ".")
    if re.fullmatch(r"\d+(?:\.\d+)?", tok):
        return float(tok)
    m = re.fullmatch(r"(?:(\d{1,2}):)?(\d{1,2}):(\d{1,2}(?:\.\d+)?)", tok)
    if not m:
        return None
    h, mi, sec = int(m.group(1) or 0), int(m.group(2)), float(m.group(3))
    if sec >= 60 or (m.group(1) is not None and mi >= 60):
        return None
    return h * 3600 + mi * 60 + sec


def parse_range(text):
    """'0:10-0:40', '10-40', '10 40', '1:05 to 2:00' -> (10.0, 40.0).  A single time '30' = the first 30 seconds."""
    t = (text or "").strip().replace("–", "-").replace("—", "-").replace("→", "-")
    m = (re.fullmatch(r"(\S+?)\s*(?:-|\.\.|to)\s*(\S+)", t, re.I)
         or re.fullmatch(r"(\S+)\s+(\S+)", t))
    if m:
        a, b = parse_clock(m.group(1)), parse_clock(m.group(2))
    else:
        a, b = 0.0, parse_clock(t)
    return (a, b) if a is not None and b is not None else None


def fmt_t(sec):
    sec = float(sec)
    h, rest = divmod(sec, 3600)
    m, sc = divmod(rest, 60)
    sc_txt = f"{int(sc):02d}" if abs(sc - round(sc)) < 0.05 else f"{sc:04.1f}"
    if sc_txt == "60":
        sc_txt, m = "00", m + 1
    return f"{int(h)}:{int(m):02d}:{sc_txt}" if h else f"{int(m)}:{sc_txt}"


class CutOutOfRange(Exception):
    def __init__(self, total):
        self.total = total


def cut_audio(data, a, b, make_m4r=False):
    """Blocking (use asyncio.to_thread): cuts [a, b] seconds out of `data`.
    Returns MP3 bytes, or M4R (AAC for iPhone ringtones) bytes when make_m4r is True."""
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    folder = tempfile.mkdtemp(prefix="cut_")
    try:
        src = os.path.join(folder, "in.bin")
        dst = os.path.join(folder, "out.m4r" if make_m4r else "out.mp3")
        with open(src, "wb") as f:
            f.write(data)
        total = _audio_duration(src)
        if total and b > total + 1:
            raise CutOutOfRange(total)
        if make_m4r:
            cmd = [ffmpeg, "-y", "-i", src, "-vn", "-map_metadata", "-1", "-c:a", "aac", "-b:a", "128k",
                   "-f", "ipod", dst]
        else:
            cmd = [ffmpeg, "-y", "-ss", f"{a:.3f}", "-i", src, "-t", f"{b - a:.3f}", "-vn", "-map_metadata", "-1",
                   "-acodec", "libmp3lame", "-b:a", "192k", dst]
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
        if res.returncode != 0 or not os.path.exists(dst) or os.path.getsize(dst) == 0:
            raise RuntimeError("ffmpeg failed")
        with open(dst, "rb") as f:
            return f.read()
    finally:
        shutil.rmtree(folder, ignore_errors=True)


# ---------------- Sticker engine ----------------
def make_sticker(blob, style):
    """photo bytes -> 512px WebP (one side exactly 512, <= 500 KB). style: full | square | round"""
    im = Image.open(io.BytesIO(blob))
    im = ImageOps.exif_transpose(im)
    im = im.convert("RGBA")
    if style == "full":
        w, h = im.size
        k = 512 / max(w, h)
        im = im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS)
    else:
        im = ImageOps.fit(im, (512, 512), Image.LANCZOS)
        if style == "round":
            mask = Image.new("L", (512 * 4, 512 * 4), 0)           # drawn 4x bigger -> smooth edge
            ImageDraw.Draw(mask).ellipse((0, 0, 512 * 4 - 1, 512 * 4 - 1), fill=255)
            mask = mask.resize((512, 512), Image.LANCZOS)
            im.putalpha(ImageChops.multiply(im.getchannel("A"), mask))
    out = b""
    for quality in (92, 85, 75, 65, 50, 35):
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=quality, method=4)
        out = buf.getvalue()
        if len(out) <= STK_MAX_BYTES:
            break
    return out


# ---------------- QR engine ----------------
def _wifi_esc(v):
    return re.sub(r'([\\;,:"])', r"\\\1", v)


def wifi_payload(ssid, password):
    if password:
        return f"WIFI:T:WPA;S:{_wifi_esc(ssid)};P:{_wifi_esc(password)};;"
    return f"WIFI:T:nopass;S:{_wifi_esc(ssid)};;"


def parse_phone(text):
    """'+251 91 123 4567' -> '+251911234567'  (None when it is not a phone number)"""
    t = re.sub(r"[\s\-().]", "", text or "")
    return t if re.fullmatch(r"\+?\d{5,15}", t) else None


def parse_wa(text):
    """International digits for wa.me. Ethiopian local numbers (09.. / 07..) are converted to 251.."""
    t = parse_phone(text)
    if not t:
        return None
    t = t.lstrip("+")
    if len(t) == 10 and t[0] == "0" and t[1] in "97":
        t = "251" + t[1:]
    return t if 8 <= len(t) <= 15 else None


def parse_tg(text):
    t = (text or "").strip()
    m = re.fullmatch(r"(?:https?://)?(?:www\.)?(?:t\.me|telegram\.me)/([A-Za-z0-9_+/]{3,64})/?", t, re.I)
    if m:
        return "https://t.me/" + m.group(1)
    m = re.fullmatch(r"@?([A-Za-z][A-Za-z0-9_]{4,31})", t)
    return "https://t.me/" + m.group(1) if m else None


def make_qr_png(data, color):
    buf = io.BytesIO()
    segno.make(data, error="m", micro=False).save(buf, kind="png", scale=12, border=4,
                                                  dark=color, light="#ffffff")
    return buf.getvalue()


# ---------------- Fancy Text engine ----------------
FANCY_MAX = int(os.environ.get("FANCY_MAX", "40"))      # longest text we accept
FANCY_TTL = 30 * 60
_UP = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_LO = "abcdefghijklmnopqrstuvwxyz"
_DG = "0123456789"


def _mk(up=None, lo=None, dg=None, exc=None, upper_only=False):
    m = {}
    for i, c in enumerate(_UP):
        if up is not None:
            m[c] = chr(up + i)
    for i, c in enumerate(_LO):
        if lo is not None:
            m[c] = chr(lo + i)
        elif up is not None and upper_only:
            m[c] = chr(up + i)
    if dg is not None:
        for i, c in enumerate(_DG):
            m[c] = chr(dg + i)
    m.update(exc or {})
    return m


_SMALL = dict(zip(_LO, "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ"))
_SMALL.update({k.upper(): v for k, v in _SMALL.items()})
_MIX = dict(zip(_LO, "αв¢∂єƒgнιנкℓмησρqя" + "ѕтυνωχуz"))
_MIX.update({k.upper(): v for k, v in _MIX.items()})
_CIRCLE_DIGITS = {"0": "\u24ea", **{str(i): chr(0x2460 + i - 1) for i in range(1, 10)}}

_STYLES = [
    _mk(0x1D4D0, 0x1D4EA),                                                      # 𝓜𝓪𝓶𝓮
    _mk(0x1D400, 0x1D41A, 0x1D7CE),                                             # 𝐌𝐚𝐦𝐞
    _mk(0x1D434, 0x1D44E, None, {"h": "\u210e"}),                               # 𝑀𝑎𝑚𝑒
    _mk(0x1D468, 0x1D482),                                                      # 𝑴𝒂𝒎𝒆
    _mk(0x1D538, 0x1D552, 0x1D7D8, {"C": "\u2102", "H": "\u210d", "N": "\u2115", "P": "\u2119",
                                    "Q": "\u211a", "R": "\u211d", "Z": "\u2124"}),   # 𝕄𝕒𝕞𝕖
    _mk(0x1D504, 0x1D51E, None, {"C": "\u212d", "H": "\u210c", "I": "\u2111", "R": "\u211c",
                                 "Z": "\u2128"}),                                # 𝔐𝔞𝔪𝔢
    _mk(0x1D56C, 0x1D586),                                                      # 𝕸𝖆𝖒𝖊
    _mk(0x1D5D4, 0x1D5EE, 0x1D7EC),                                             # 𝗠𝗮𝗺𝗲
    _mk(0x1D608, 0x1D622),                                                      # 𝘔𝘢𝘮𝘦
    _mk(0x1D670, 0x1D68A, 0x1D7F6),                                             # 𝙼𝚊𝚖𝚎
    _SMALL,                                                                     # ᴍᴀᴍᴇ
    _MIX,                                                                       # мαмє
    _mk(0x24B6, 0x24D0, None, _CIRCLE_DIGITS),                                  # Ⓜⓐⓜⓔ
    _mk(0x1F150, upper_only=True),                                              # 🅜🅐🅜🅔
    _mk(0x1F130, upper_only=True),                                              # 🄼🄰🄼🄴
    _mk(0x1F170, upper_only=True),                                              # 🅼🅰🅼🅴
    _mk(0xFF21, 0xFF41, 0xFF10, {" ": "\u3000"}),                               # Ｍａｍｅ
]
_DECOS = ["★彡 {t} 彡★", "『 {t} 』", "「 {t} 」", "✨ {t} ✨", "ღ {t} ღ", "⚡ {t} ⚡", "🔥 {t} 🔥", "•°•{t}•°•"]


def fancy_lines(text):
    """-> (has_latin, [styled strings]).  Latin styles only change A-Z a-z 0-9;
    underline, strike-through and the decorations work for ANY text (also Amharic)."""
    latin = bool(re.search(r"[A-Za-z0-9]", text))
    out = []
    if latin:
        out += ["".join(m.get(ch, ch) for ch in text) for m in _STYLES]
    out.append("".join(ch if ch.isspace() else ch + "\u0332" for ch in text))
    out.append("".join(ch if ch.isspace() else ch + "\u0336" for ch in text))
    out += [d.replace("{t}", text) for d in _DECOS]
    seen, uniq = set(), []
    for x in out:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    return latin, uniq


# ---------------- Voice <-> MP3 converter ----------------
_vm_sem = None
VM_AUDIO_EXT = (".mp3", ".m4a", ".wav", ".ogg", ".oga", ".opus", ".flac", ".aac", ".wma", ".amr")


def vm_semaphore():
    global _vm_sem
    if _vm_sem is None:
        _vm_sem = asyncio.Semaphore(3)         # at most 3 conversions at the same time
    return _vm_sem


def clean_name(text):
    name = re.sub(r'[\\/:*?"<>|\r\n\t]+', " ", text or "")
    name = re.sub(r"\s+", " ", name).strip()
    name = re.sub(r"(?i)\.mp3$", "", name).strip(" .")
    return name[:60]


def random_name():
    return f"Audio_{eat_day().replace('-', '')}_{random.randint(1000, 9999)}"


class AudioTooManyMinutes(Exception):
    """The audio is longer than VOICE_MAX_MINUTES."""


class AudioTooLong(Exception):
    """The converted file would be bigger than Telegram lets a bot send (50MB)."""


MAX_SEND = 45 * 1024 * 1024          # a bot can send up to 50MB; keep a safety margin


def _audio_duration(path):
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return None
    try:
        r = subprocess.run([ffprobe, "-v", "error", "-show_entries", "format=duration", "-of",
                            "default=nw=1:nk=1", path], capture_output=True, text=True, timeout=60)
        return float(r.stdout.strip())
    except Exception:
        return None


def convert_audio(data, kind, dur_hint=None, max_min=None, max_send=None):
    """kind 'to_mp3' (voice message -> MP3 file) or 'to_voice' (MP3/audio file -> voice message).
    Blocking: run it with asyncio.to_thread. Returns the converted bytes.
    There is no length limit; the MP3 bitrate shrinks for very long audio so the result stays sendable."""
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    folder = tempfile.mkdtemp(prefix="vm_")
    try:
        src = os.path.join(folder, "in.bin")
        dst = os.path.join(folder, "out." + ("mp3" if kind == "to_mp3" else "ogg"))
        with open(src, "wb") as f:
            f.write(data)
        total = _audio_duration(src) or dur_hint
        if total and float(total) > (max_min or VM_MAX_MIN) * 60 + 2:
            raise AudioTooManyMinutes()
        if kind == "to_mp3":
            dur = _audio_duration(src) or dur_hint
            br = 128
            if dur:
                for cand in (128, 96, 64, 48, 32):
                    if float(dur) * cand * 1000 / 8 <= (max_send or MAX_SEND):
                        br = cand
                        break
                else:
                    raise AudioTooLong()
            cmd = [ffmpeg, "-y", "-i", src, "-vn", "-acodec", "libmp3lame", "-b:a", f"{br}k", dst]
        else:   # Telegram shows a real voice message only for OPUS inside OGG
            cmd = [ffmpeg, "-y", "-i", src, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "libopus",
                   "-b:a", "32k", "-application", "voip", "-f", "ogg", dst]
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900)
        if res.returncode != 0 or not os.path.exists(dst) or os.path.getsize(dst) == 0:
            raise RuntimeError("ffmpeg failed")
        if os.path.getsize(dst) > (max_send or 49 * 1024 * 1024):
            raise AudioTooLong()
        with open(dst, "rb") as f:
            return f.read()
    finally:
        shutil.rmtree(folder, ignore_errors=True)


# ---------------- texts (all bold, 3 languages) ----------------
TX = {
    "am": {
        "svc_title": "{svc} <b>ሌሎች አገልግሎቶች</b>\n\n<b>የሚፈልጉትን አገልግሎት ይምረጡ፦</b>",
        "svc_pdf": "ፎቶ ➝ PDF",
        "svc_vm": "ድምጽ ⇄ MP3 | Voice ⇄ MP3",
        "svc_qr": "QR ኮድ መስሪያ | QR Code",
        "qr_title": "{qr_tv} <b>QR ኮድ መስሪያ</b>\n\n<b>የ QR አይነት ይምረጡ፦</b>",
        "qr_t_link": "🔗 ሊንክ ወይም ጽሑፍ", "qr_t_wifi": "📶 Wi-Fi", "qr_t_phone": "📞 ስልክ ቁጥር",
        "qr_t_wa": "💬 WhatsApp", "qr_t_tg": "✈️ Telegram",
        "qr_ask_link": "{pen} <b>ሊንክ ወይም ጽሑፍ ይጻፉ፦</b>\n\n<b>ከፍተኛ {max} ፊደል።</b>",
        "qr_ask_wifi": "{pen} <b>የ Wi-Fi ስም (SSID) ይጻፉ፦</b>",
        "qr_ask_pass": ("{pen} <b>የ Wi-Fi ይለፍ ቃል ይጻፉ፦</b>\n\n"
                        "<b>ክፍት (ያለ ይለፍ ቃል) ከሆነ - ይጻፉ።</b>\n"
                        "<b>🔒 የይለፍ ቃሉ አይቀመጥም፤ መልዕክቱንም ቦቱ ይሰርዛል።</b>"),
        "qr_ask_phone": "{pen} <b>ስልክ ቁጥር ይጻፉ፦</b>\n\n<b>ምሳሌ፦ +251911234567</b>",
        "qr_ask_wa": ("{pen} <b>የ WhatsApp ቁጥር ይጻፉ፦</b>\n\n"
                      "<b>ምሳሌ፦ +251911234567 ወይም 0911234567</b>"),
        "qr_ask_tg": "{pen} <b>የ Telegram @username ወይም t.me ሊንክ ይጻፉ፦</b>\n\n<b>ምሳሌ፦ @mame_posts</b>",
        "qr_long": "{cross} <b>ጽሑፉ ረጅም ነው፤ ከፍተኛው {max} ፊደል ነው።</b>",
        "qr_bad_wifi": "{cross} <b>ስሙ ባዶ ወይም ከ 32 ፊደል በላይ ነው።</b>",
        "qr_bad_pass": "{cross} <b>የይለፍ ቃል ከ 8 እስከ 63 ፊደል መሆን አለበት (ክፍት ከሆነ - ይጻፉ)።</b>",
        "qr_bad_phone": "{cross} <b>ትክክለኛ ስልክ ቁጥር አይደለም። ደግመው ይጻፉ።</b>",
        "qr_bad_tg": "{cross} <b>ትክክለኛ @username ወይም t.me ሊንክ አይደለም። ደግመው ይጻፉ።</b>",
        "qr_color": "{art} <b>የ QR ቀለም ይምረጡ፦</b>",
        "qr_c_k": "⚫ ጥቁር", "qr_c_b": "🔵 ሰማያዊ", "qr_c_g": "🟢 አረንጓዴ", "qr_c_r": "🔴 ቀይ",
        "qr_making": "{wait} <b>እየተሰራ ነው...</b>",
        "qr_done": "{done} <b>QR ኮድዎ ዝግጁ ነው</b> @{bot}\n\n<b>⚠️ ሊንክ ከመቃኘትዎ በፊት ያረጋግጡ።</b>",
        "qr_b_file": "📎 እንደ ፋይል (ጥራቱ ይጠበቃል)", "qr_b_again": "አዲስ QR",
        "qr_limit": "{cross} <b>ዛሬ የሚፈቀደውን {limit} QR ጨርሰዋል። ነገ እንደገና ይሞክሩ።</b>",
        "qr_fail": "{cross} <b>QR መስራት አልተቻለም። እንደገና ይሞክሩ።</b>",
        "svc_stk": "ፎቶ ➝ ስቲከር | Sticker",
        "stk_intro": ("{art} <b>ፎቶ ➝ ስቲከር</b>\n\n"
                      "<b>ፎቶ ይላኩ፤ ወደ ስቲከር (512px WebP) እቀይረዋለሁ።</b>\n\n"
                      "<b>ፎቶው ከ 20MB መብለጥ የለበትም።</b>"),
        "stk_style": "{art} <b>የስቲከሩን ቅርጽ ይምረጡ፦</b>",
        "stk_s_full": "🖼 ሙሉ ፎቶ", "stk_s_square": "⬛ ካሬ", "stk_s_round": "⭕ ክብ",
        "stk_making": "{wait} <b>እየተሰራ ነው...</b>",
        "stk_done": ("{done} <b>ስቲከርዎ ዝግጁ ነው</b> @{bot}\n\n"
                     "<b>💡 ወደ ራስዎ ስቲከር ጥቅል ለመጨመር «እንደ ፋይል» ይጫኑና ለ @Stickers ይላኩ።</b>"),
        "stk_b_file": "📎 እንደ ፋይል (ለ @Stickers)", "stk_b_again": "አዲስ ስቲከር",
        "stk_big": "{cross} <b>ፎቶው ከ 20MB በላይ ነው፤ ትንሽ ፎቶ ይላኩ።</b>",
        "stk_limit": "{cross} <b>ዛሬ የሚፈቀደውን {limit} ስቲከር ጨርሰዋል። ነገ እንደገና ይሞክሩ።</b>",
        "stk_fail": "{cross} <b>ስቲከር መስራት አልተቻለም። ሌላ ፎቶ ይሞክሩ።</b>",
        "svc_cut": "ድምጽ መቁረጫ | Audio Cutter 🎧",
        "cut_intro": ("{cut_tv} <b>ድምጽ መቁረጫ | Ringtone</b>\n\n"
                      "<b>MP3፣ ኦዲዮ ፋይል ወይም የድምጽ መልዕክት (Voice) ይላኩ፤ የፈለጉትን ክፍል ቆርጬ እመልሳለሁ።</b>\n\n"
                      "<b>ከፍተኛ {mb}MB እና {mins} ደቂቃ።</b>"),
        "cut_len": " (ርዝመት {t})",
        "cut_ask": ("{ok} <b>ፋይሉ ደርሷል{len}።</b>\n\n"
                    "{pen} <b>የሚቆረጠውን ክፍል ይጻፉ (ከ - እስከ)፦</b>\n"
                    "<b>ምሳሌ፦ 0:10-0:40 ወይም 10-40</b>\n"
                    "<b>አንድ ቁጥር ብቻ (ለምሳሌ 30) ከመጀመሪያው 30 ሰከንድ ይቆርጣል።</b>"),
        "cut_bad": "{cross} <b>ትክክል አይደለም። እንዲህ ይጻፉ፦ 0:10-0:40 ወይም 10-40</b>",
        "cut_order": "{cross} <b>መጨረሻው ከመጀመሪያው በኋላ መሆን አለበት፤ ቢያንስ 1 ሰከንድ።</b>",
        "cut_out": "{cross} <b>መጨረሻው ከፋይሉ ርዝመት ({t}) በላይ ነው። ደግመው ይጻፉ።</b>",
        "cut_maxlen": "{cross} <b>የተቆረጠው ክፍል ከ {mins} ደቂቃ መብለጥ የለበትም።</b>",
        "cut_big": "{cross} <b>ፋይሉ ከ {mb}MB በላይ ነው፤ ትንሽ ፋይል ይላኩ።</b>",
        "cut_long": "{cross} <b>ከፍተኛው ርዝመት {mins} ደቂቃ ነው።</b>",
        "cut_making": "{wait} <b>እየተቆረጠ ነው...</b>",
        "cut_done": "{done} <b>የተቆረጠው ክፍል ዝግጁ ነው</b> ({a} – {b}) @{bot}",
        "cut_b_more": "✂️ ሌላ ክፍል ቁረጥ", "cut_b_ios": "📱 ለ iPhone Ringtone (.m4r)", "cut_b_again": "አዲስ ፋይል",
        "cut_limit": "{cross} <b>ዛሬ የሚፈቀደውን {limit} ቁረጣ ጨርሰዋል። ነገ እንደገና ይሞክሩ።</b>",
        "cut_fail": "{cross} <b>መቁረጥ አልተቻለም። ፋይሉን ደግመው ይላኩ።</b>",
        "faq_title": "{faq_tv} <b>የእርዳታ ማዕከል (FAQ)</b>\n\n<b>የሚፈልጉትን ርእስ ይምረጡ፦</b>",
        "faq_try": "▶️ ይሞክሩት", "faq_list": "⬅ ወደ ዝርዝሩ",
        "faq_l_dl": "📥 ማውረድ", "faq_l_v2a": "🎬 ቪዲዮ → MP3", "faq_l_ads": "📢 ማስታወቂያ", "faq_l_pdf": "🖼 ፎቶ → PDF",
        "faq_l_fancy": "✨ ስም ማሳመሪያ", "faq_l_vm": "🎙 ድምጽ ⇄ MP3", "faq_l_cut": "✂️ ድምጽ መቁረጫ", "faq_l_qr": "📺 QR ኮድ",
        "faq_l_stk": "🏷 ስቲከር", "faq_l_gift": "🎁 ስጦታ እና ገደብ", "faq_l_inv": "👥 ጓደኛ ጋብዝ", "faq_l_add": "➕ ቦቱን መጨመር",
        "faq_l_help": "❗ ችግር ሲያጋጥም",
        "faq_a_dl": ("{dl_ic} <b>ቪዲዮ እንዴት ላውረድ?</b>\n\n"
                     "{n1} <b>ሊንኩን ቀጥታ ወደ ቦቱ ይላኩ።</b>\n{n2} <b>ቦቱ ራሱ አውርዶ ይልክልዎታል።</b>\n\n"
                     "{ok} <b>የሚደገፉ፦ TikTok፣ Instagram፣ YouTube (Full እና Shorts)፣ Twitter (X)፣ Facebook፣ Reddit፣ Twitch፣ Vimeo፣ SoundCloud፣ Threads እና ሌሎችም።</b>\n\n"
                     "{dl_ic} <b>በቀን {dl} ማውረድ ነጻ ነው (ዕለታዊ ስጦታ ተጨማሪ ይሰጣል)።</b>\n"
                     "{warn} <b>ከ 50MB በላይ ፋይል በ Telegram ገደብ ምክንያት መላክ አይቻልም።</b>"),
        "faq_a_v2a": ("{v2a_ic} <b>ቪዲዮ ወደ MP3/ኦድዮ</b>\n\n"
                      "{n1} <b>ማንኛውንም ቪዲዮ ከስልክዎ ወደ ቦቱ ይላኩ።</b>\n"
                      "{n2} <b>ቦቱ ወደ MP3 ኦዲዮ ቀይሮ ይልክልዎታል።</b>"),
        "faq_a_ads": ("{ads_ic} <b>ማስታወቂያ እንዴት ማሰራት እችላለሁ?</b>\n\n"
                      "{n1} <b>በዋናው ሜኑ «ማስታወቂያ ለማሰራት» የሚለውን ይጫኑ።</b>\n"
                      "{n2} <b>ማስታወቂያ የሚሆነውን Post ያዘጋጁ።</b>\n"
                      "{n3} <b>ዋጋዎቹን ይመልከቱ፤ የፈለጉትን አማራጭ ለአድሚን አሳውቀው የክፍያ አማራጮችን ይጎብኙ።</b>\n"
                      "{n4} <b>ክፍያውን ሲፈጽሙ የከፈሉበትን ማስረጃ Screenshot ይላኩ።</b>\n\n"
                      "{clip} <b>የማስታወቂያዎን ሁኔታ በ «የእኔ ማስታወቂያዎች» ማየት ይችላሉ።</b>"),
        "faq_a_pdf": ("{photo} <b>ፎቶ ወደ PDF እንዴት መቀየር እችላለሁ? </b>\n\n"
                      "{n1} <b>«ፎቶ ➝ PDF» ይጫኑ።</b>\n{n2} <b>ፎቶዎችን ይላኩ (እስከ {pdf_photos} ፎቶ)።</b>\n"
                      "{n3} <b>ሲጨርሱ ጥራቱን ይምረጡ፦</b>\n"
                      "<b>• ዋናው ጥራት — ፎቶው እንዳለ (ስክሪንሾት እና ባለቀለም ምስል)</b>\n"
                      "<b>• Scan — ጥቁር እና ነጭ እንደ ስካነር (የሰነድ እና የመጽሐፍ ፎቶ)</b>\n\n"
                      "{cal} <b>በቀን {pdf_daily} PDF መስራት ይቻላል።</b>"),
        "faq_a_fancy": ("{pen} <b>ስም ማሳመሪያ (Fancy Text) ምንድነው? </b>\n\n"
                        "{n1} <b>«ስም ማሳመሪያ» የሚለውን Menu ይጫኑ።</b>\n"
                        "{n2} <b>ስምዎን ወይም የፈለጉትን ፅሁፍ በእንግሊዝኛ ፊደል ይላኩ (እስከ {fancy_max} ፊደል)።</b>\n"
                        "{n3} <b>ቦቱ በብዙ ፎንቶች ያሳምርልዎታል፤ የተመችዎትን አንዴ ነካ አድረገው Copy ያድርጉ።</b>\n\n"
                        "{bulb} <b>ለ Telegram ስም፣ ባዮ እና ፖስት ይጠቅማል።</b>"),
        "faq_a_vm": ("{mic1} <b>ድምጽ ⇄ MP3 ምንድነው? እንዴት ነው የሚሰራው?</b>\n\n"
                     "{hp} <b>MP3 ወይም ኦዲዮ ፋይል ይላኩ ➝ ወደ ድምጽ መልዕክት (Voice) ይቀየራል።</b>\n"
                     "{mic1} <b>የድምጽ መልዕክት (Voice) ይላኩ ➝ ወደ MP3 ይቀየራል፤ ቦቱ ስም ይጠይቃል (/rnd ራስ-ሰር ስም፣ /cancel ለመሰረዝ)።</b>\n\n"
                     "<b>ከፍተኛ {mb}MB እና {mins} ደቂቃ፤ በቀን {vm_daily} ይቀይራል።</b>"),
        "faq_a_cut": ("{cut_btn} <b>ድምጽ መቁረጫ ለ ስልክ ጥሪ (Ringtone) እና ለሌሎችም ይሆናል።</b>\n\n"
                      "{n1} <b>MP3፣ ኦዲዮ ወይም Voice ይላኩ።</b>\n"
                      "{n2} <b>የሚቆረጠውን ክፍል ይጻፉ፦ 0:10-0:40 ወይም 10-40 (አንድ ቁጥር ብቻ ከመጀመሪያው ይቆርጣል)።</b>\n"
                      "{n3} <b>የተቆረጠው ክፍል ይመጣል፤ እስከ 40 ሰከንድ ለሆነ የ iPhone Ringtone (.m4r) ቁልፍም ይኖራል።</b>\n\n"
                      "<b>ከፍተኛ {mb}MB እና {mins} ደቂቃ፤ በቀን {cut_daily} ይቆርጣል።</b>"),
        "faq_a_qr": ("{qr_tv} <b>QR ኮድ መስሪያ። እንዴት ነው QR ኮድ የምሰራው?</b>\n\n"
                     "{n1} <b>አይነት ይምረጡ፦ ሊንክ ወይም ጽሑፍ፣ Wi-Fi፣ ስልክ ቁጥር፣ WhatsApp ወይም Telegram።</b>\n"
                     "{n2} <b>ይዘቱን ይጻፉ፤ ቀለም ይምረጡ።</b>\n"
                     "{n3} <b>QR ምስሉ ይመጣል፤ «እንደ ፋይል» ጥራቱን ይጠብቃል።</b>\n\n"
                     "{lock} <b>የ Wi-Fi ይለፍ ቃል አይቀመጥም።</b>\n<b>ከፍተኛ {qr_max} ፊደል፤ በቀን {qr_daily} QR።</b>"),
        "faq_a_stk": ("{art} <b>ፎቶ ወደ ስቲከር መቀየር። እንዴት ይሰራል?</b>\n\n"
                      "{n1} <b>ፎቶ ይላኩ።</b>\n{n2} <b>ቅርጹን ይምረጡ፦ ሙሉ ፎቶ፣ ካሬ ወይም ክብ።</b>\n"
                      "{n3} <b>ስቲከሩ ይመጣል፤ ወደ ራስዎ ስቲከር ጥቅል ለመጨመር «እንደ ፋይል» ይጫኑና ለ @Stickers ይላኩ።</b>\n\n"
                      "<b>ከፍተኛ {mb}MB፤ በቀን {stk_daily} ስቲከር።</b>"),
        "faq_a_gift": ("{gift} <b>ዕለታዊ ስጦታ እና የማውረድ ገደብ።</b>\n\n"
                       "{dl_ic} <b>በቀን {dl} ማውረድ ነጻ ነው፤ ገደቡ በየቀኑ ይታደሳል።</b>\n"
                       "{gift} <b>«ዕለታዊ ስጦታ» በየቀኑ ይጫኑ፦ +{gift_n} ተጨማሪ ማውረድ ያገኛሉ።</b>\n"
                       "{fire} <b>{days} ተከታታይ ቀን ከተጫኑ +{streak} ተጨማሪ ያገኛሉ።</b>"),
        "faq_a_inv": ("{inv_ic} <b>ጓደኛ መጋበዝ እና ሽልማት። ይሄስ ምንድነው? እንዴት ነው የምጋብዘው?</b>\n\n"
                      "{n1} <b>«ጓደኛ ጋብዝ» የሚለውን button ተጭነው የእርስዎን ሊንክ ያጋሩ።</b>\n"
                      "{n2} <b>ጓደኞችዎ በሊንክዎ ሲገቡ ይቆጠሩልዎታል።</b>\n"
                      "{n3} <b>በሳምንቱ ከ1 እስከ 3 የወጡ ጋባዦች ይሸለማሉ።</b>\n\n"
                      "{wait} <b>ውድድሩ እሁድ ምሽት 3:00 ይጠናቀቃል፤ then አዲስ ሳምንት ይጀምራል።</b>"),
        "faq_a_add": ("{add_ic} <b>ቦቱን ወደ ቻት ለመጨመር</b>\n\n"
                      "<b>በዋናው ሜኑ «ቦቱን ወደ ቻትዎ ለመጨመር» የሚለውን ይጫኑ፤ ከዚያ የሚፈልጉትን ግሩፕ ይምረጡ።</b>"),
        "faq_a_help": ("{faq_tv} <b>ችግር ሲያጋጥመኝ፦</b>\n\n"
                       "{dl_ic} <b>ማውረድ ካልሰራ፦</b>\n"
                       "<b>• ሊንኩ ሙሉ እና ትክክል መሆኑን ያረጋግጡ።</b>\n"
                       "<b>• ቪዲዮው የግል (private) ወይም የተሰረዘ አለመሆኑን ያረጋግጡ።</b>\n"
                       "<b>• የዛሬውን ነጻ ገደብ ({dl}) አለመጨረስዎን ያረጋግጡ።</b>\n"
                       "<b>• ከ 50MB በላይ ፋይል መላክ አይቻልም።</b>\n"
                       "<b>• ትንሽ ቆይተው እንደገና ይሞክሩ።</b>\n\n"
                       "<b>💎 የ Pro ጥቅሞች፦</b>\n"
                       "<b>• YouTube ማውረድ</b>\n"
                       "<b>• እስከ 1080p ጥራት (ነጻ እስከ 720p)</b>\n"
                       "<b>• ቪዲዮ ወደ MP3 (እስከ 100MB)</b>\n"
                       "<b>• ረጅም ቪዲዮና ትላልቅ ፋይሎች</b>\n"
                       "<b>• ከፍተኛ የዕለት ገደብ</b>\n\n"
                       "<b>ያልገባዎት ነገር ካለ ሙሉ ዝርዝሩን ከቻናሉ ያንብቡ፦</b>\n"
                       "https://t.me/Ads_poster1botChannel\n\n"
                       "{chat} <b>አሁንም ካልተፈታ «Support | ድጋፍ» ይጫኑና እዚሁ ከስር ለአድሚን መልዕክት ይጻፉ።</b>"),
        "vm_intro": ("{mic1} <b>ድምጽ ⇄ MP3</b> {hp} <b>| Voice</b> {mic2} <b>⇄ MP3</b>\n\n"
                     "<b>ፋይል ይላኩ፤ ቦቱ ራሱ ይለያል፦</b>\n"
                     "{mic1} <b>የድምጽ መልዕክት ➝ MP3 ፋይል</b>\n\n"
                     "<b>ከፍተኛ {mb}MB እና {mins} ደቂቃ።</b>\n\n"
                     "{hp} {again}{mic1}"),
        "vm_name": ("{ok} <b>የድምጽ መልዕክትዎ ተቀብለናል!</b>\n\n"
                    "{pen} <b>ለ MP3 ፋይሉ ስም ይጻፉ፦</b>\n"
                    "<b>ወይም «ራንደም ስም» ይጫኑ።</b>"),
        "vm_making": "{wait} <b>እየተሰራ ነው...</b>",
        "vm_done_mp3": "{done} <b>MP3 ፋይልዎ ዝግጁ ነው</b> @{bot}\n\n{hp} {again}{mic1}",
        "vm_done_voice": "{done} <b>የድምጽ መልዕክትዎ ዝግጁ ነው</b> @{bot}\n\n{hp} {again}{mic1}",
        "vm_big": "{cross} <b>ፋይሉ ከ {mb}MB በላይ ነው።</b>",
        "vm_long": "{cross} <b>ርዝመቱ ከ {mins} ደቂቃ በላይ ነው።</b>",
        "vm_resbig": "{cross} <b>ድምጹ በጣም ረጅም ነው፤ ውጤቱ ከ50MB (የቴሌግራም ገደብ) ይበልጣል።</b>",
        "vm_notaudio": "<b>እባክዎ MP3 ወይም የድምጽ ፋይል / የድምጽ መልዕክት ይላኩ።</b>",
        "vm_fail": "{cross} <b>መቀየር አልተቻለም። ሌላ ፋይል ይሞክሩ።</b>",
        "vm_limit": "{cross} <b>ዛሬ {limit} ጊዜ ተጠቅመዋል።</b>\n\n<b>ነገ (ከኢትዮጵያ እኩለ ሌሊት በኋላ) ይሞክሩ።</b>",
        "vm_again": "አዲስ ፋይል",
        "vm_random": "🎲 ራንደም ስም",
        "vm_cancel": "ሰርዝ",
        "svc_fancy": "ስም ማሳመሪያ | Fancy Text",
        "f_intro": ("{pen} <b>ስም ማሳመሪያ</b>\n\n"
                    "{art} <b>ስማችሁን ውብ አድርጉ፦</b>\n\n"
                    "<b>ስማችሁን ወይም ማንኛውንም ጽሑፍ በእንግሊዝኛ ፊደል ይጻፉ።</b>\n"
                    "<b>ምሳሌ፦ Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ እና ወደ ሌሎችም....</b>\n"
                    "<b>ከውጤቱ የወደዳችሁትን ነክታችሁ Copy ማድረግ ትችላላችሁ።</b> {hundred}"),
        "f_result": "{art} <b>ውጤቱ ይኸው፦</b>",
        "f_tap": "{hundred} <b>የወደዳችሁትን ነክታችሁ Copy አድርጉ።</b>",
        "f_nolatin": "<b>የአማርኛ ፊደል አይቀየርም፤ ለአማርኛ ማስጌጫዎች ብቻ ተሰጥተዋል።</b>",
        "f_long": "<b>ጽሑፉ ረጅም ነው፤ ከ {max} ፊደል አይበልጥ።</b>",
        "f_again": "አዲስ ጽሑፍ",
        "f_back": "ወደ ሌሎች አገልግሎቶች",
        "svc_gift": "ዕለታዊ ስጦታ",
        "intro": ("{photo} <b>ፎቶ ➝</b> {pdf} <b>PDF</b>\n\n"
                  "<b>ፎቶዎችዎን ይላኩ (እስከ {max} ፎቶ)።</b>\n"
                  "<b>ለተሻለ ጥራት ፎቶውን እንደ File (Document) ይላኩ።</b>\n"
                  "<b>ሲጨርሱ «PDF ስራ» ይጫኑ።</b>"),
        "status": ("{photo} <b>የተቀበልኳቸው ፎቶዎች: {n} / {max}</b>\n\n"
                   "<b>ተጨማሪ ፎቶ መላክ ይችላሉ፣ ሲጨርሱ «PDF ስራ» ይጫኑ።</b>"),
        "choose": ("{pdf} <b>የ PDF አይነት ይምረጡ፦</b>\n\n"
                   "{photo} <b>ዋናው ጥራት — ፎቶው እንዳለ</b>\n"
                   "{pdf} <b>Scan | ስካን — ጥቁር-ነጭ፣ ብሩህ እና ጥርት ያለ (ለሰነድ)</b>"),
        "making": "{wait} <b>PDF'ኡ እየተሰራ ነው...</b>",
        "ready": "{done} <b>PDF'ዎ ዝግጁ ነው — {pages} ገጽ</b>\n\n<b>@{bot}</b>",
        "skipped": "\n<b>⚠️ {k} ፋይል ማንበብ አልተቻለም (ተዘሏል)።</b>",
        "cancelled": "{trash} <b>ተሰርዟል።</b>",
        "too_many": "<b>⚠️ ከፍተኛው {max} ፎቶ ነው።</b>",
        "too_big": "<b>⚠️ ፋይሉ ከ 20MB በላይ ነው፤ ትንሽ ፋይል ይላኩ።</b>",
        "only_photos": "<b>⚠️ ፎቶ ብቻ ይላኩ።</b>",
        "no_photos": "መጀመሪያ ፎቶ ይላኩ",
        "expired": "ጊዜው አልፏል፤ እንደገና ይጀምሩ",
        "limit": "<b>⛔ ዛሬ የሚፈቀደውን {limit} PDF ጨርሰዋል።</b>\n\n<b>ነገ እንደገና ይሞክሩ (ቆጠራው በኢትዮጵያ ሰዓት እኩለ ሌሊት ይታደሳል)።</b>",
        "fail": "<b>💔 PDF መስራት አልተቻለም። ፎቶዎቹን ደግመው ይላኩ።</b>",
        "b_done": "PDF ስራ", "b_undo": "የመጨረሻውን አውጣ", "b_clear": "ሁሉንም ሰርዝ", "b_cancel": "ሰርዝ",
        "b_orig": "ዋናው ጥራት", "b_scan": "Scan | ስካን", "b_new": "አዲስ PDF", "b_share": "Share Bot 🚀",
        "share_text": "🔥 ፎቶዎችዎን ወደ PDF ይቀይሩ እና ቪዲዮ በነጻ ያውርዱ! ይህን ቦት ይሞክሩ:",
        "gift_new": ("{gift} <b>ዕለታዊ ስጦታ</b>\n\n{ok} <b>ዛሬ +{amount} ተጨማሪ ማውረድ አግኝተዋል!</b>\n\n"
                     "<b>🔥 ተከታታይ ቀን: {day} / {days}</b>\n"
                     "<b>በ{days}ኛው ተከታታይ ቀን +{bonus} ተጨማሪ ማውረድ ያገኛሉ።</b>\n\n"
                     "<b>📥 ዛሬ: {used} / {limit}</b>\n<b>ነገ እንደገና ይመለሱ!</b>"),
        "gift_again": ("{gift} <b>ዕለታዊ ስጦታ</b>\n\n<b>ዛሬ ስጦታዎን ወስደዋል ✅</b>\n\n"
                       "<b>🔥 ተከታታይ ቀን: {day} / {days}</b>\n"
                       "<b>📥 ዛሬ: {used} / {limit}</b>\n\n"
                       "<b>ነገ (በኢትዮጵያ ሰዓት እኩለ ሌሊት በኋላ) እንደገና ይውሰዱ!</b>"),
    },
    "en": {
        "svc_title": "{svc} <b>Other services</b>\n\n<b>Choose a service:</b>",
        "svc_pdf": "Photo ➝ PDF",
        "svc_vm": "Voice ⇄ MP3",
        "svc_qr": "QR Code Maker",
        "qr_title": "{qr_tv} <b>QR Code Maker</b>\n\n<b>Choose the QR type:</b>",
        "qr_t_link": "🔗 Link or text", "qr_t_wifi": "📶 Wi-Fi", "qr_t_phone": "📞 Phone number",
        "qr_t_wa": "💬 WhatsApp", "qr_t_tg": "✈️ Telegram",
        "qr_ask_link": "{pen} <b>Send a link or text:</b>\n\n<b>Up to {max} characters.</b>",
        "qr_ask_wifi": "{pen} <b>Send the Wi-Fi name (SSID):</b>",
        "qr_ask_pass": ("{pen} <b>Send the Wi-Fi password:</b>\n\n"
                        "<b>For an open network send -</b>\n"
                        "<b>🔒 The password is not saved, and the bot deletes your message.</b>"),
        "qr_ask_phone": "{pen} <b>Send the phone number:</b>\n\n<b>Example: +251911234567</b>",
        "qr_ask_wa": ("{pen} <b>Send the WhatsApp number:</b>\n\n"
                      "<b>Example: +251911234567 or 0911234567</b>"),
        "qr_ask_tg": "{pen} <b>Send a Telegram @username or t.me link:</b>\n\n<b>Example: @mame_posts</b>",
        "qr_long": "{cross} <b>That text is too long. The maximum is {max} characters.</b>",
        "qr_bad_wifi": "{cross} <b>The name is empty or longer than 32 characters.</b>",
        "qr_bad_pass": "{cross} <b>The password must be 8 to 63 characters (send - for an open network).</b>",
        "qr_bad_phone": "{cross} <b>That is not a valid phone number. Try again.</b>",
        "qr_bad_tg": "{cross} <b>That is not a valid @username or t.me link. Try again.</b>",
        "qr_color": "{art} <b>Choose the QR color:</b>",
        "qr_c_k": "⚫ Black", "qr_c_b": "🔵 Blue", "qr_c_g": "🟢 Green", "qr_c_r": "🔴 Red",
        "qr_making": "{wait} <b>Working on it...</b>",
        "qr_done": "{done} <b>Your QR code is ready</b> @{bot}\n\n<b>⚠️ Check a link before you scan it.</b>",
        "qr_b_file": "📎 As a file (keeps quality)", "qr_b_again": "New QR",
        "qr_limit": "{cross} <b>You have used today's limit of {limit} QR codes. Try again tomorrow.</b>",
        "qr_fail": "{cross} <b>Could not make the QR code. Please try again.</b>",
        "svc_stk": "Photo ➝ Sticker",
        "stk_intro": ("{art} <b>Photo ➝ Sticker</b>\n\n"
                      "<b>Send a photo and I turn it into a sticker (512px WebP).</b>\n\n"
                      "<b>The photo must be under 20MB.</b>"),
        "stk_style": "{art} <b>Choose the sticker shape:</b>",
        "stk_s_full": "🖼 Full photo", "stk_s_square": "⬛ Square", "stk_s_round": "⭕ Round",
        "stk_making": "{wait} <b>Working on it...</b>",
        "stk_done": ("{done} <b>Your sticker is ready</b> @{bot}\n\n"
                     "<b>💡 To add it to your own sticker pack, tap “As a file” and send it to @Stickers.</b>"),
        "stk_b_file": "📎 As a file (for @Stickers)", "stk_b_again": "New sticker",
        "stk_big": "{cross} <b>That photo is bigger than 20MB. Please send a smaller one.</b>",
        "stk_limit": "{cross} <b>You have used today's limit of {limit} stickers. Try again tomorrow.</b>",
        "stk_fail": "{cross} <b>Could not make the sticker. Try another photo.</b>",
        "svc_cut": "Audio Cutter 🎧",
        "cut_intro": ("{cut_tv} <b>Audio Cutter | Ringtone</b>\n\n"
                      "<b>Send an MP3, an audio file or a voice message and I cut out the part you want.</b>\n\n"
                      "<b>Up to {mb}MB and {mins} minutes.</b>"),
        "cut_len": " (length {t})",
        "cut_ask": ("{ok} <b>Got your file{len}.</b>\n\n"
                    "{pen} <b>Send the part to cut (from - to):</b>\n"
                    "<b>Example: 0:10-0:40 or 10-40</b>\n"
                    "<b>A single number (for example 30) cuts the first 30 seconds.</b>"),
        "cut_bad": "{cross} <b>That is not valid. Write it like this: 0:10-0:40 or 10-40</b>",
        "cut_order": "{cross} <b>The end must be after the start, at least 1 second.</b>",
        "cut_out": "{cross} <b>The end is beyond the length of the file ({t}). Try again.</b>",
        "cut_maxlen": "{cross} <b>The cut part can be at most {mins} minutes.</b>",
        "cut_big": "{cross} <b>That file is bigger than {mb}MB. Please send a smaller one.</b>",
        "cut_long": "{cross} <b>The maximum length is {mins} minutes.</b>",
        "cut_making": "{wait} <b>Cutting...</b>",
        "cut_done": "{done} <b>Your cut is ready</b> ({a} – {b}) @{bot}",
        "cut_b_more": "✂️ Cut another part", "cut_b_ios": "📱 iPhone ringtone (.m4r)", "cut_b_again": "New file",
        "cut_limit": "{cross} <b>You have used today's limit of {limit} cuts. Try again tomorrow.</b>",
        "cut_fail": "{cross} <b>Could not cut the audio. Please send the file again.</b>",
        "faq_title": "{faq_tv} <b>Help Center (FAQ)</b>\n\n<b>Choose a topic:</b>",
        "faq_try": "▶️ Try it", "faq_list": "⬅ Back to the list",
        "faq_l_dl": "📥 Downloads", "faq_l_v2a": "🎬 Video → MP3", "faq_l_ads": "📢 Advertising", "faq_l_pdf": "🖼 Photo → PDF",
        "faq_l_fancy": "✨ Fancy Text", "faq_l_vm": "🎙 Voice ⇄ MP3", "faq_l_cut": "✂️ Audio Cutter", "faq_l_qr": "📺 QR Code",
        "faq_l_stk": "🏷 Stickers", "faq_l_gift": "🎁 Gift & limit", "faq_l_inv": "👥 Invite friends", "faq_l_add": "➕ Add the bot",
        "faq_l_help": "❗ Problems",
        "faq_a_dl": ("{dl_ic} <b>How do I download videos?</b>\n\n"
                     "{n1} <b>Send the link straight to the bot.</b>\n{n2} <b>The bot downloads it and sends it back.</b>\n\n"
                     "{ok} <b>Supported: TikTok, Instagram, YouTube (Full and Shorts), Twitter (X), Facebook, Reddit, Twitch, Vimeo, SoundCloud, Threads and more.</b>\n\n"
                     "{dl_ic} <b>{dl} downloads per day are free (the daily gift adds more).</b>\n"
                     "{warn} <b>Files over 50MB cannot be sent because of Telegram's limit.</b>"),
        "faq_a_v2a": ("{v2a_ic} <b>Video to MP3</b>\n\n"
                      "{n1} <b>Send any video from your phone to the bot.</b>\n"
                      "{n2} <b>The bot converts it to an MP3 audio file and sends it back.</b>"),
        "faq_a_ads": ("{ads_ic} <b>How do I advertise?</b>\n\n"
                      "{n1} <b>Tap “Promote / Advertise” in the main menu.</b>\n"
                      "{n2} <b>Send the post you want to advertise.</b>\n"
                      "{n3} <b>Check the prices, tell the admin which option you want, and open the payment methods.</b>\n"
                      "{n4} <b>After you pay, send a screenshot of the payment.</b>\n\n"
                      "{clip} <b>“My Ads” shows the status of your ads.</b>"),
        "faq_a_pdf": ("{photo} <b>Photo to PDF</b>\n\n"
                      "{n1} <b>Tap “Photo ➝ PDF”.</b>\n{n2} <b>Send your photos (up to {pdf_photos}).</b>\n"
                      "{n3} <b>When you are done, choose the quality:</b>\n"
                      "<b>• Original quality: the photo as it is (screenshots and colour images)</b>\n"
                      "<b>• Scan: clean black and white like a scanner (photos of documents and books)</b>\n\n"
                      "{cal} <b>You can make {pdf_daily} PDFs per day.</b>"),
        "faq_a_fancy": ("{pen} <b>Fancy Text</b>\n\n"
                        "{n1} <b>Tap “Fancy Text”.</b>\n"
                        "{n2} <b>Send your name or text in English letters (up to {fancy_max} characters).</b>\n"
                        "{n3} <b>The bot decorates it in many styles. Copy the one you like.</b>\n\n"
                        "{bulb} <b>Handy for Telegram names, bios and posts.</b>"),
        "faq_a_vm": ("{mic1} <b>Voice ⇄ MP3</b>\n\n"
                     "{hp} <b>Send an MP3 or audio file ➝ it becomes a voice message.</b>\n"
                     "{mic1} <b>Send a voice message ➝ it becomes an MP3; the bot asks for a name (/rnd for a random name, /cancel to cancel).</b>\n\n"
                     "<b>Up to {mb}MB and {mins} minutes, {vm_daily} conversions per day.</b>"),
        "faq_a_cut": ("{cut_btn} <b>Audio Cutter (Ringtone)</b>\n\n"
                      "{n1} <b>Send an MP3, audio file or voice message.</b>\n"
                      "{n2} <b>Write the part to cut: 0:10-0:40 or 10-40 (a single number cuts from the start).</b>\n"
                      "{n3} <b>You get the cut part, with an iPhone ringtone (.m4r) button for cuts up to 40 seconds.</b>\n\n"
                      "<b>Up to {mb}MB and {mins} minutes, {cut_daily} cuts per day.</b>"),
        "faq_a_qr": ("{qr_tv} <b>QR Code Maker</b>\n\n"
                     "{n1} <b>Choose the type: link or text, Wi-Fi, phone number, WhatsApp or Telegram.</b>\n"
                     "{n2} <b>Send the content and pick a colour.</b>\n"
                     "{n3} <b>You get the QR image; “As a file” keeps the full quality.</b>\n\n"
                     "{lock} <b>Wi-Fi passwords are not saved.</b>\n<b>Up to {qr_max} characters, {qr_daily} QR codes per day.</b>"),
        "faq_a_stk": ("{art} <b>Photo to Sticker</b>\n\n"
                      "{n1} <b>Send a photo.</b>\n{n2} <b>Choose the shape: full photo, square or round.</b>\n"
                      "{n3} <b>You get the sticker. To add it to your own sticker pack, tap “As a file” and send it to @Stickers.</b>\n\n"
                      "<b>Up to {mb}MB, {stk_daily} stickers per day.</b>"),
        "faq_a_gift": ("{gift} <b>Daily gift and download limit</b>\n\n"
                       "{dl_ic} <b>{dl} downloads per day are free; the limit renews every day.</b>\n"
                       "{gift} <b>Tap “Daily Gift” every day: you get +{gift_n} extra downloads.</b>\n"
                       "{fire} <b>Tap it {days} days in a row and you get +{streak} more.</b>"),
        "faq_a_inv": ("{inv_ic} <b>Invite friends and win</b>\n\n"
                      "{n1} <b>Tap “Invite Friends” and share your link.</b>\n"
                      "{n2} <b>Friends who join with your link are counted for you.</b>\n"
                      "{n3} <b>The top 3 inviters of the week win prizes.</b>\n\n"
                      "{wait} <b>The contest ends on Sunday night at 3:00 (Ethiopian time) and a new week begins.</b>"),
        "faq_a_add": ("{add_ic} <b>Add the bot to a chat</b>\n\n"
                      "<b>Tap “Add a bot to the chat” in the main menu, then choose the group you want.</b>"),
        "faq_a_help": ("{faq_tv} <b>Something is not working?</b>\n\n"
                       "{dl_ic} <b>If a download fails:</b>\n"
                       "<b>• Check that the link is complete and correct.</b>\n"
                       "<b>• Check that the video is not private or deleted.</b>\n"
                       "<b>• Check that you have not used today's free limit ({dl}).</b>\n"
                       "<b>• Files over 50MB cannot be sent.</b>\n"
                       "<b>• Wait a little and try again.</b>\n\n"
                       "<b>💎 Pro benefits:</b>\n"
                       "<b>• YouTube downloads</b>\n"
                       "<b>• Up to 1080p quality (free: up to 720p)</b>\n"
                       "<b>• Video to MP3 (up to 100MB)</b>\n"
                       "<b>• Long videos and large files</b>\n"
                       "<b>• Higher daily limits</b>\n\n"
                       "<b>For full details, read the channel:</b>\n"
                       "https://t.me/Ads_poster1botChannel\n\n"
                       "{chat} <b>Still stuck? Tap “Support & Help” and write to the admin.</b>"),
        "vm_intro": ("{mic1} <b>ድምጽ ⇄ MP3</b> {hp} <b>| Voice</b> {mic2} <b>⇄ MP3</b>\n\n"
                     "<b>Send a file, the bot detects the type:</b>\n"
                     "{mic1} <b>Voice message ➝ MP3 file</b>\n\n"
                     "<b>Up to {mb}MB and {mins} minutes.</b>\n\n"
                     "{hp} {again}{mic1}"),
        "vm_name": ("{ok} <b>Your voice message is received!</b>\n\n"
                    "{pen} <b>Type a name for the MP3 file:</b>\n"
                    "<b>or press «Random name».</b>"),
        "vm_making": "{wait} <b>Working on it...</b>",
        "vm_done_mp3": "{done} <b>Your MP3 file is ready</b> @{bot}\n\n{hp} {again}{mic1}",
        "vm_done_voice": "{done} <b>Your voice message is ready</b> @{bot}\n\n{hp} {again}{mic1}",
        "vm_big": "{cross} <b>The file is bigger than {mb}MB.</b>",
        "vm_long": "{cross} <b>It is longer than {mins} minutes.</b>",
        "vm_resbig": "{cross} <b>This audio is too long: the result would be bigger than 50MB (Telegram limit).</b>",
        "vm_notaudio": "<b>Please send an MP3 / audio file or a voice message.</b>",
        "vm_fail": "{cross} <b>Could not convert it. Please try another file.</b>",
        "vm_limit": "{cross} <b>You used it {limit} times today.</b>\n\n<b>Try again tomorrow (after midnight Ethiopia time).</b>",
        "vm_again": "New file",
        "vm_random": "🎲 Random name",
        "vm_cancel": "Cancel",
        "svc_fancy": "Fancy Text",
        "f_intro": ("{pen} <b>Fancy Text</b>\n\n"
                    "{art} <b>Make your name beautiful:</b>\n\n"
                    "<b>Type your name or any text in English letters.</b>\n"
                    "<b>Example: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ and many more....</b>\n"
                    "<b>Tap the style you like to copy it.</b> {hundred}"),
        "f_result": "{art} <b>Here you go:</b>",
        "f_tap": "{hundred} <b>Tap the style you like to copy it.</b>",
        "f_nolatin": "<b>Amharic letters do not change; only decorations are given for them.</b>",
        "f_long": "<b>That text is too long. Please keep it under {max} characters.</b>",
        "f_again": "New text",
        "f_back": "Back to Other services",
        "svc_gift": "Daily Gift",
        "intro": ("{photo} <b>Photo ➝</b> {pdf} <b>PDF</b>\n\n"
                  "<b>Send your photos (up to {max}).</b>\n"
                  "<b>For the best quality send them as a File (Document).</b>\n"
                  "<b>When you are done, press “Create PDF”.</b>"),
        "status": ("{photo} <b>Photos received: {n} / {max}</b>\n\n"
                   "<b>You can send more, or press “Create PDF”.</b>"),
        "choose": ("{pdf} <b>Choose the PDF type:</b>\n\n"
                   "{photo} <b>Original quality — photos as they are</b>\n"
                   "{pdf} <b>Scan — black & white, bright and sharp (for documents)</b>"),
        "making": "{wait} <b>Your PDF is being made...</b>",
        "ready": "{done} <b>Your PDF is ready — {pages} pages</b>\n\n<b>@{bot}</b>",
        "skipped": "\n<b>⚠️ {k} file(s) could not be read (skipped).</b>",
        "cancelled": "{trash} <b>Cancelled.</b>",
        "too_many": "<b>⚠️ The maximum is {max} photos.</b>",
        "too_big": "<b>⚠️ That file is bigger than 20MB. Please send a smaller one.</b>",
        "only_photos": "<b>⚠️ Please send photos only.</b>",
        "no_photos": "Send some photos first",
        "expired": "Session expired, please start again",
        "limit": "<b>⛔ You have used today's limit of {limit} PDFs.</b>\n\n<b>Try again tomorrow (it resets at midnight Ethiopia time).</b>",
        "fail": "<b>💔 The PDF could not be made. Please send the photos again.</b>",
        "b_done": "Create PDF", "b_undo": "Remove last", "b_clear": "Clear all", "b_cancel": "Cancel",
        "b_orig": "Original quality", "b_scan": "Scan (B&W)", "b_new": "New PDF", "b_share": "Share Bot 🚀",
        "share_text": "🔥 Turn photos into PDF and download videos for free! Try this bot:",
        "gift_new": ("{gift} <b>Daily Gift</b>\n\n{ok} <b>You got +{amount} extra downloads today!</b>\n\n"
                     "<b>🔥 Streak: day {day} / {days}</b>\n"
                     "<b>On every {days}th day in a row you get +{bonus} more.</b>\n\n"
                     "<b>📥 Today: {used} / {limit}</b>\n<b>Come back tomorrow!</b>"),
        "gift_again": ("{gift} <b>Daily Gift</b>\n\n<b>You already took today's gift ✅</b>\n\n"
                       "<b>🔥 Streak: day {day} / {days}</b>\n"
                       "<b>📥 Today: {used} / {limit}</b>\n\n"
                       "<b>Come back tomorrow (after midnight Ethiopia time)!</b>"),
    },
    "ar": {
        "svc_title": "{svc} <b>خدمات أخرى</b>\n\n<b>اختر الخدمة:</b>",
        "svc_pdf": "صورة ➝ PDF",
        "svc_vm": "صوت ⇄ MP3 | Voice ⇄ MP3",
        "svc_qr": "صانع رمز QR",
        "qr_title": "{qr_tv} <b>صانع رمز QR</b>\n\n<b>اختر نوع QR:</b>",
        "qr_t_link": "🔗 رابط أو نص", "qr_t_wifi": "📶 Wi-Fi", "qr_t_phone": "📞 رقم هاتف",
        "qr_t_wa": "💬 WhatsApp", "qr_t_tg": "✈️ Telegram",
        "qr_ask_link": "{pen} <b>أرسل رابطاً أو نصاً:</b>\n\n<b>حتى {max} حرفاً.</b>",
        "qr_ask_wifi": "{pen} <b>أرسل اسم شبكة Wi-Fi (SSID):</b>",
        "qr_ask_pass": ("{pen} <b>أرسل كلمة مرور Wi-Fi:</b>\n\n"
                        "<b>للشبكة المفتوحة أرسل -</b>\n"
                        "<b>🔒 لا تُحفظ كلمة المرور، وسيحذف البوت رسالتك.</b>"),
        "qr_ask_phone": "{pen} <b>أرسل رقم الهاتف:</b>\n\n<b>مثال: +251911234567</b>",
        "qr_ask_wa": ("{pen} <b>أرسل رقم WhatsApp:</b>\n\n"
                      "<b>مثال: +251911234567 أو 0911234567</b>"),
        "qr_ask_tg": "{pen} <b>أرسل @username أو رابط t.me:</b>\n\n<b>مثال: @mame_posts</b>",
        "qr_long": "{cross} <b>النص طويل. الحد الأقصى {max} حرفاً.</b>",
        "qr_bad_wifi": "{cross} <b>الاسم فارغ أو أطول من 32 حرفاً.</b>",
        "qr_bad_pass": "{cross} <b>يجب أن تكون كلمة المرور من 8 إلى 63 حرفاً (أرسل - للشبكة المفتوحة).</b>",
        "qr_bad_phone": "{cross} <b>رقم الهاتف غير صالح. حاول مرة أخرى.</b>",
        "qr_bad_tg": "{cross} <b>@username أو رابط t.me غير صالح. حاول مرة أخرى.</b>",
        "qr_color": "{art} <b>اختر لون QR:</b>",
        "qr_c_k": "⚫ أسود", "qr_c_b": "🔵 أزرق", "qr_c_g": "🟢 أخضر", "qr_c_r": "🔴 أحمر",
        "qr_making": "{wait} <b>جاري المعالجة...</b>",
        "qr_done": "{done} <b>رمز QR جاهز</b> @{bot}\n\n<b>⚠️ تحقق من الرابط قبل مسحه.</b>",
        "qr_b_file": "📎 كملف (يحافظ على الجودة)", "qr_b_again": "QR جديد",
        "qr_limit": "{cross} <b>استنفدت الحد اليومي: {limit} رموز QR. حاول غداً.</b>",
        "qr_fail": "{cross} <b>تعذر إنشاء رمز QR. حاول مرة أخرى.</b>",
        "svc_stk": "صورة ➝ ملصق",
        "stk_intro": ("{art} <b>صورة ➝ ملصق</b>\n\n"
                      "<b>أرسل صورة وسأحوّلها إلى ملصق (512px WebP).</b>\n\n"
                      "<b>يجب ألا تتجاوز الصورة 20MB.</b>"),
        "stk_style": "{art} <b>اختر شكل الملصق:</b>",
        "stk_s_full": "🖼 الصورة كاملة", "stk_s_square": "⬛ مربع", "stk_s_round": "⭕ دائري",
        "stk_making": "{wait} <b>جاري المعالجة...</b>",
        "stk_done": ("{done} <b>الملصق جاهز</b> @{bot}\n\n"
                     "<b>💡 لإضافته إلى حزمة ملصقاتك اضغط «كملف» ثم أرسله إلى @Stickers.</b>"),
        "stk_b_file": "📎 كملف (لـ @Stickers)", "stk_b_again": "ملصق جديد",
        "stk_big": "{cross} <b>الصورة أكبر من 20MB. أرسل صورة أصغر.</b>",
        "stk_limit": "{cross} <b>استنفدت الحد اليومي: {limit} ملصقات. حاول غداً.</b>",
        "stk_fail": "{cross} <b>تعذر إنشاء الملصق. جرّب صورة أخرى.</b>",
        "svc_cut": "قص الصوت | Audio Cutter 🎧",
        "cut_intro": ("{cut_tv} <b>قص الصوت | نغمة</b>\n\n"
                      "<b>أرسل MP3 أو ملفاً صوتياً أو رسالة صوتية وسأقص الجزء الذي تريده.</b>\n\n"
                      "<b>حتى {mb}MB و{mins} دقائق.</b>"),
        "cut_len": " (المدة {t})",
        "cut_ask": ("{ok} <b>وصل الملف{len}.</b>\n\n"
                    "{pen} <b>اكتب الجزء المراد قصه (من - إلى):</b>\n"
                    "<b>مثال: 0:10-0:40 أو 10-40</b>\n"
                    "<b>رقم واحد (مثلاً 30) يقص أول 30 ثانية.</b>"),
        "cut_bad": "{cross} <b>غير صالح. اكتبه هكذا: 0:10-0:40 أو 10-40</b>",
        "cut_order": "{cross} <b>يجب أن تكون النهاية بعد البداية، ثانية واحدة على الأقل.</b>",
        "cut_out": "{cross} <b>النهاية تتجاوز مدة الملف ({t}). حاول مرة أخرى.</b>",
        "cut_maxlen": "{cross} <b>الجزء المقصوص لا يتجاوز {mins} دقائق.</b>",
        "cut_big": "{cross} <b>الملف أكبر من {mb}MB. أرسل ملفاً أصغر.</b>",
        "cut_long": "{cross} <b>أقصى مدة هي {mins} دقائق.</b>",
        "cut_making": "{wait} <b>جاري القص...</b>",
        "cut_done": "{done} <b>الجزء المقصوص جاهز</b> ({a} – {b}) @{bot}",
        "cut_b_more": "✂️ قص جزء آخر", "cut_b_ios": "📱 نغمة iPhone (.m4r)", "cut_b_again": "ملف جديد",
        "cut_limit": "{cross} <b>استنفدت الحد اليومي: {limit} قصاصات. حاول غداً.</b>",
        "cut_fail": "{cross} <b>تعذر قص الصوت. أعد إرسال الملف.</b>",
        "faq_title": "{faq_tv} <b>مركز المساعدة (FAQ)</b>\n\n<b>اختر الموضوع:</b>",
        "faq_try": "▶️ جرّبه", "faq_list": "⬅ إلى القائمة",
        "faq_l_dl": "📥 التحميل", "faq_l_v2a": "🎬 فيديو → MP3", "faq_l_ads": "📢 الإعلانات", "faq_l_pdf": "🖼 صورة → PDF",
        "faq_l_fancy": "✨ تزيين الاسم", "faq_l_vm": "🎙 صوت ⇄ MP3", "faq_l_cut": "✂️ قص الصوت", "faq_l_qr": "📺 رمز QR",
        "faq_l_stk": "🏷 الملصقات", "faq_l_gift": "🎁 الهدية والحد", "faq_l_inv": "👥 ادعُ أصدقاءك", "faq_l_add": "➕ إضافة البوت",
        "faq_l_help": "❗ مشكلة؟",
        "faq_a_dl": ("{dl_ic} <b>كيف أحمّل الفيديو؟</b>\n\n"
                     "{n1} <b>أرسل الرابط مباشرة إلى البوت.</b>\n{n2} <b>يقوم البوت بالتحميل ويرسله لك.</b>\n\n"
                     "{ok} <b>المدعوم: TikTok وInstagram وYouTube (Full وShorts) وTwitter (X) وFacebook وReddit وTwitch وVimeo وSoundCloud وThreads وغيرها.</b>\n\n"
                     "{dl_ic} <b>{dl} تحميلات مجانية يومياً (والهدية اليومية تزيد العدد).</b>\n"
                     "{warn} <b>لا يمكن إرسال ملف أكبر من 50MB بسبب حد Telegram.</b>"),
        "faq_a_v2a": ("{v2a_ic} <b>من فيديو إلى MP3</b>\n\n"
                      "{n1} <b>أرسل أي فيديو من هاتفك إلى البوت.</b>\n"
                      "{n2} <b>يحوّله البوت إلى ملف صوتي MP3 ويرسله لك.</b>"),
        "faq_a_ads": ("{ads_ic} <b>كيف أعلن؟</b>\n\n"
                      "{n1} <b>اضغط على زر الإعلان في القائمة الرئيسية.</b>\n"
                      "{n2} <b>أرسل المنشور الذي تريد الإعلان عنه.</b>\n"
                      "{n3} <b>اطّلع على الأسعار، أخبر المشرف بالخيار الذي تريده، ثم افتح طرق الدفع.</b>\n"
                      "{n4} <b>بعد الدفع أرسل لقطة شاشة للدفع.</b>\n\n"
                      "{clip} <b>«إعلاناتي» تعرض حالة إعلاناتك.</b>"),
        "faq_a_pdf": ("{photo} <b>من صورة إلى PDF</b>\n\n"
                      "{n1} <b>اضغط «صورة ➝ PDF».</b>\n{n2} <b>أرسل صورك (حتى {pdf_photos}).</b>\n"
                      "{n3} <b>عند الانتهاء اختر الجودة:</b>\n"
                      "<b>• الجودة الأصلية: الصورة كما هي (لقطات الشاشة والصور الملونة)</b>\n"
                      "<b>• مسح ضوئي: أبيض وأسود نظيف مثل الماسح (صور المستندات والكتب)</b>\n\n"
                      "{cal} <b>يمكنك إنشاء {pdf_daily} ملفات PDF يومياً.</b>"),
        "faq_a_fancy": ("{pen} <b>تزيين الاسم (Fancy Text)</b>\n\n"
                        "{n1} <b>اضغط «تزيين الاسم».</b>\n"
                        "{n2} <b>أرسل اسمك أو نصك بالأحرف الإنجليزية (حتى {fancy_max} حرفاً).</b>\n"
                        "{n3} <b>يزيّنه البوت بأنماط كثيرة، انسخ ما يعجبك.</b>\n\n"
                        "{bulb} <b>مفيد لأسماء Telegram والنبذة والمنشورات.</b>"),
        "faq_a_vm": ("{mic1} <b>صوت ⇄ MP3</b>\n\n"
                     "{hp} <b>أرسل MP3 أو ملفاً صوتياً ➝ يتحول إلى رسالة صوتية.</b>\n"
                     "{mic1} <b>أرسل رسالة صوتية ➝ تتحول إلى MP3؛ يسألك البوت عن الاسم (/rnd لاسم عشوائي، /cancel للإلغاء).</b>\n\n"
                     "<b>حتى {mb}MB و{mins} دقائق، {vm_daily} تحويلات يومياً.</b>"),
        "faq_a_cut": ("{cut_btn} <b>قص الصوت (نغمة)</b>\n\n"
                      "{n1} <b>أرسل MP3 أو ملفاً صوتياً أو رسالة صوتية.</b>\n"
                      "{n2} <b>اكتب الجزء المراد قصه: 0:10-0:40 أو 10-40 (رقم واحد يقص من البداية).</b>\n"
                      "{n3} <b>يصلك الجزء المقصوص، مع زر نغمة iPhone (.m4r) للمقاطع حتى 40 ثانية.</b>\n\n"
                      "<b>حتى {mb}MB و{mins} دقائق، {cut_daily} قصاصات يومياً.</b>"),
        "faq_a_qr": ("{qr_tv} <b>صانع رمز QR</b>\n\n"
                     "{n1} <b>اختر النوع: رابط أو نص، Wi-Fi، رقم هاتف، WhatsApp أو Telegram.</b>\n"
                     "{n2} <b>أرسل المحتوى واختر اللون.</b>\n"
                     "{n3} <b>تصلك صورة QR؛ «كملف» يحافظ على الجودة الكاملة.</b>\n\n"
                     "{lock} <b>لا تُحفظ كلمات مرور Wi-Fi.</b>\n<b>حتى {qr_max} حرفاً، {qr_daily} رموز QR يومياً.</b>"),
        "faq_a_stk": ("{art} <b>من صورة إلى ملصق</b>\n\n"
                      "{n1} <b>أرسل صورة.</b>\n{n2} <b>اختر الشكل: الصورة كاملة، مربع أو دائري.</b>\n"
                      "{n3} <b>يصلك الملصق. لإضافته إلى حزمة ملصقاتك اضغط «كملف» ثم أرسله إلى @Stickers.</b>\n\n"
                      "<b>حتى {mb}MB، {stk_daily} ملصقات يومياً.</b>"),
        "faq_a_gift": ("{gift} <b>الهدية اليومية وحد التحميل</b>\n\n"
                       "{dl_ic} <b>{dl} تحميلات مجانية يومياً؛ ويتجدد الحد كل يوم.</b>\n"
                       "{gift} <b>اضغط «هدية يومية» كل يوم: تحصل على +{gift_n} تحميلات إضافية.</b>\n"
                       "{fire} <b>إذا ضغطتها {days} أيام متتالية تحصل على +{streak} أخرى.</b>"),
        "faq_a_inv": ("{inv_ic} <b>ادعُ أصدقاءك واربح</b>\n\n"
                      "{n1} <b>اضغط «ادعُ أصدقاءك» وشارك رابطك.</b>\n"
                      "{n2} <b>الأصدقاء الذين ينضمون برابطك يُحسبون لك.</b>\n"
                      "{n3} <b>أفضل 3 مدعوين في الأسبوع يفوزون بجوائز.</b>\n\n"
                      "{wait} <b>تنتهي المسابقة ليلة الأحد الساعة 3:00 (بالتوقيت الإثيوبي) ويبدأ أسبوع جديد.</b>"),
        "faq_a_add": ("{add_ic} <b>إضافة البوت إلى محادثة</b>\n\n"
                      "<b>اضغط «إضافة بوت إلى المحادثة» في القائمة الرئيسية ثم اختر المجموعة.</b>"),
        "faq_a_help": ("{faq_tv} <b>هل هناك مشكلة؟</b>\n\n"
                       "{dl_ic} <b>إذا فشل التحميل:</b>\n"
                       "<b>• تأكد أن الرابط كامل وصحيح.</b>\n"
                       "<b>• تأكد أن الفيديو ليس خاصاً أو محذوفاً.</b>\n"
                       "<b>• تأكد أنك لم تستهلك الحد المجاني اليوم ({dl}).</b>\n"
                       "<b>• لا يمكن إرسال ملف أكبر من 50MB.</b>\n"
                       "<b>• انتظر قليلاً وحاول مرة أخرى.</b>\n\n"
                       "{chat} <b>إذا استمرت المشكلة اضغط «الدعم والتعليمات» واكتب للمشرف.</b>"),
        "vm_intro": ("{mic1} <b>صوت ⇄ MP3</b> {hp} <b>| Voice</b> {mic2} <b>⇄ MP3</b>\n\n"
                     "<b>أرسل ملفاً، والبوت يتعرف على نوعه:</b>\n"
                     "{mic1} <b>رسالة صوتية ➝ ملف MP3</b>\n\n"
                     "<b>حتى {mb}MB و{mins} دقائق.</b>\n\n"
                     "{hp} {again}{mic1}"),
        "vm_name": ("{ok} <b>تم استلام رسالتك الصوتية!</b>\n\n"
                    "{pen} <b>اكتب اسماً لملف MP3:</b>\n"
                    "<b>أو اضغط «اسم عشوائي».</b>"),
        "vm_making": "{wait} <b>جاري المعالجة...</b>",
        "vm_done_mp3": "{done} <b>ملف MP3 جاهز</b> @{bot}\n\n{hp} {again}{mic1}",
        "vm_done_voice": "{done} <b>رسالتك الصوتية جاهزة</b> @{bot}\n\n{hp} {again}{mic1}",
        "vm_big": "{cross} <b>الملف أكبر من {mb}MB.</b>",
        "vm_long": "{cross} <b>المدة أطول من {mins} دقائق.</b>",
        "vm_resbig": "{cross} <b>الصوت طويل جداً: النتيجة ستتجاوز 50MB (حد تيليجرام).</b>",
        "vm_notaudio": "<b>يرجى إرسال ملف MP3 / صوت أو رسالة صوتية.</b>",
        "vm_fail": "{cross} <b>تعذر التحويل. جرّب ملفاً آخر.</b>",
        "vm_limit": "{cross} <b>استخدمتها {limit} مرات اليوم.</b>\n\n<b>حاول غداً (بعد منتصف الليل بتوقيت إثيوبيا).</b>",
        "vm_again": "ملف جديد",
        "vm_random": "🎲 اسم عشوائي",
        "vm_cancel": "إلغاء",
        "svc_fancy": "زخرفة الأسماء | Fancy Text",
        "f_intro": ("{pen} <b>زخرفة الأسماء</b>\n\n"
                    "{art} <b>اجعل اسمك جميلاً:</b>\n\n"
                    "<b>اكتب اسمك أو أي نص بالأحرف الإنجليزية.</b>\n"
                    "<b>مثال: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ والمزيد....</b>\n"
                    "<b>اضغط على الشكل الذي يعجبك لنسخه.</b> {hundred}"),
        "f_result": "{art} <b>تفضل:</b>",
        "f_tap": "{hundred} <b>اضغط على الشكل الذي يعجبك لنسخه.</b>",
        "f_nolatin": "<b>الأحرف العربية والأمهرية لا تتغير؛ تم إعطاء الزخارف فقط.</b>",
        "f_long": "<b>النص طويل جداً. الحد الأقصى {max} حرفاً.</b>",
        "f_again": "نص جديد",
        "f_back": "رجوع إلى خدمات أخرى",
        "svc_gift": "هدية يومية",
        "intro": ("{photo} <b>صورة ➝</b> {pdf} <b>PDF</b>\n\n"
                  "<b>أرسل صورك (حتى {max} صور).</b>\n"
                  "<b>للحصول على أفضل جودة أرسلها كملف (Document).</b>\n"
                  "<b>عند الانتهاء اضغط «إنشاء PDF».</b>"),
        "status": ("{photo} <b>الصور المستلمة: {n} / {max}</b>\n\n"
                   "<b>يمكنك إرسال المزيد أو الضغط على «إنشاء PDF».</b>"),
        "choose": ("{pdf} <b>اختر نوع الـ PDF:</b>\n\n"
                   "{photo} <b>الجودة الأصلية — الصور كما هي</b>\n"
                   "{pdf} <b>مسح ضوئي — أبيض وأسود، ساطع وواضح (للمستندات)</b>"),
        "making": "{wait} <b>جاري إنشاء الـ PDF...</b>",
        "ready": "{done} <b>ملف PDF جاهز — {pages} صفحة</b>\n\n<b>@{bot}</b>",
        "skipped": "\n<b>⚠️ تعذرت قراءة {k} ملف (تم تخطيه).</b>",
        "cancelled": "{trash} <b>تم الإلغاء.</b>",
        "too_many": "<b>⚠️ الحد الأقصى {max} صور.</b>",
        "too_big": "<b>⚠️ الملف أكبر من 20MB. أرسل ملفاً أصغر.</b>",
        "only_photos": "<b>⚠️ أرسل صوراً فقط.</b>",
        "no_photos": "أرسل صوراً أولاً",
        "expired": "انتهت الجلسة، ابدأ من جديد",
        "limit": "<b>⛔ لقد استنفدت الحد اليومي: {limit} ملفات PDF.</b>\n\n<b>حاول غداً (يتجدد عند منتصف الليل بتوقيت إثيوبيا).</b>",
        "fail": "<b>💔 تعذر إنشاء الـ PDF. أعد إرسال الصور.</b>",
        "b_done": "إنشاء PDF", "b_undo": "حذف الأخير", "b_clear": "مسح الكل", "b_cancel": "إلغاء",
        "b_orig": "الجودة الأصلية", "b_scan": "مسح ضوئي", "b_new": "PDF جديد", "b_share": "Share Bot 🚀",
        "share_text": "🔥 حوّل صورك إلى PDF وحمّل الفيديوهات مجاناً! جرّب هذا البوت:",
        "gift_new": ("{gift} <b>الهدية اليومية</b>\n\n{ok} <b>حصلت على +{amount} تحميلات إضافية اليوم!</b>\n\n"
                     "<b>🔥 الأيام المتتالية: {day} / {days}</b>\n"
                     "<b>في كل يوم {days} متتالٍ تحصل على +{bonus} إضافية.</b>\n\n"
                     "<b>📥 اليوم: {used} / {limit}</b>\n<b>عد غداً!</b>"),
        "gift_again": ("{gift} <b>الهدية اليومية</b>\n\n<b>لقد أخذت هدية اليوم ✅</b>\n\n"
                       "<b>🔥 الأيام المتتالية: {day} / {days}</b>\n"
                       "<b>📥 اليوم: {used} / {limit}</b>\n\n"
                       "<b>عد غداً (بعد منتصف الليل بتوقيت إثيوبيا)!</b>"),
    },
}


# =====================================================================
# PDF engine (pure functions, no Telegram)
# =====================================================================
_SCAN_LUT = [0 if p < 95 else 255 if p > 190 else int((p - 95) * 255 / 95) for p in range(256)]


def scan_filter(im):
    """Document-scanner look: flatten uneven light/shadows, white paper, dark crisp ink."""
    g = ImageOps.grayscale(im)
    # Dark background + light text (dark-mode screenshots, chalkboards): flip it first, otherwise the
    # filter drops the text and draws black halos around it.
    hist = g.histogram()
    total = sum(hist) or 1
    if sum(i * c for i, c in enumerate(hist)) / total < 110:
        g = ImageOps.invert(g)
    radius = max(12, max(g.size) // 40)
    bg = g.filter(ImageFilter.GaussianBlur(radius))
    diff = ImageChops.subtract(bg, g, 0.4)          # >0 where the pixel is darker than its surroundings
    out = ImageOps.invert(diff)                      # paper ~255, ink darker
    out = ImageOps.autocontrast(out, cutoff=1)
    return out.point(_SCAN_LUT)


def _page(blob, mode, small=False):
    """-> (jpeg_bytes, width, height, components)"""
    im = Image.open(io.BytesIO(blob))
    orient = None
    try:
        orient = im.getexif().get(274)
    except Exception:
        pass
    if (mode == "o" and not small and im.format == "JPEG" and im.mode in ("RGB", "L")
            and orient in (None, 1) and len(blob) <= 4 * 1024 * 1024):
        w, h = im.size
        return blob, w, h, (3 if im.mode == "RGB" else 1)      # embedded untouched: zero quality loss
    maxside = 1800 if small else (2200 if mode == "s" else 3000)
    try:
        im.draft("RGB", (maxside, maxside))
    except Exception:
        pass
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im.thumbnail((maxside, maxside))
    if mode == "s":
        im, comps = scan_filter(im.convert("RGB")), 1
    else:
        im, comps = im.convert("RGB"), 3
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=80 if small else (88 if mode == "s" else 92), optimize=True)
    w, h = im.size
    return buf.getvalue(), w, h, comps


def write_pdf(pages):
    """Tiny PDF writer: every page is one JPEG scaled to fit A4 (long side 842 pt)."""
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = []

    def add(b):
        offsets.append(len(out))
        out.extend(b)

    n = len(pages)
    add(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")
    kids = " ".join(f"{3 + 3 * i} 0 R" for i in range(n))
    add(f"2 0 obj\n<< /Type /Pages /Kids [{kids}] /Count {n} >>\nendobj\n".encode())
    for i, (jpg, w, h, comps) in enumerate(pages):
        scale = 842.0 / max(w, h)
        pw, ph = w * scale, h * scale
        page, cont, img = 3 + 3 * i, 4 + 3 * i, 5 + 3 * i
        add(f"{page} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {pw:.2f} {ph:.2f}] "
            f"/Resources << /XObject << /Im0 {img} 0 R >> >> /Contents {cont} 0 R >>\nendobj\n".encode())
        content = f"q {pw:.2f} 0 0 {ph:.2f} 0 0 cm /Im0 Do Q".encode()
        add(f"{cont} 0 obj\n<< /Length {len(content)} >>\nstream\n".encode() + content + b"\nendstream\nendobj\n")
        cs = "/DeviceRGB" if comps == 3 else "/DeviceGray"
        add(f"{img} 0 obj\n<< /Type /XObject /Subtype /Image /Width {w} /Height {h} /ColorSpace {cs} "
            f"/BitsPerComponent 8 /Filter /DCTDecode /Length {len(jpg)} >>\nstream\n".encode()
            + jpg + b"\nendstream\nendobj\n")
    xref = len(out)
    out.extend(f"xref\n0 {len(offsets) + 1}\n".encode())
    out.extend(b"0000000000 65535 f \n")
    for off in offsets:
        out.extend(f"{off:010d} 00000 n \n".encode())
    out.extend(f"trailer\n<< /Size {len(offsets) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    return bytes(out)


def make_pdf(blobs, mode):
    """-> (pdf_bytes or None, pages, skipped)"""
    for small in (False, True):
        pages, skipped = [], 0
        for b in blobs:
            try:
                pages.append(_page(b, mode, small))
            except Exception as ex:
                print("PDF page error:", ex)
                skipped += 1
        if not pages:
            return None, 0, skipped
        pdf = write_pdf(pages)
        if len(pdf) <= MAX_PDF:
            return pdf, len(pages), skipped
    return None, 0, skipped


def with_pro(make):
    """Adds a 💎 Pro button under a 'daily limit reached' message."""
    def m(ic):
        kb = make(ic)
        rows = [list(r) for r in kb.inline_keyboard] + [[Bt("💎 Pro", "pro_menu", style="primary")]]
        return InlineKeyboardMarkup(rows)
    return m


# =====================================================================
def setup_tools(application, users_col, admin_id, translations, send_menu, require_join=None):
    async def lang_of(uid):
        try:
            d = await asyncio.to_thread(users_col.find_one, {"_id": uid}, {"lang": 1})
            lang = d.get("lang") if d else None
        except Exception:
            lang = None
        return lang if lang in TX else "am"

    def T(lang, key, **kw):
        return TX[lang][key].format(**EMJ, **kw)

    # ---------------- daily gift (sync, Mongo) ----------------
    def claim_gift_sync(uid):
        today = eat_day()
        yesterday = eat_day(utcnow() - timedelta(days=1))
        users_col.update_one({"_id": uid}, {"$setOnInsert": {"msg_count": 0}}, upsert=True)
        d = users_col.find_one({"_id": uid}, {"gift_date": 1, "gift_streak": 1}) or {}
        if d.get("gift_date") == today:
            return "again", d.get("gift_streak", 1), 0
        streak = d.get("gift_streak", 0) + 1 if d.get("gift_date") == yesterday else 1
        amount = GIFT_BONUS + (STREAK_BONUS if streak % STREAK_DAYS == 0 else 0)
        r = users_col.update_one({"_id": uid, "gift_date": {"$ne": today}},
                                 {"$set": {"gift_date": today, "gift_streak": streak}})
        if r.modified_count != 1:
            return "again", streak, 0
        users_col.update_one({"_id": uid, "dl_date": {"$ne": today}},
                             {"$set": {"dl_date": today, "dl_count": 0, "dl_bonus": 0}})
        users_col.update_one({"_id": uid}, {"$inc": {"dl_bonus": amount}})
        return "ok", streak, amount

    def usage_sync(uid):
        d = users_col.find_one({"_id": uid}, {"dl_date": 1, "dl_count": 1, "dl_bonus": 1}) or {}
        if d.get("dl_date") == eat_day():
            return d.get("dl_count", 0), pro.lim(uid, DAILY_LIMIT, "dl") + d.get("dl_bonus", 0)
        return 0, pro.lim(uid, DAILY_LIMIT, "dl")

    def take_pdf_sync(uid):
        if uid == admin_id:
            return True
        today = eat_day()
        users_col.update_one({"_id": uid}, {"$setOnInsert": {"msg_count": 0}}, upsert=True)
        users_col.update_one({"_id": uid, "pdf_date": {"$ne": today}}, {"$set": {"pdf_date": today, "pdf_count": 0}})
        r = users_col.update_one({"_id": uid, "pdf_date": today, "pdf_count": {"$lt": pro.lim(uid, PDF_DAILY, "pdf")}},
                                 {"$inc": {"pdf_count": 1}})
        return r.modified_count == 1

    def refund_pdf_sync(uid):
        if uid != admin_id:
            users_col.update_one({"_id": uid, "pdf_date": eat_day(), "pdf_count": {"$gt": 0}},
                                 {"$inc": {"pdf_count": -1}})

    def take_vm_sync(uid):
        if uid == admin_id:
            return True
        today = eat_day()
        users_col.update_one({"_id": uid}, {"$setOnInsert": {"msg_count": 0}}, upsert=True)
        users_col.update_one({"_id": uid, "vm_date": {"$ne": today}}, {"$set": {"vm_date": today, "vm_count": 0}})
        r = users_col.update_one({"_id": uid, "vm_date": today, "vm_count": {"$lt": pro.lim(uid, VM_DAILY, "vm")}},
                                 {"$inc": {"vm_count": 1}})
        return r.modified_count == 1

    def refund_vm_sync(uid):
        if uid != admin_id:
            users_col.update_one({"_id": uid, "vm_date": eat_day(), "vm_count": {"$gt": 0}},
                                 {"$inc": {"vm_count": -1}})

    def take_qr_sync(uid):
        if uid == admin_id:
            return True
        today = eat_day()
        users_col.update_one({"_id": uid}, {"$setOnInsert": {"msg_count": 0}}, upsert=True)
        users_col.update_one({"_id": uid, "qr_date": {"$ne": today}}, {"$set": {"qr_date": today, "qr_count": 0}})
        r = users_col.update_one({"_id": uid, "qr_date": today, "qr_count": {"$lt": pro.lim(uid, QR_DAILY, "qr")}},
                                 {"$inc": {"qr_count": 1}})
        return r.modified_count == 1

    def refund_qr_sync(uid):
        if uid != admin_id:
            users_col.update_one({"_id": uid, "qr_date": eat_day(), "qr_count": {"$gt": 0}},
                                 {"$inc": {"qr_count": -1}})

    def take_stk_sync(uid):
        if uid == admin_id:
            return True
        today = eat_day()
        users_col.update_one({"_id": uid}, {"$setOnInsert": {"msg_count": 0}}, upsert=True)
        users_col.update_one({"_id": uid, "stk_date": {"$ne": today}}, {"$set": {"stk_date": today, "stk_count": 0}})
        r = users_col.update_one({"_id": uid, "stk_date": today, "stk_count": {"$lt": pro.lim(uid, STK_DAILY, "stk")}},
                                 {"$inc": {"stk_count": 1}})
        return r.modified_count == 1

    def refund_stk_sync(uid):
        if uid != admin_id:
            users_col.update_one({"_id": uid, "stk_date": eat_day(), "stk_count": {"$gt": 0}},
                                 {"$inc": {"stk_count": -1}})

    def take_cut_sync(uid):
        if uid == admin_id:
            return True
        today = eat_day()
        users_col.update_one({"_id": uid}, {"$setOnInsert": {"msg_count": 0}}, upsert=True)
        users_col.update_one({"_id": uid, "cut_date": {"$ne": today}}, {"$set": {"cut_date": today, "cut_count": 0}})
        r = users_col.update_one({"_id": uid, "cut_date": today, "cut_count": {"$lt": pro.lim(uid, CUT_DAILY, "cut")}},
                                 {"$inc": {"cut_count": 1}})
        return r.modified_count == 1

    def refund_cut_sync(uid):
        if uid != admin_id:
            users_col.update_one({"_id": uid, "cut_date": eat_day(), "cut_count": {"$gt": 0}},
                                 {"$inc": {"cut_count": -1}})

    # ---------------- keyboards ----------------
    def back_row(lang, ic):
        return [Bt(translations[lang]["btn_back"], "cmd_back", style="primary", icon=ICON["back"], ic=ic)]

    def kb_status(lang):
        def make(ic):
            L = TX[lang]
            return InlineKeyboardMarkup([
                [Bt(L["b_done"], "pdf_done", style="success", icon=ICON["pdf"], ic=ic)],
                [Bt(L["b_undo"], "pdf_undo", style="primary", icon=ICON["cross"], ic=ic),
                 Bt(L["b_clear"], "pdf_clear", style="danger", icon=ICON["trash"], ic=ic)],
            ])
        return make

    def kb_cancel(lang):
        return lambda ic: InlineKeyboardMarkup(
            [[Bt(TX[lang]["b_cancel"], "pdf_cancel", style="danger", icon=ICON["trash"], ic=ic)]])

    def kb_choose(lang):
        def make(ic):
            L = TX[lang]
            return InlineKeyboardMarkup([
                [Bt(L["b_orig"], "pdf_t:o", style="success", icon=ICON["photo"], ic=ic)],
                [Bt(L["b_scan"], "pdf_t:s", style="primary", icon=ICON["pdf"], ic=ic)],
                [Bt(L["b_cancel"], "pdf_cancel", style="danger", icon=ICON["trash"], ic=ic)],
            ])
        return make

    def kb_back(lang):
        return lambda ic: InlineKeyboardMarkup([back_row(lang, ic)])

    # ---------------- state ----------------
    def get_st(context):
        st = context.user_data.get("pdf")
        if st and time.time() - st["ts"] > PDF_TTL:
            st["alive"] = False
            context.user_data.pop("pdf", None)
            return None
        return st

    def drop_st(context):
        context.user_data.pop("vm", None)
        context.user_data.pop("qr", None)
        context.user_data.pop("stk", None)
        context.user_data.pop("cut", None)
        st = context.user_data.pop("pdf", None)
        if st:
            st["alive"] = False

    async def clear_pdf(update, context):
        drop_st(context)
        context.user_data.pop("fancy", None)

    def new_st(chat_id):
        return {"files": [], "ts": time.time(), "tick": 0, "status_id": None, "chat": chat_id,
                "step": "collect", "alive": True, "warn": 0}

    # ---------------- sub-menu + gift ----------------
    async def on_services(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        L = TX[lang]

        def make(ic):
            return InlineKeyboardMarkup([
                [Bt(L["svc_pdf"], "pdf_start", style="success", icon=ICON["photo"], ic=ic)],
                [Bt(L["svc_fancy"], "fancy_start", style="success", icon=ICON["pen"], ic=ic)],
                [Bt(L["svc_vm"], "vm_start", style="success", icon=ICON["mic1"], ic=ic)],
                *([[Bt(L["svc_qr"], "qr_start", style="success", icon=ICON["qr_cam"], ic=ic)]] if HAVE_QR else []),
                *([[Bt(L["svc_stk"], "stk_start", style="success", icon=ICON["art"], ic=ic)]] if HAVE_PIL else []),
                [Bt(L["svc_cut"], "cut_start", style="success", icon=ICON["cut_btn"], ic=ic)],
                [Bt(L["svc_gift"], "cmd_gift", style="success", icon=ICON["gift"], ic=ic)],
                back_row(lang, ic),
            ])
        try:
            if getattr(q.message, "text", None):
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "svc_title"), make)
            else:
                # the button sat under a sticker / photo / voice / file: there is no text to edit,
                # so the menu comes as a new message and the old buttons are removed
                await attempt(lambda t, kb: context.bot.send_message(
                    q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), T(lang, "svc_title"), make)
                try:
                    await q.edit_message_reply_markup(reply_markup=None)
                except Exception:
                    pass
        except Exception as ex:
            print("Services menu error:", ex)
        raise ApplicationHandlerStop

    async def on_gift(update, context):
        q = update.callback_query
        await q.answer()
        uid = q.from_user.id
        lang = await lang_of(uid)
        try:
            status, streak, amount = await asyncio.to_thread(claim_gift_sync, uid)
            used, limit = await asyncio.to_thread(usage_sync, uid)
            day = ((streak - 1) % STREAK_DAYS) + 1
            key = "gift_new" if status == "ok" else "gift_again"
            text = T(lang, key, amount=amount, day=day, days=STREAK_DAYS, bonus=STREAK_BONUS,
                     used=used, limit=limit)
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          text, kb_back(lang))
        except Exception as ex:
            print("Daily gift error:", ex)
        raise ApplicationHandlerStop

    # ---------------- Photo -> PDF ----------------
    async def joined_or_ask(update, context):
        """Force-join check (same message as for links). False = the user must join first."""
        if require_join is None:
            return True
        context.user_data["join_for"] = "pdf"
        ok = await require_join(update, context)
        if ok:
            context.user_data.pop("join_for", None)
        return ok

    async def show_intro(send, lang):
        await attempt(send, T(lang, "intro", max=MAX_PHOTOS), kb_cancel(lang))

    async def on_pdf_start(update, context):
        q = update.callback_query
        if not HAVE_PIL:
            await q.answer("Photo → PDF is not available right now.", show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        if not await joined_or_ask(update, context):
            raise ApplicationHandlerStop
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data["pdf"] = new_st(q.message.chat_id)
        try:
            await show_intro(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"), lang)
        except Exception as ex:
            print("PDF intro error:", ex)
        raise ApplicationHandlerStop

    async def on_pdf_new(update, context):
        q = update.callback_query
        await q.answer()
        if not await joined_or_ask(update, context):
            raise ApplicationHandlerStop
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data["pdf"] = new_st(q.message.chat_id)
        try:
            await show_intro(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), lang)
        except Exception as ex:
            print("PDF new error:", ex)
        raise ApplicationHandlerStop

    async def refresh_later(app, st, lang, my_tick):
        """Waits a moment so an album of photos produces ONE status message, not ten."""
        await asyncio.sleep(1.0)
        if not st["alive"] or st["tick"] != my_tick or st["step"] != "collect":
            return
        if st["status_id"]:
            try:
                await app.bot.delete_message(st["chat"], st["status_id"])
            except Exception:
                pass
        text = T(lang, "status", n=len(st["files"]), max=MAX_PHOTOS)
        try:
            m = await attempt(lambda t, kb: app.bot.send_message(st["chat"], t, reply_markup=kb, parse_mode="HTML"),
                              text, kb_status(lang))
            st["status_id"] = m.message_id
        except Exception as ex:
            print("PDF status error:", ex)

    async def collect(update, context):
        st = get_st(context)
        if not st or st["step"] == "busy":
            return                                    # not in PDF mode -> the normal bot handles it
        msg = update.message
        if not msg:
            return
        uid = update.effective_user.id
        lang = await lang_of(uid)
        if msg.photo:
            fid, size = msg.photo[-1].file_id, msg.photo[-1].file_size
        elif msg.document and (msg.document.mime_type or "").startswith("image/"):
            fid, size = msg.document.file_id, msg.document.file_size
        else:
            await msg.reply_text(T(lang, "only_photos"), parse_mode="HTML")
            raise ApplicationHandlerStop
        if size and size > MAX_FILE:
            await msg.reply_text(T(lang, "too_big"), parse_mode="HTML")
            raise ApplicationHandlerStop
        maxp = await asyncio.to_thread(pro.max_photos, uid, MAX_PHOTOS)
        if len(st["files"]) >= maxp:
            if time.time() - st["warn"] > 4:
                st["warn"] = time.time()
                await msg.reply_text(T(lang, "too_many", max=maxp), parse_mode="HTML")
            raise ApplicationHandlerStop
        st["files"].append(fid)
        st["ts"] = time.time()
        st["tick"] += 1
        st["step"] = "collect"
        context.application.create_task(refresh_later(context.application, st, lang, st["tick"]))
        raise ApplicationHandlerStop

    async def on_pdf_cb(update, context):
        q = update.callback_query
        uid = q.from_user.id
        d = q.data
        lang = await lang_of(uid)
        L = TX[lang]
        st = get_st(context)
        try:
            if d == "pdf_cancel":
                await q.answer()
                drop_st(context)
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "cancelled"), kb_back(lang))
            elif not st:
                await q.answer(L["expired"], show_alert=True)
            elif d == "pdf_done":
                if not st["files"]:
                    await q.answer(L["no_photos"], show_alert=True)
                else:
                    await q.answer()
                    if await joined_or_ask(update, context):        # force join again before converting
                        st["step"] = "type"
                        await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                                      T(lang, "choose"), kb_choose(lang))
            elif d in ("pdf_undo", "pdf_clear"):
                await q.answer()
                if d == "pdf_undo" and st["files"]:
                    st["files"].pop()
                if d == "pdf_clear":
                    st["files"].clear()
                st["ts"] = time.time()
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "status", n=len(st["files"]), max=MAX_PHOTOS), kb_status(lang))
            elif d.startswith("pdf_t:"):
                await q.answer()
                if st["step"] == "busy":
                    return
                await build_and_send(update, context, st, lang, d.split(":")[1])
        except Exception as ex:
            print("PDF callback error:", ex)
        raise ApplicationHandlerStop

    async def build_and_send(update, context, st, lang, mode):
        q = update.callback_query
        uid = q.from_user.id
        chat_id = q.message.chat_id
        L = TX[lang]
        if not await asyncio.to_thread(take_pdf_sync, uid):
            drop_st(context)
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "limit", limit=await asyncio.to_thread(pro.lim, uid, PDF_DAILY, "pdf")), with_pro(kb_back(lang)))
            return
        st["step"] = "busy"
        await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                      T(lang, "making"), lambda ic: None)
        ok = False
        try:
            blobs = []
            for fid in list(st["files"]):
                try:
                    f = await context.bot.get_file(fid)
                    blobs.append(bytes(await f.download_as_bytearray()))
                except Exception as ex:
                    print("PDF download error:", ex)
            skipped_dl = len(st["files"]) - len(blobs)
            pdf, pages, skipped = (None, 0, 0)
            if blobs:
                pdf, pages, skipped = await asyncio.to_thread(make_pdf, blobs, mode)
            blobs.clear()
            if pdf:
                name = f"Photos_{(utcnow() + timedelta(hours=3)).strftime('%d-%m-%Y')}.pdf"
                bot_name = context.bot.username or "mame_posts_bot"
                caption = T(lang, "ready", pages=pages, bot=bot_name)
                if skipped + skipped_dl:
                    caption += L["skipped"].format(k=skipped + skipped_dl)
                share = (f"https://t.me/share/url?url={quote(f'https://t.me/{bot_name}?start=share', safe='')}"
                         f"&text={quote(L['share_text'], safe='')}")

                def kb(ic):
                    return InlineKeyboardMarkup([
                        [Bt(L["b_new"], "pdf_new", style="success", icon=ICON["again"], ic=ic),
                         Bt(L["b_share"], url=share, style="primary", icon=ICON["link"], ic=ic)],
                        [Bt(translations[lang]["btn_back"], "pdf_menu", style="primary", icon=ICON["back"], ic=ic)],
                    ])

                async def send(t, k):
                    return await context.bot.send_document(
                        chat_id, document=io.BytesIO(pdf), filename=name, caption=t, reply_markup=k,
                        parse_mode="HTML", read_timeout=120, write_timeout=120, connect_timeout=30)
                await attempt(send, caption, kb)
                ok = True
        except Exception as ex:
            print("PDF build error:", ex)
        drop_st(context)
        if ok:
            if uid != admin_id:
                await asyncio.to_thread(bump_stat, users_col, None, "pdfs")
            try:
                await q.message.delete()
            except Exception:
                pass
        else:
            await asyncio.to_thread(refund_pdf_sync, uid)
            try:
                await attempt(lambda t, k: q.edit_message_text(t, reply_markup=k, parse_mode="HTML"),
                              T(lang, "fail"), kb_back(lang))
            except Exception:
                pass

    # ---------------- Fancy Text ----------------
    def kb_fancy(lang, again=False):
        def make(ic):
            L = TX[lang]
            rows = []
            if again:
                rows.append([Bt(L["f_again"], "fancy_again", style="success", icon=ICON["again"], ic=ic)])
            rows.append([Bt(L["f_back"], "cmd_services", style="primary", icon=ICON["back"], ic=ic)])
            return InlineKeyboardMarkup(rows)
        return make

    async def on_fancy_start(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data["fancy"] = {"ts": time.time()}
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "f_intro"), kb_fancy(lang))
        except Exception as ex:
            print("Fancy start error:", ex)
        raise ApplicationHandlerStop

    async def on_fancy_again(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        context.user_data["fancy"] = {"ts": time.time()}
        try:
            await attempt(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), T(lang, "f_intro"), kb_fancy(lang))
        except Exception as ex:
            print("Fancy again error:", ex)
        raise ApplicationHandlerStop

    async def fancy_text(update, context):
        st = context.user_data.get("fancy")
        if not st:
            return
        if time.time() - st["ts"] > FANCY_TTL:
            context.user_data.pop("fancy", None)
            return
        msg = update.message
        text = (msg.text or "").strip()
        low = text.lower()
        if not text or "http" in low or "www." in low:      # a link -> the downloader handles it
            return
        if text == "🏠 Menu":                                # the bottom menu button leaves the tool
            context.user_data.pop("fancy", None)
            return
        uid = update.effective_user.id
        lang = await lang_of(uid)
        try:
            if len(text) > FANCY_MAX:
                await msg.reply_text(T(lang, "f_long", max=FANCY_MAX), parse_mode="HTML")
                raise ApplicationHandlerStop
            latin, lines = fancy_lines(text)
            out = [T(lang, "f_result"), ""] + [f"<code>{html.escape(x)}</code>" for x in lines] + [""]
            if not latin:
                out += [TX[lang]["f_nolatin"], ""]
            out.append(T(lang, "f_tap"))
            st["ts"] = time.time()
            await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                          "\n".join(out), kb_fancy(lang, again=True))
            await asyncio.to_thread(bump_stat, users_col, None, "fancy")
        except ApplicationHandlerStop:
            raise
        except Exception as ex:
            print("Fancy text error:", ex)
        raise ApplicationHandlerStop

    # ---------------- Voice <-> MP3 ----------------
    def kb_vm_intro(lang):
        def make(ic):
            return InlineKeyboardMarkup([[Bt(TX[lang]["f_back"], "cmd_services", style="primary",
                                             icon=ICON["back"], ic=ic)]])
        return make

    def kb_vm_name(lang):
        def make(ic):
            L = TX[lang]
            return InlineKeyboardMarkup([
                [Bt(L["vm_random"], "vm_rnd", style="success")],
                [Bt(L["vm_cancel"], "vm_cancel", style="danger", icon=ICON["trash"], ic=ic)],
            ])
        return make

    def kb_vm_done(lang):
        def make(ic):
            L = TX[lang]
            return InlineKeyboardMarkup([
                [Bt(L["vm_again"], "vm_again", style="success", icon=ICON["again"], ic=ic)],
                [Bt(L["f_back"], "cmd_services", style="primary", icon=ICON["back"], ic=ic)],
            ])
        return make

    def vm_get(context):
        st = context.user_data.get("vm")
        if st and time.time() - st["ts"] > VM_TTL:
            context.user_data.pop("vm", None)
            return None
        return st

    def vm_intro_text(lang):
        return T(lang, "vm_intro", mb=MAX_FILE // (1024 * 1024), mins=VM_MAX_MIN)

    async def on_vm_start(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data.pop("fancy", None)
        context.user_data["vm"] = {"ts": time.time(), "step": "file"}
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          vm_intro_text(lang), kb_vm_intro(lang))
        except Exception as ex:
            print("Voice start error:", ex)
        raise ApplicationHandlerStop

    async def on_vm_again(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data["vm"] = {"ts": time.time(), "step": "file"}
        try:
            await attempt(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), vm_intro_text(lang), kb_vm_intro(lang))
        except Exception as ex:
            print("Voice again error:", ex)
        raise ApplicationHandlerStop

    async def run_vm(context, chat_id, uid, st, lang, name=None):
        """Converts the file kept in `st`. For 'to_mp3' `name` is the file name chosen by the user."""
        st["step"] = "busy"
        bot = context.bot
        try:
            if not await asyncio.to_thread(take_vm_sync, uid):
                await bot.send_message(chat_id, T(lang, "vm_limit", limit=await asyncio.to_thread(pro.lim, uid, VM_DAILY, "vm")), parse_mode="HTML",
                                       reply_markup=InlineKeyboardMarkup([[Bt("💎 Pro", "pro_menu", style="primary")]]))
                return
            status = await bot.send_message(chat_id, T(lang, "vm_making"), parse_mode="HTML")
            done = False
            try:
                async with vm_semaphore():
                    tg_file = await bot.get_file(st["file_id"])
                    data = bytes(await tg_file.download_as_bytearray())
                    vmm = await asyncio.to_thread(pro.vm_max_min, uid, VM_MAX_MIN)
                    msc = await asyncio.to_thread(pro.send_cap, uid)
                    out = await asyncio.to_thread(convert_audio, data, st["kind"], st.get("dur"), vmm, msc)
                bot_name = bot.username or "mame_posts_bot"
                if st["kind"] == "to_mp3":
                    fname = name or random_name()
                    text = T(lang, "vm_done_mp3", bot=bot_name)
                    await attempt(lambda t, kb: bot.send_audio(
                        chat_id, audio=io.BytesIO(out), filename=f"{fname}.mp3", title=fname,
                        performer="🎧 Mame Posts Bot", caption=t, parse_mode="HTML", reply_markup=kb),
                        text, kb_vm_done(lang))
                else:
                    text = T(lang, "vm_done_voice", bot=bot_name)
                    await attempt(lambda t, kb: bot.send_voice(
                        chat_id, voice=io.BytesIO(out), caption=t, parse_mode="HTML", reply_markup=kb),
                        text, kb_vm_done(lang))
                done = True
                await asyncio.to_thread(bump_stat, users_col, None, "voice")
                try:
                    await bot.delete_message(chat_id, status.message_id)
                except Exception:
                    pass
            except AudioTooManyMinutes:
                await asyncio.to_thread(refund_vm_sync, uid)
                try:
                    await bot.edit_message_text(T(lang, "vm_long", mins=VM_MAX_MIN), chat_id=chat_id,
                                                message_id=status.message_id, parse_mode="HTML")
                except Exception:
                    pass
            except AudioTooLong:
                await asyncio.to_thread(refund_vm_sync, uid)
                try:
                    await bot.edit_message_text(T(lang, "vm_resbig"), chat_id=chat_id,
                                                message_id=status.message_id, parse_mode="HTML")
                except Exception:
                    pass
            except Exception as ex:
                print("Voice convert error:", ex)
                await asyncio.to_thread(refund_vm_sync, uid)
                try:
                    await bot.edit_message_text(T(lang, "vm_fail"), chat_id=chat_id,
                                                message_id=status.message_id, parse_mode="HTML")
                except Exception:
                    pass
            _ = done
        finally:
            context.user_data.pop("vm", None)

    async def vm_message(update, context):
        st = vm_get(context)
        if not st:
            return
        msg = update.message
        text = (msg.text or "").strip()
        low = text.lower()
        if text == "🏠 Menu":                                    # the bottom menu button leaves the tool
            context.user_data.pop("vm", None)
            return
        if msg.text and ("http" in low or "www." in low):       # a link -> the downloader handles it
            return
        uid = update.effective_user.id
        chat_id = update.effective_chat.id
        lang = await lang_of(uid)
        if st["step"] == "busy":
            raise ApplicationHandlerStop
        if st["step"] == "file":
            kind, f = None, None
            if msg.voice:
                kind, f = "to_mp3", msg.voice
            elif msg.audio:
                kind, f = "to_voice", msg.audio
            elif msg.document:
                fname = (msg.document.file_name or "").lower()
                mime = (msg.document.mime_type or "").lower()
                if mime.startswith("audio/") or fname.endswith(VM_AUDIO_EXT):
                    f = msg.document
                    kind = "to_mp3" if fname.endswith((".ogg", ".oga", ".opus")) else "to_voice"
            if not f:
                await msg.reply_text(T(lang, "vm_notaudio"), parse_mode="HTML")
                raise ApplicationHandlerStop
            ain = await asyncio.to_thread(pro.audio_in_limit, uid)
            if (f.file_size or 0) > ain:
                await msg.reply_text(T(lang, "vm_big", mb=ain // (1024 * 1024)), parse_mode="HTML")
                raise ApplicationHandlerStop
            dur = getattr(f, "duration", None)
            vmm = await asyncio.to_thread(pro.vm_max_min, uid, VM_MAX_MIN)
            if dur and dur > vmm * 60 + 2:
                await msg.reply_text(T(lang, "vm_long", mins=vmm), parse_mode="HTML")
                raise ApplicationHandlerStop
            st.update(kind=kind, file_id=f.file_id, dur=dur, ts=time.time())
            if kind == "to_voice":                               # a voice message has no file name
                await run_vm(context, chat_id, uid, st, lang)
            else:
                st["step"] = "name"
                await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "vm_name"), kb_vm_name(lang))
            raise ApplicationHandlerStop
        if st["step"] == "name":
            name = clean_name(text) if msg.text else ""
            if not name:
                await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "vm_name"), kb_vm_name(lang))
                raise ApplicationHandlerStop
            await run_vm(context, chat_id, uid, st, lang, name)
            raise ApplicationHandlerStop

    async def on_vm_cb(update, context):
        q = update.callback_query
        await q.answer()
        uid = q.from_user.id
        st = vm_get(context)
        if q.data == "vm_cancel":
            context.user_data.pop("vm", None)
            await on_services(update, context)                  # shows "Other services" again
            return
        if not st or st.get("step") != "name":
            raise ApplicationHandlerStop
        lang = await lang_of(uid)
        await run_vm(context, q.message.chat_id, uid, st, lang, random_name())
        raise ApplicationHandlerStop

    # ---------------- QR Code maker ----------------
    QR_ASK = {"link": "qr_ask_link", "phone": "qr_ask_phone", "wa": "qr_ask_wa", "tg": "qr_ask_tg"}

    def kb_qr_types(lang):
        def make(ic):
            L = TX[lang]
            return InlineKeyboardMarkup([
                [Bt(L["qr_t_link"], "qr_t:link", style="success")],
                [Bt(L["qr_t_wifi"], "qr_t:wifi", style="success"),
                 Bt(L["qr_t_phone"], "qr_t:phone", style="success")],
                [Bt(L["qr_t_wa"], "qr_t:wa", style="success"),
                 Bt(L["qr_t_tg"], "qr_t:tg", style="success")],
                [Bt(L["f_back"], "cmd_services", style="primary", icon=ICON["back"], ic=ic)],
            ])
        return make

    def kb_qr_cancel(lang):
        return lambda ic: InlineKeyboardMarkup(
            [[Bt(TX[lang]["b_cancel"], "qr_start", style="danger", icon=ICON["trash"], ic=ic)]])

    def kb_qr_color(lang):
        def make(ic):
            L = TX[lang]
            return InlineKeyboardMarkup([
                [Bt(L["qr_c_k"], "qr_c:k", style="primary"), Bt(L["qr_c_b"], "qr_c:b", style="primary")],
                [Bt(L["qr_c_g"], "qr_c:g", style="primary"), Bt(L["qr_c_r"], "qr_c:r", style="primary")],
                [Bt(L["b_cancel"], "qr_start", style="danger", icon=ICON["trash"], ic=ic)],
            ])
        return make

    def kb_qr_done(lang, with_file=True):
        def make(ic):
            L = TX[lang]
            rows = []
            if with_file:
                rows.append([Bt(L["qr_b_file"], "qr_file", style="primary")])
            rows.append([Bt(L["qr_b_again"], "qr_again", style="success", icon=ICON["again"], ic=ic)])
            rows.append([Bt(L["f_back"], "cmd_services", style="primary", icon=ICON["back"], ic=ic)])
            return InlineKeyboardMarkup(rows)
        return make

    def qr_get(context):
        st = context.user_data.get("qr")
        if st and time.time() - st["ts"] > QR_TTL:
            context.user_data.pop("qr", None)
            return None
        return st

    async def on_qr_start(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data.pop("fancy", None)
        context.user_data["qr"] = {"ts": time.time(), "step": "type"}
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "qr_title"), kb_qr_types(lang))
        except Exception as ex:
            print("QR start error:", ex)
        raise ApplicationHandlerStop

    async def on_qr_again(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data["qr"] = {"ts": time.time(), "step": "type"}
        try:
            await attempt(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), T(lang, "qr_title"), kb_qr_types(lang))
        except Exception as ex:
            print("QR again error:", ex)
        raise ApplicationHandlerStop

    async def on_qr_type(update, context):
        q = update.callback_query
        lang = await lang_of(q.from_user.id)
        st = qr_get(context)
        if not st:
            await q.answer(TX[lang]["expired"], show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        kind = q.data.split(":", 1)[1]
        st.update(ts=time.time(), kind=kind, png=None)
        if kind == "wifi":
            st["step"] = "wifi_name"
            text_key = "qr_ask_wifi"
        else:
            st["step"] = "input"
            text_key = QR_ASK.get(kind, "qr_ask_link")
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, text_key, max=QR_MAX), kb_qr_cancel(lang))
        except Exception as ex:
            print("QR type error:", ex)
        raise ApplicationHandlerStop

    async def qr_text(update, context):
        st = qr_get(context)
        msg = update.message
        if not st or not msg or not msg.text:
            return
        step = st.get("step")
        if step not in ("input", "wifi_name", "wifi_pass"):
            return
        text = msg.text.strip()
        if text == "🏠 Menu":                                # the bottom menu button leaves the tool
            context.user_data.pop("qr", None)
            return
        uid = update.effective_user.id
        lang = await lang_of(uid)
        kind = st["kind"]
        try:
            data = None
            if step == "wifi_name":
                if not text or len(text) > 32:
                    await msg.reply_text(T(lang, "qr_bad_wifi"), parse_mode="HTML")
                    raise ApplicationHandlerStop
                st.update(ssid=text, step="wifi_pass", ts=time.time())
                await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "qr_ask_pass"), kb_qr_cancel(lang))
                raise ApplicationHandlerStop
            if step == "wifi_pass":
                pw = "" if text == "-" else text
                try:
                    await msg.delete()                       # do not leave the password in the chat
                except Exception:
                    pass
                if pw and not 8 <= len(pw) <= 63:
                    await context.bot.send_message(msg.chat_id, T(lang, "qr_bad_pass"), parse_mode="HTML")
                    raise ApplicationHandlerStop
                data = wifi_payload(st["ssid"], pw)
                st.pop("ssid", None)
            elif kind == "link":
                if len(text) > QR_MAX:
                    await msg.reply_text(T(lang, "qr_long", max=QR_MAX), parse_mode="HTML")
                    raise ApplicationHandlerStop
                data = text
            elif kind == "phone":
                ph = parse_phone(text)
                if not ph:
                    await msg.reply_text(T(lang, "qr_bad_phone"), parse_mode="HTML")
                    raise ApplicationHandlerStop
                data = "tel:" + ph
            elif kind == "wa":
                wa = parse_wa(text)
                if not wa:
                    await msg.reply_text(T(lang, "qr_bad_phone"), parse_mode="HTML")
                    raise ApplicationHandlerStop
                data = "https://wa.me/" + wa
            elif kind == "tg":
                tg = parse_tg(text)
                if not tg:
                    await msg.reply_text(T(lang, "qr_bad_tg"), parse_mode="HTML")
                    raise ApplicationHandlerStop
                data = tg
            else:
                return
            st.update(data=data, step="color", ts=time.time())
            await attempt(lambda t, kb: context.bot.send_message(msg.chat_id, t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "qr_color"), kb_qr_color(lang))
        except ApplicationHandlerStop:
            raise
        except Exception as ex:
            print("QR text error:", ex)
        raise ApplicationHandlerStop

    async def on_qr_color(update, context):
        q = update.callback_query
        uid = q.from_user.id
        lang = await lang_of(uid)
        st = qr_get(context)
        if not st or st.get("step") != "color" or not st.get("data"):
            await q.answer(TX[lang]["expired"], show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        chat_id = q.message.chat_id
        color = QR_COLORS.get(q.data.split(":", 1)[1], QR_COLORS["k"])
        if not await asyncio.to_thread(take_qr_sync, uid):
            context.user_data.pop("qr", None)
            try:
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "qr_limit", limit=await asyncio.to_thread(pro.lim, uid, QR_DAILY, "qr")), with_pro(kb_back_services(lang)))
            except Exception:
                pass
            raise ApplicationHandlerStop
        st["step"] = "busy"
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "qr_making"), lambda ic: None)
        except Exception:
            pass
        ok = False
        try:
            png = await asyncio.to_thread(make_qr_png, st["data"], color)
            bot_name = context.bot.username or "mame_posts_bot"

            async def send(t, k):
                return await context.bot.send_photo(
                    chat_id, photo=io.BytesIO(png), caption=t, reply_markup=k, parse_mode="HTML")
            await attempt(send, T(lang, "qr_done", bot=bot_name), kb_qr_done(lang))
            st.update(png=png, step="done", ts=time.time(), data=None)      # data is not kept
            ok = True
        except Exception as ex:
            print("QR build error:", ex)
        if ok:
            try:
                await q.message.delete()
            except Exception:
                pass
            if uid != admin_id:
                await asyncio.to_thread(bump_stat, users_col, None, "qr")
        else:
            context.user_data.pop("qr", None)
            await asyncio.to_thread(refund_qr_sync, uid)
            try:
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "qr_fail"), kb_back_services(lang))
            except Exception:
                pass
        raise ApplicationHandlerStop

    async def on_qr_file(update, context):
        q = update.callback_query
        lang = await lang_of(q.from_user.id)
        st = qr_get(context)
        if not st or not st.get("png"):
            await q.answer(TX[lang]["expired"], show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        png = st["png"]
        try:
            await context.bot.send_document(q.message.chat_id, document=io.BytesIO(png), filename="QR.png")
            try:                                                  # the file button is used up
                await q.edit_message_reply_markup(reply_markup=kb_qr_done(lang, with_file=False)(True))
            except Exception:
                await q.edit_message_reply_markup(reply_markup=kb_qr_done(lang, with_file=False)(False))
        except Exception as ex:
            print("QR file error:", ex)
        raise ApplicationHandlerStop

    def kb_back_services(lang):
        def make(ic):
            return InlineKeyboardMarkup([[Bt(TX[lang]["f_back"], "cmd_services", style="primary",
                                             icon=ICON["back"], ic=ic)]])
        return make

    # ---------------- Photo -> Sticker ----------------
    def kb_stk_intro(lang):
        def make(ic):
            return InlineKeyboardMarkup([[Bt(TX[lang]["f_back"], "cmd_services", style="primary",
                                             icon=ICON["back"], ic=ic)]])
        return make

    def kb_stk_style(lang):
        def make(ic):
            L = TX[lang]
            return InlineKeyboardMarkup([
                [Bt(L["stk_s_full"], "stk_s:full", style="success")],
                [Bt(L["stk_s_square"], "stk_s:square", style="success"),
                 Bt(L["stk_s_round"], "stk_s:round", style="success")],
                [Bt(L["b_cancel"], "stk_start", style="danger", icon=ICON["trash"], ic=ic)],
            ])
        return make

    def kb_stk_done(lang, with_file=True):
        def make(ic):
            L = TX[lang]
            rows = []
            if with_file:
                rows.append([Bt(L["stk_b_file"], "stk_file", style="primary")])
            rows.append([Bt(L["stk_b_again"], "stk_again", style="success", icon=ICON["again"], ic=ic)])
            rows.append([Bt(L["f_back"], "cmd_services", style="primary", icon=ICON["back"], ic=ic)])
            return InlineKeyboardMarkup(rows)
        return make

    def stk_get(context):
        st = context.user_data.get("stk")
        if st and time.time() - st["ts"] > STK_TTL:
            context.user_data.pop("stk", None)
            return None
        return st

    async def on_stk_start(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data.pop("fancy", None)
        context.user_data["stk"] = {"ts": time.time(), "step": "photo"}
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "stk_intro"), kb_stk_intro(lang))
        except Exception as ex:
            print("Sticker start error:", ex)
        raise ApplicationHandlerStop

    async def on_stk_again(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data["stk"] = {"ts": time.time(), "step": "photo"}
        try:
            await attempt(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), T(lang, "stk_intro"), kb_stk_intro(lang))
        except Exception as ex:
            print("Sticker again error:", ex)
        raise ApplicationHandlerStop

    async def stk_media(update, context):
        st = stk_get(context)
        msg = update.message
        if not st or not msg or st.get("step") not in ("photo", "style"):
            return                                        # not in this tool -> the normal bot handles it
        if msg.photo:
            obj = msg.photo[-1]
        elif msg.document and (msg.document.mime_type or "").lower() in (
                "image/jpeg", "image/png", "image/webp", "image/bmp", "image/gif"):
            obj = msg.document
        else:
            return
        uid = update.effective_user.id
        lang = await lang_of(uid)
        if obj.file_size and obj.file_size > MAX_FILE:
            await msg.reply_text(T(lang, "stk_big"), parse_mode="HTML")
            raise ApplicationHandlerStop
        st.update(fid=obj.file_id, step="style", ts=time.time(), webp=None)
        try:
            await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "stk_style"), kb_stk_style(lang))
        except Exception as ex:
            print("Sticker ask error:", ex)
        raise ApplicationHandlerStop

    async def on_stk_style(update, context):
        q = update.callback_query
        uid = q.from_user.id
        lang = await lang_of(uid)
        st = stk_get(context)
        if not st or st.get("step") != "style" or not st.get("fid"):
            await q.answer(TX[lang]["expired"], show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        chat_id = q.message.chat_id
        style = q.data.split(":", 1)[1]
        if not await asyncio.to_thread(take_stk_sync, uid):
            context.user_data.pop("stk", None)
            try:
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "stk_limit", limit=await asyncio.to_thread(pro.lim, uid, STK_DAILY, "stk")), with_pro(kb_stk_intro(lang)))
            except Exception:
                pass
            raise ApplicationHandlerStop
        st["step"] = "busy"
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "stk_making"), lambda ic: None)
        except Exception:
            pass
        ok = False
        try:
            f = await context.bot.get_file(st["fid"])
            blob = bytes(await f.download_as_bytearray())
            webp = await asyncio.to_thread(make_sticker, blob, style)
            del blob
            bot_name = context.bot.username or "mame_posts_bot"

            async def send(t, k):
                return await context.bot.send_sticker(chat_id, sticker=webp, reply_markup=k)
            await attempt(send, ".", kb_stk_done(lang))             # stickers cannot carry a caption
            st.update(webp=webp, step="done", ts=time.time(), fid=None)
            ok = True
        except Exception as ex:
            print("Sticker build error:", ex)
        if ok:
            try:                                                    # the status message becomes the hint
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "stk_done", bot=bot_name), lambda ic: None)
            except Exception:
                pass
            if uid != admin_id:
                await asyncio.to_thread(bump_stat, users_col, None, "sticker")
        else:
            context.user_data.pop("stk", None)
            await asyncio.to_thread(refund_stk_sync, uid)
            try:
                await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "stk_fail"), kb_stk_intro(lang))
            except Exception:
                pass
        raise ApplicationHandlerStop

    async def on_stk_file(update, context):
        q = update.callback_query
        lang = await lang_of(q.from_user.id)
        st = stk_get(context)
        if not st or not st.get("webp"):
            await q.answer(TX[lang]["expired"], show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        try:
            await context.bot.send_document(q.message.chat_id, document=io.BytesIO(st["webp"]),
                                            filename="sticker.webp")
            mk = kb_stk_done(lang, with_file=False)
            try:                                                    # the file button is used up
                await q.edit_message_reply_markup(reply_markup=mk(True))
            except Exception:
                await q.edit_message_reply_markup(reply_markup=mk(False))
        except Exception as ex:
            print("Sticker file error:", ex)
        raise ApplicationHandlerStop

    # ---------------- Audio cutter / ringtone ----------------
    def kb_cut_intro(lang):
        def make(ic):
            return InlineKeyboardMarkup([[Bt(TX[lang]["f_back"], "cmd_services", style="primary",
                                             icon=ICON["back"], ic=ic)]])
        return make

    def kb_cut_ask(lang):
        return lambda ic: InlineKeyboardMarkup(
            [[Bt(TX[lang]["b_cancel"], "cut_start", style="danger", icon=ICON["trash"], ic=ic)]])

    def kb_cut_done(lang, ios=False, ios_used=False):
        def make(ic):
            L = TX[lang]
            rows = [[Bt(L["cut_b_more"], "cut_more", style="success")]]
            if ios and not ios_used:
                rows.append([Bt(L["cut_b_ios"], "cut_ios", style="primary")])
            rows.append([Bt(L["cut_b_again"], "cut_again", style="success", icon=ICON["again"], ic=ic)])
            rows.append([Bt(L["f_back"], "cmd_services", style="primary", icon=ICON["back"], ic=ic)])
            return InlineKeyboardMarkup(rows)
        return make

    def cut_get(context):
        st = context.user_data.get("cut")
        if st and time.time() - st["ts"] > CUT_TTL:
            context.user_data.pop("cut", None)
            return None
        return st

    def cut_intro_text(lang):
        return T(lang, "cut_intro", mb=MAX_FILE // (1024 * 1024), mins=VM_MAX_MIN)

    def cut_ask_text(lang, st):
        ln = TX[lang]["cut_len"].format(t=fmt_t(st["dur"])) if st.get("dur") else ""
        return T(lang, "cut_ask", len=ln)

    async def on_cut_start(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data.pop("fancy", None)
        context.user_data["cut"] = {"ts": time.time(), "step": "file"}
        try:
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"),
                          cut_intro_text(lang), kb_cut_intro(lang))
        except Exception as ex:
            print("Cut start error:", ex)
        raise ApplicationHandlerStop

    async def on_cut_again(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)
        context.user_data["cut"] = {"ts": time.time(), "step": "file"}
        try:
            await attempt(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), cut_intro_text(lang), kb_cut_intro(lang))
        except Exception as ex:
            print("Cut again error:", ex)
        raise ApplicationHandlerStop

    async def on_cut_more(update, context):
        """Same file, another part."""
        q = update.callback_query
        lang = await lang_of(q.from_user.id)
        st = cut_get(context)
        if not st or not st.get("fid"):
            await q.answer(TX[lang]["expired"], show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        st.update(step="range", ts=time.time())
        try:
            await attempt(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), cut_ask_text(lang, st), kb_cut_ask(lang))
        except Exception as ex:
            print("Cut more error:", ex)
        raise ApplicationHandlerStop

    def is_audio_doc(doc):
        mime = (doc.mime_type or "").lower()
        return mime.startswith("audio/") or (doc.file_name or "").lower().endswith(CUT_AUDIO_EXT)

    async def cut_media(update, context):
        st = cut_get(context)
        msg = update.message
        if not st or not msg or st.get("step") not in ("file", "range"):
            return                                        # not in this tool -> the normal bot handles it
        if msg.voice:
            obj = msg.voice
        elif msg.audio:
            obj = msg.audio
        elif msg.document and is_audio_doc(msg.document):
            obj = msg.document
        else:
            return
        uid = update.effective_user.id
        lang = await lang_of(uid)
        ain = await asyncio.to_thread(pro.audio_in_limit, uid)
        if obj.file_size and obj.file_size > ain:
            await msg.reply_text(T(lang, "cut_big", mb=ain // (1024 * 1024)), parse_mode="HTML")
            raise ApplicationHandlerStop
        dur = getattr(obj, "duration", None)
        if hasattr(dur, "total_seconds"):
            dur = dur.total_seconds()
        vmm = await asyncio.to_thread(pro.vm_max_min, uid, VM_MAX_MIN)
        if dur and dur > vmm * 60 + 2:
            await msg.reply_text(T(lang, "cut_long", mins=vmm), parse_mode="HTML")
            raise ApplicationHandlerStop
        st.update(fid=obj.file_id, dur=float(dur) if dur else None, step="range", ts=time.time(), mp3=None)
        try:
            await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                          cut_ask_text(lang, st), kb_cut_ask(lang))
        except Exception as ex:
            print("Cut ask error:", ex)
        raise ApplicationHandlerStop

    async def cut_text(update, context):
        st = cut_get(context)
        msg = update.message
        if not st or not msg or not msg.text or st.get("step") != "range":
            return
        text = msg.text.strip()
        if text == "🏠 Menu":                                # the bottom menu button leaves the tool
            context.user_data.pop("cut", None)
            return
        uid = update.effective_user.id
        lang = await lang_of(uid)
        rng = parse_range(text)
        if not rng:
            await msg.reply_text(T(lang, "cut_bad"), parse_mode="HTML")
            raise ApplicationHandlerStop
        a, b = rng
        if b - a < 1:
            await msg.reply_text(T(lang, "cut_order"), parse_mode="HTML")
            raise ApplicationHandlerStop
        vmm = await asyncio.to_thread(pro.vm_max_min, uid, VM_MAX_MIN)
        if b - a > vmm * 60:
            await msg.reply_text(T(lang, "cut_maxlen", mins=vmm), parse_mode="HTML")
            raise ApplicationHandlerStop
        if st.get("dur") and b > st["dur"] + 1:
            await msg.reply_text(T(lang, "cut_out", t=fmt_t(st["dur"])), parse_mode="HTML")
            raise ApplicationHandlerStop
        if st.get("dur"):
            b = min(b, st["dur"])
        await run_cut(context, msg.chat_id, uid, lang, st, a, b)
        raise ApplicationHandlerStop

    async def run_cut(context, chat_id, uid, lang, st, a, b):
        bot = context.bot
        if not await asyncio.to_thread(take_cut_sync, uid):
            context.user_data.pop("cut", None)
            await attempt(lambda t, kb: bot.send_message(chat_id, t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "cut_limit", limit=await asyncio.to_thread(pro.lim, uid, CUT_DAILY, "cut")), with_pro(kb_cut_intro(lang)))
            return
        st["step"] = "busy"
        status = None
        try:
            status = await attempt(lambda t, kb: bot.send_message(chat_id, t, reply_markup=kb, parse_mode="HTML"),
                                   T(lang, "cut_making"), lambda ic: None)
        except Exception:
            pass

        async def say(key, **kw):                               # replaces the status message with a notice
            text = T(lang, key, **kw)
            try:
                if status:
                    await attempt(lambda t, k: bot.edit_message_text(
                        t, chat_id=chat_id, message_id=status.message_id, reply_markup=k, parse_mode="HTML"),
                        text, kb_cut_ask(lang))
                else:
                    raise RuntimeError("no status message")
            except Exception:
                await bot.send_message(chat_id, text, parse_mode="HTML")

        ok = False
        try:
            async with vm_semaphore():
                f = await bot.get_file(st["fid"])
                data = bytes(await f.download_as_bytearray())
                out = await asyncio.to_thread(cut_audio, data, a, b)
            del data
            ios = (b - a) <= CUT_IOS_MAX
            st.update(mp3=out if ios else None, step="done", ts=time.time())
            bot_name = bot.username or "mame_posts_bot"
            fname = f"Cut_{fmt_t(a).replace(':', '.')}-{fmt_t(b).replace(':', '.')}"
            await attempt(lambda t, kb: bot.send_audio(
                chat_id, audio=io.BytesIO(out), filename=f"{fname}.mp3", title=fname, performer="✂️ Mame Posts Bot",
                caption=t, parse_mode="HTML", reply_markup=kb),
                T(lang, "cut_done", a=fmt_t(a), b=fmt_t(b), bot=bot_name), kb_cut_done(lang, ios=ios))
            ok = True
        except CutOutOfRange as ex:
            await asyncio.to_thread(refund_cut_sync, uid)
            st.update(step="range", ts=time.time())             # the user can type another range
            st["dur"] = ex.total
            await say("cut_out", t=fmt_t(ex.total))
        except Exception as ex:
            print("Cut error:", ex)
            await asyncio.to_thread(refund_cut_sync, uid)
            context.user_data.pop("cut", None)
            await say("cut_fail")
        if ok:
            if status:
                try:
                    await bot.delete_message(chat_id, status.message_id)
                except Exception:
                    pass
            if uid != admin_id:
                await asyncio.to_thread(bump_stat, users_col, None, "cut")

    async def on_cut_ios(update, context):
        q = update.callback_query
        lang = await lang_of(q.from_user.id)
        st = cut_get(context)
        if not st or not st.get("mp3"):
            await q.answer(TX[lang]["expired"], show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()
        try:
            m4r = await asyncio.to_thread(cut_audio, st["mp3"], 0, 0, True)
            await context.bot.send_document(q.message.chat_id, document=io.BytesIO(m4r), filename="Ringtone.m4r")
            mk = kb_cut_done(lang, ios=True, ios_used=True)
            try:                                                  # the iPhone button is used up
                await q.edit_message_reply_markup(reply_markup=mk(True))
            except Exception:
                await q.edit_message_reply_markup(reply_markup=mk(False))
        except Exception as ex:
            print("Cut m4r error:", ex)
        raise ApplicationHandlerStop

    # ---------------- Help center (FAQ) ----------------
    def faq_kw():
        """Numbers come from the real limits, so the answers stay correct when an env variable changes."""
        return dict(dl=DAILY_LIMIT, gift_n=GIFT_BONUS, streak=STREAK_BONUS, days=STREAK_DAYS,
                    pdf_photos=MAX_PHOTOS, pdf_daily=PDF_DAILY, mb=MAX_FILE // (1024 * 1024),
                    vm_daily=VM_DAILY, mins=VM_MAX_MIN, qr_daily=QR_DAILY, qr_max=QR_MAX,
                    stk_daily=STK_DAILY, cut_daily=CUT_DAILY, fancy_max=FANCY_MAX)

    def kb_faq_list(lang):
        def topic_btn(L, fid, style, ic):
            label = L["faq_l_" + fid]
            icon = ICON.get(FAQ_ICON.get(fid, ""), "")
            if ic and icon and " " in label:
                label = label.split(" ", 1)[1]                   # the premium icon replaces the plain emoji
            return Bt(label, "faq:" + fid, style=style, icon=icon, ic=ic)

        def make(ic):
            L = TX[lang]
            rows, pair = [], []
            for fid in FAQ_IDS[:-1]:                             # the last topic ("help") gets its own row
                pair.append(topic_btn(L, fid, "primary", ic))
                if len(pair) == 2:
                    rows.append(pair)
                    pair = []
            if pair:
                rows.append(pair)
            rows.append([topic_btn(L, FAQ_IDS[-1], "danger", ic)])
            rows.append([Bt(translations[lang]["btn_support"], "cmd_support", style="success")])
            rows.append([Bt(translations[lang]["btn_back"], "pdf_menu", style="primary", icon=ICON["back"], ic=ic)])
            return InlineKeyboardMarkup(rows)
        return make

    def kb_faq_topic(lang, fid):
        def make(ic):
            L = TX[lang]
            rows = []
            go = FAQ_TRY.get(fid)
            if go and not (go == "qr_start" and not HAVE_QR) and not (go == "stk_start" and not HAVE_PIL):
                rows.append([Bt(L["faq_try"], go, style="success")])
            rows.append([Bt(L["faq_list"], "faq_start", style="primary"),
                         Bt(translations[lang]["btn_support"], "cmd_support", style="danger")])
            return InlineKeyboardMarkup(rows)
        return make

    async def faq_show(q, context, text, make):
        """Edit the message the button sits under; media messages have no text to edit, so send a new one."""
        if getattr(q.message, "text", None):
            await attempt(lambda t, kb: q.edit_message_text(t, reply_markup=kb, parse_mode="HTML"), text, make)
        else:
            await attempt(lambda t, kb: context.bot.send_message(
                q.message.chat_id, t, reply_markup=kb, parse_mode="HTML"), text, make)
            try:
                await q.edit_message_reply_markup(reply_markup=None)
            except Exception:
                pass

    async def on_faq_start(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        drop_st(context)                                         # leaving a tool: forget its unfinished state
        context.user_data.pop("fancy", None)
        try:
            await faq_show(q, context, T(lang, "faq_title"), kb_faq_list(lang))
        except Exception as ex:
            print("FAQ list error:", ex)
        raise ApplicationHandlerStop

    async def on_faq_topic(update, context):
        q = update.callback_query
        await q.answer()
        lang = await lang_of(q.from_user.id)
        fid = q.data.split(":", 1)[1]
        if fid not in FAQ_IDS:
            raise ApplicationHandlerStop
        try:
            await faq_show(q, context, T(lang, "faq_a_" + fid, **faq_kw()), kb_faq_topic(lang, fid))
        except Exception as ex:
            print("FAQ topic error:", ex)
        raise ApplicationHandlerStop

    async def faq_command(update, context):
        msg = update.message
        if not msg:
            return
        lang = await lang_of(update.effective_user.id)
        drop_st(context)
        context.user_data.pop("fancy", None)
        try:
            await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                          T(lang, "faq_title"), kb_faq_list(lang))
        except Exception as ex:
            print("FAQ command error:", ex)
        raise ApplicationHandlerStop

    async def faq_open(update, context, topic=None):
        """Deep link (t.me/<bot>?start=faq or ?start=faq_pdf): open the help center, or one topic, in the user's chat."""
        msg = update.message
        if not msg:
            return
        lang = await lang_of(update.effective_user.id)
        drop_st(context)
        context.user_data.pop("fancy", None)
        try:
            if topic in FAQ_IDS:
                await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "faq_a_" + topic, **faq_kw()), kb_faq_topic(lang, topic))
            else:
                await attempt(lambda t, kb: msg.reply_text(t, reply_markup=kb, parse_mode="HTML"),
                              T(lang, "faq_title"), kb_faq_list(lang))
        except Exception as ex:
            print("FAQ deep link error:", ex)

    application.bot_data["faq_open"] = faq_open

    async def on_pdf_menu(update, context):
        q = update.callback_query
        await q.answer()
        try:
            await q.edit_message_reply_markup(reply_markup=None)
        except Exception:
            pass
        await send_menu(q.message.chat_id, context, q.from_user.id)
        raise ApplicationHandlerStop

    async def tools_messages(update, context):
        """ONE message handler for every tool that waits for text or files (Voice <-> MP3, QR, Sticker, Cutter).
        Only the first matching handler of a group runs, and the other free groups are blocked for the
        owner by catch-alls (admin_panel: gate at -5 for everybody, admin_input at -3 for the admin).
        Each tool only acts while the user is inside it, otherwise it returns and the bot goes on."""
        msg = update.message
        if not msg:
            return
        if msg.photo:
            await stk_media(update, context)
            return
        if msg.text:
            await qr_text(update, context)
            await cut_text(update, context)
        else:
            await stk_media(update, context)              # an image sent as a file
            await cut_media(update, context)
        await vm_message(update, context)

    # ---------------- register ----------------
    application.add_handler(MessageHandler(filters.COMMAND, clear_pdf), group=-3)
    application.add_handler(CallbackQueryHandler(clear_pdf, pattern=r"^(cmd_|lang_)"), group=-3)
    application.add_handler(CallbackQueryHandler(on_services, pattern=r"^cmd_services$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_gift, pattern=r"^cmd_gift$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_pdf_start, pattern=r"^pdf_start$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_pdf_new, pattern=r"^pdf_new$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_pdf_menu, pattern=r"^pdf_menu$"), group=-2)
    application.add_handler(
        CallbackQueryHandler(on_pdf_cb, pattern=r"^pdf_(cancel|done|undo|clear|t:[os])$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_fancy_start, pattern=r"^fancy_start$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_fancy_again, pattern=r"^fancy_again$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_vm_start, pattern=r"^vm_start$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_vm_again, pattern=r"^vm_again$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_vm_cb, pattern=r"^vm_(rnd|cancel)$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_qr_start, pattern=r"^qr_start$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_qr_again, pattern=r"^qr_again$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_qr_type, pattern=r"^qr_t:(link|wifi|phone|wa|tg)$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_qr_color, pattern=r"^qr_c:[kbgr]$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_qr_file, pattern=r"^qr_file$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_stk_start, pattern=r"^stk_start$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_stk_again, pattern=r"^stk_again$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_stk_style, pattern=r"^stk_s:(full|square|round)$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_stk_file, pattern=r"^stk_file$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_cut_start, pattern=r"^cut_start$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_cut_again, pattern=r"^cut_again$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_cut_more, pattern=r"^cut_more$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_cut_ios, pattern=r"^cut_ios$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_faq_start, pattern=r"^faq_start$"), group=-2)
    application.add_handler(CallbackQueryHandler(on_faq_topic, pattern=r"^faq:[a-z0-9]+$"), group=-2)
    application.add_handler(CommandHandler("faq", faq_command), group=-2)
    # group -4: runs before the other message handlers, but only acts while the user is inside this tool
    application.add_handler(
        MessageHandler((filters.VOICE | filters.AUDIO | filters.Document.ALL | filters.TEXT | filters.PHOTO)
                       & ~filters.COMMAND, tools_messages), group=-4)
    application.add_handler(MessageHandler(filters.PHOTO | filters.Document.ALL, collect), group=-1)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fancy_text), group=-1)
    print("✅ tools: Voice/QR/Sticker/Cutter message handler ready (group -4)")
