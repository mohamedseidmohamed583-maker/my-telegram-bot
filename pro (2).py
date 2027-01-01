"""
Pro (premium) tier for the bot.

* Pro status is stored in MongoDB: users.pro_until (UTC datetime).
* Pro users get: bigger daily limits, HD video, longer audio, more photos per PDF.
* Payments: Telegram Stars (automatic) and manual (Telebirr / CBE receipt screenshot
  that the admin approves with one tap).
* Admin commands: /addpro <user_id> <days>, /removepro <user_id>, /pros

Everything is configurable with environment variables (all optional):
  PRO_DL_DAILY / PRO_PDF_DAILY / PRO_VM_DAILY / PRO_QR_DAILY / PRO_STK_DAILY / PRO_CUT_DAILY
                       Pro daily limits per tool (100 / 50 / 100 / 50 / 50 / unlimited)
  PRO_PDF_MAX_PHOTOS   photos per PDF for Pro                          (default 50)
  PRO_VOICE_MAX_MINUTES  longest audio for Pro, minutes                (default 60)
  LOCAL_BOT_API_URL    address of your own Telegram Bot API server (e.g. http://127.0.0.1:8081).
                       Needed for big files. Empty = normal Telegram servers (20MB in / 50MB out).
  PRO_MAX_UPLOAD_MB (1900), PRO_VIDEO_IN_MB (100), PRO_AUDIO_IN_MB (50), PRO_DL_MAX_MINUTES (60)
                       only used when LOCAL_BOT_API_URL is set
  FREE_DL_MAX_MINUTES  longest video a free user may download, 0 = no cap (default 0)
  YOUTUBE_PRO_ONLY     1 = YouTube downloads only for Pro                (default 0)
  PRO_PARALLEL         extra download slots reserved for Pro users       (default 2, 0 = off)
  FREE_MAX_HEIGHT      free users' max video height, 0 = no cap        (default 720)
  PRO_MAX_HEIGHT       Pro users' max video height                     (default 1080)
  PRO_STARS_30 / PRO_STARS_90   price in Telegram Stars                (default 100 / 270)
  PRO_ETB_30 / PRO_ETB_90       manual price in ETB                    (default 300 / 500)
  PAY_CBE, PAY_TELEBIRR, PAY_NAME   manual payment details
"""
import os
import time
import asyncio
from datetime import datetime, timedelta

PRO_MULT = max(1, int(os.environ.get("PRO_DAILY_MULT", "5")))      # fallback multiplier for tools without a fixed Pro limit
PRO_MAX_PHOTOS = int(os.environ.get("PRO_PDF_MAX_PHOTOS", "50"))
PRO_VM_MAX_MIN = int(os.environ.get("PRO_VOICE_MAX_MINUTES", "60"))
PRO_DAILY = {                      # Pro daily limit per tool
    "dl": int(os.environ.get("PRO_DL_DAILY", "100")),
    "pdf": int(os.environ.get("PRO_PDF_DAILY", "50")),
    "vm": int(os.environ.get("PRO_VM_DAILY", "100")),
    "qr": int(os.environ.get("PRO_QR_DAILY", "50")),
    "stk": int(os.environ.get("PRO_STK_DAILY", "50")),
    "cut": int(os.environ.get("PRO_CUT_DAILY", "1000000")),        # effectively unlimited
}
LOCAL_API = os.environ.get("LOCAL_BOT_API_URL", "").strip().rstrip("/")
PRO_MAX_UPLOAD_MB = int(os.environ.get("PRO_MAX_UPLOAD_MB", "1900"))
PRO_VIDEO_IN_MB = int(os.environ.get("PRO_VIDEO_IN_MB", "100"))
PRO_AUDIO_IN_MB = int(os.environ.get("PRO_AUDIO_IN_MB", "50"))
PRO_DL_MAX_MIN = int(os.environ.get("PRO_DL_MAX_MINUTES", "60"))
FREE_DL_MAX_MIN = int(os.environ.get("FREE_DL_MAX_MINUTES", "0"))
YOUTUBE_PRO_ONLY = os.environ.get("YOUTUBE_PRO_ONLY", "1") == "1"      # YouTube is for Pro only (enforced in dlx.py)
PRO_PARALLEL = int(os.environ.get("PRO_PARALLEL", "2"))
MB = 1024 * 1024

# Premium (custom) emoji used on the Pro screen: key -> (custom_emoji_id, normal emoji shown if Premium emoji is unavailable).
# To change an emoji, just replace its ID here.
CE = {
    "gem":    ("5267419403019886452", "💎"),    # title
    "dl":     ("5443127283898405358", "📥"),    # daily downloads
    "hd":     ("5301138207713282113", "🎬"),    # HD video
    "audio":  ("5305534793935527938", "🎵"),    # audio lines
    "pdf":    ("5931629923478278721", "🖼"),    # photo -> PDF
    "tools":  ("5265120027853481187", "🧩"),    # other tools (QR, sticker, cutting)
    "ok":     ("5249182207376892118", "✅"),    # "you are Pro"
    "bolt":   ("5199785165735367039", "⚡"),    # priority downloads
    "star":   ("5954317306535351574", "⭐"),    # Telegram Stars buttons
    "bank30": ("5961054379350955385", "🏦"),    # manual payment button, 30 days
    "bank90": ("5960632377339285724", "🏦"),    # manual payment button, 90 days
}


def ce(key):
    cid, ch = CE[key]
    return f'<tg-emoji emoji-id="{cid}">{ch}</tg-emoji>'
FREE_MAX_HEIGHT = int(os.environ.get("FREE_MAX_HEIGHT", "720"))
PRO_MAX_HEIGHT = int(os.environ.get("PRO_MAX_HEIGHT", "1080"))
BASE_DL = int(os.environ.get("DAILY_LIMIT", "10"))

PLAN_DAYS = (30, 90)
STARS = {30: int(os.environ.get("PRO_STARS_30", "100")), 90: int(os.environ.get("PRO_STARS_90", "270"))}
ETB = {30: int(os.environ.get("PRO_ETB_30", "300")), 90: int(os.environ.get("PRO_ETB_90", "500"))}
PAY_CBE = os.environ.get("PAY_CBE", "1000528274394")
PAY_TELEBIRR = os.environ.get("PAY_TELEBIRR", "+251963266849")
PAY_NAME = os.environ.get("PAY_NAME", "Mohammed Seid")

# ------------------------------------------------------------------
# core logic (no Telegram imports - easy to test)
# ------------------------------------------------------------------
_col = None
_admin = None
_cache = {}          # uid -> (checked_at, pro_until or None)
_TTL = 30            # seconds; avoids a database read on every single message


def init(users_col, admin_id):
    global _col, _admin
    _col = users_col
    _admin = admin_id


def _now():
    return datetime.utcnow()


def pro_until_sync(uid):
    """Returns the datetime Pro ends, or None when the user is not Pro (or Pro expired)."""
    if _col is None:
        return None
    hit = _cache.get(uid)
    if hit and time.time() - hit[0] < _TTL:
        return hit[1]
    until = None
    try:
        doc = _col.find_one({"_id": uid}, {"pro_until": 1}) or {}
        value = doc.get("pro_until")
        if value and value > _now():
            until = value
    except Exception as e:
        print("Pro read error:", e)
        return None            # database trouble -> behave like a free user, never crash
    _cache[uid] = (time.time(), until)
    return until


def is_pro_sync(uid):
    if _admin is not None and uid == _admin:
        return True
    return pro_until_sync(uid) is not None


def grant_pro_sync(uid, days):
    """Adds `days` of Pro. If the user is already Pro the days are added to the end date."""
    now = _now()
    cur = None
    try:
        doc = _col.find_one({"_id": uid}, {"pro_until": 1}) or {}
        cur = doc.get("pro_until")
    except Exception as e:
        print("Pro grant read error:", e)
    base = cur if (cur and cur > now) else now
    until = base + timedelta(days=int(days))
    _col.update_one({"_id": uid}, {"$set": {"pro_until": until}, "$setOnInsert": {"msg_count": 0}}, upsert=True)
    _cache.pop(uid, None)
    return until


def revoke_pro_sync(uid):
    _col.update_one({"_id": uid}, {"$unset": {"pro_until": ""}})
    _cache.pop(uid, None)


def mult(uid):
    return PRO_MULT if is_pro_sync(uid) else 1


def lim(uid, base, kind=None):
    """Daily limit for this user. Free: `base`. Pro: the fixed Pro limit of that tool (PRO_DAILY[kind])."""
    if not is_pro_sync(uid):
        return int(base)
    if kind in PRO_DAILY:
        return max(int(base), PRO_DAILY[kind])
    return int(base) * PRO_MULT


def max_photos(uid, base):
    return max(int(base), PRO_MAX_PHOTOS) if is_pro_sync(uid) else int(base)


def vm_max_min(uid, base):
    return max(int(base), PRO_VM_MAX_MIN) if is_pro_sync(uid) else int(base)


def height_cap(uid):
    """Max video height in pixels (0 = no cap)."""
    return PRO_MAX_HEIGHT if is_pro_sync(uid) else FREE_MAX_HEIGHT


def big_files(uid):
    """True when this user may use big files: Pro AND the bot runs on a local Bot API server."""
    return bool(LOCAL_API) and is_pro_sync(uid)


def max_upload(uid):
    """Biggest file (bytes) the bot may send to this user."""
    return PRO_MAX_UPLOAD_MB * MB if big_files(uid) else 50 * MB


def send_cap(uid):
    """Output size cap for audio conversion; None = use the normal (small) cap."""
    return PRO_MAX_UPLOAD_MB * MB if big_files(uid) else None


def video_in_limit(uid):
    """Biggest video (bytes) the user may send for Video -> Audio."""
    return PRO_VIDEO_IN_MB * MB if big_files(uid) else 20 * MB


def audio_in_limit(uid):
    """Biggest audio file (bytes) the user may send for Voice <-> MP3 and audio cutting."""
    return PRO_AUDIO_IN_MB * MB if big_files(uid) else 20 * MB


def dl_max_seconds(uid):
    """Longest video (seconds) the user may download; 0 = no cap."""
    if big_files(uid):
        return PRO_DL_MAX_MIN * 60
    return FREE_DL_MAX_MIN * 60


def _fmt_date(dt):
    return (dt + timedelta(hours=3)).strftime("%Y-%m-%d")      # Ethiopia time


# ------------------------------------------------------------------
# texts (Amharic / English / Arabic)
# ------------------------------------------------------------------
PAYSUPPORT = {
    "am": ("🆘 <b>የክፍያ ድጋፍ</b>\n\n"
           "ክፍያ ችግር ካለ ወይም ያልደረሰዎት ነገር ካለ ይህን መልእክት ለአድሚኑ ይላኩ፦\n"
           "• የከፈሉበት የ Stars መጠን እና ቀን\n"
           "• የ Telegram ID: <code>{uid}</code>\n\n"
           "ገንዘቡ ይመለሳል ወይም ችግሩ ይፈታል።"),
    "en": ("🆘 <b>Payment support</b>\n\n"
           "If something went wrong or you did not receive what you paid for, send this to the admin:\n"
           "• The amount of Stars and the date\n"
           "• Your Telegram ID: <code>{uid}</code>\n\n"
           "We will fix it or refund you."),
    "ar": ("🆘 <b>الدعم الفني للدفع</b>\n\n"
           "إذا حدثت مشكلة أو لم تستلم ما دفعت له، أرسل للمشرف:\n"
           "• مقدار النجوم والتاريخ\n"
           "• معرّف تيليجرام الخاص بك: <code>{uid}</code>\n\n"
           "سنحل المشكلة أو نعيد المبلغ."),
}
REFUND_TEXT = {
    "am": "↩️ <b>ክፍያዎ ተመልሷል።</b> Pro ተሰርዟል።",
    "en": "↩️ <b>Your payment has been refunded.</b> Pro was removed.",
    "ar": "↩️ <b>تم استرداد مبلغ الدفع.</b> تم إلغاء Pro.",
}

TEXT = {
    "am": {
        "info": "{e_gem} <b>Pro አባል ይሁኑ</b>\n\n<b>የ Pro ጥቅሞች፦</b>\n{lines}\n\n{status}\n\nእቅድ ይምረጡ 👇",
        "l_dl": "{e_dl} በቀን {n} ውርድ",
        "l_yt": "▶️ YouTube ማውረድ",
        "l_hd": "{e_hd} ከፍተኛ ጥራት (HD) እስከ {hd}p",
        "l_long": "⏱ ቪድዮ እስከ {mins} ደቂቃ (እስከ {gb} GB) ማውረድ",
        "l_v2a": "🎞➝{e_audio} ቪድዮ ወደ ኦዲዮ እስከ {mb}MB",
        "l_vm": "{e_audio} ድምጽ ⇄ MP3 እስከ {mins} ደቂቃ",
        "l_vm_big": "{e_audio} ድምጽ ⇄ MP3 እስከ {mins} ደቂቃ እና {mb}MB",
        "l_pdf": "{e_pdf} ፎቶ ➝ PDF እስከ {photos} ፎቶ",
        "l_qr": "{e_tools} በቀን {n} QR ኮድ",
        "l_stk": "{e_tools} በቀን {n} ፎቶ ➝ ስቲከር",
        "l_cut": "{e_tools} ኦዲዮ መቁረጥ ያለ ገደብ",
        "l_prio": "{e_bolt} ቅድሚያ የሚሰጥ ፈጣን ውርድ",
        "active": "{e_ok} <b>Pro አባል ነዎት</b> — እስከ <b>{date}</b>",
        "free": "🆓 አሁን ነፃ አባል ነዎት።",
        "btn_star": "{days} ቀን · {n} Stars",
        "btn_man": "{days} ቀን · {n} ብር",
        "btn_back": "⬅️ ተመለስ",
        "btn_cancel": "❌ ሰርዝ",
        "inv_title": "Pro — {days} ቀን",
        "inv_desc": "ከፍ ያለ ዕለታዊ ገደብ፣ HD ቪድዮ እና ረዥም ኦዲዮ ለ {days} ቀን።",
        "man": ("🏦 <b>በእጅ ክፍያ — {days} ቀን ({n} ብር)</b>\n\n"
                "🏦 <b>ንግድ ባንክ (CBE)</b>\n<code>{cbe}</code>\n{name}\n\n"
                "📱 <b>ቴሌ ብር</b>\n<code>{tele}</code>\n\n"
                "✅ ክፍያውን ከፈጸሙ በኋላ <b>የደረሰኙን ስክሪንሹት እዚህ ይላኩ።</b>\n"
                "ካረጋገጥን በኋላ Pro ወዲያው ይነቃል።"),
        "man_wait": "✅ ደረሰኝዎ ደርሶናል። በቅርቡ አረጋግጠን Pro እናነቃለን፤ መልእክት ይደርስዎታል።",
        "granted": "🎉 <b>Pro ነቅቷል!</b> እስከ <b>{date}</b> ድረስ ይጠቀሙ። /status ይመልከቱ።",
        "rejected": "❌ ክፍያዎን ማረጋገጥ አልተቻለም። ችግር ካለ /help ን ይጠቀሙ።",
        "cancelled": "ተሰርዟል።",
    },
    "en": {
        "info": "{e_gem} <b>Go Pro</b>\n\n<b>Pro benefits:</b>\n{lines}\n\n{status}\n\nChoose a plan 👇",
        "l_dl": "{e_dl} {n} downloads per day",
        "l_yt": "▶️ YouTube downloads",
        "l_hd": "{e_hd} HD video up to {hd}p",
        "l_long": "⏱ Download videos up to {mins} min (up to {gb} GB)",
        "l_v2a": "🎞➝{e_audio} Video to audio up to {mb}MB",
        "l_vm": "{e_audio} Voice ⇄ MP3 up to {mins} min",
        "l_vm_big": "{e_audio} Voice ⇄ MP3 up to {mins} min and {mb}MB",
        "l_pdf": "{e_pdf} Photo ➝ PDF up to {photos} photos",
        "l_qr": "{e_tools} {n} QR codes per day",
        "l_stk": "{e_tools} {n} photo ➝ sticker per day",
        "l_cut": "{e_tools} Unlimited audio cutting",
        "l_prio": "{e_bolt} Priority fast downloads",
        "active": "{e_ok} <b>You are Pro</b> — until <b>{date}</b>",
        "free": "🆓 You are on the free plan.",
        "btn_star": "{days} days · {n} Stars",
        "btn_man": "{days} days · {n} ETB",
        "btn_back": "⬅️ Back",
        "btn_cancel": "❌ Cancel",
        "inv_title": "Pro — {days} days",
        "inv_desc": "Higher daily limits, HD video and longer audio for {days} days.",
        "man": ("🏦 <b>Manual payment — {days} days ({n} ETB)</b>\n\n"
                "🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n<code>{cbe}</code>\n{name}\n\n"
                "📱 <b>Telebirr</b>\n<code>{tele}</code>\n\n"
                "✅ After paying, <b>send the receipt screenshot here.</b>\n"
                "Pro is activated as soon as we confirm it."),
        "man_wait": "✅ Receipt received. We will confirm shortly and activate Pro - you will get a message.",
        "granted": "🎉 <b>Pro activated!</b> Enjoy it until <b>{date}</b>. See /status.",
        "rejected": "❌ We could not verify your payment. If this is a mistake, use /help.",
        "cancelled": "Cancelled.",
    },
    "ar": {
        "info": "{e_gem} <b>اشترك في Pro</b>\n\n<b>مزايا Pro:</b>\n{lines}\n\n{status}\n\nاختر الخطة 👇",
        "l_dl": "{e_dl} {n} تحميل يومياً",
        "l_yt": "▶️ تحميل YouTube",
        "l_hd": "{e_hd} فيديو بجودة عالية حتى {hd}p",
        "l_long": "⏱ تحميل فيديو حتى {mins} دقيقة (حتى {gb} GB)",
        "l_v2a": "🎞➝{e_audio} تحويل الفيديو إلى صوت حتى {mb}MB",
        "l_vm": "{e_audio} صوت ⇄ MP3 حتى {mins} دقيقة",
        "l_vm_big": "{e_audio} صوت ⇄ MP3 حتى {mins} دقيقة و {mb}MB",
        "l_pdf": "{e_pdf} صورة ➝ PDF حتى {photos} صورة",
        "l_qr": "{e_tools} {n} رمز QR يومياً",
        "l_stk": "{e_tools} {n} صورة ➝ ملصق يومياً",
        "l_cut": "{e_tools} قص الصوت بلا حدود",
        "l_prio": "{e_bolt} تحميل سريع بأولوية",
        "active": "{e_ok} <b>أنت مشترك في Pro</b> — حتى <b>{date}</b>",
        "free": "🆓 أنت على الخطة المجانية.",
        "btn_star": "{days} يوم · {n} Stars",
        "btn_man": "{days} يوم · {n} ETB",
        "btn_back": "⬅️ رجوع",
        "btn_cancel": "❌ إلغاء",
        "inv_title": "Pro — {days} يوم",
        "inv_desc": "حدود يومية أعلى وفيديو HD وصوت أطول لمدة {days} يوم.",
        "man": ("🏦 <b>دفع يدوي — {days} يوم ({n} ETB)</b>\n\n"
                "🏦 <b>البنك التجاري الإثيوبي (CBE)</b>\n<code>{cbe}</code>\n{name}\n\n"
                "📱 <b>تيليبير</b>\n<code>{tele}</code>\n\n"
                "✅ بعد الدفع <b>أرسل لقطة شاشة الإيصال هنا.</b>\n"
                "سيتم تفعيل Pro فور التأكد."),
        "man_wait": "✅ تم استلام الإيصال. سنؤكد قريباً ونفعّل Pro وستصلك رسالة.",
        "granted": "🎉 <b>تم تفعيل Pro!</b> استمتع حتى <b>{date}</b>. راجع /status.",
        "rejected": "❌ لم نتمكن من التحقق من الدفع. إذا كان هذا خطأ استخدم /help.",
        "cancelled": "تم الإلغاء.",
    },
}


def _t(lang):
    return TEXT.get(lang) or TEXT["am"]


def info_text(lang, until):
    """The Pro screen. Only features that really work in the current setup are listed."""
    t = _t(lang)
    E = {f"e_{k}": ce(k) for k in CE}
    big = bool(LOCAL_API)

    def F(key, **kw):
        return t[key].format(**E, **kw)
    lines = [F("l_dl", n=PRO_DAILY["dl"])]
    if YOUTUBE_PRO_ONLY:
        lines.append(F("l_yt"))
    lines.append(F("l_hd", hd=PRO_MAX_HEIGHT))
    if big:
        lines.append(F("l_long", mins=PRO_DL_MAX_MIN, gb=round(PRO_MAX_UPLOAD_MB / 1024, 1)))
        lines.append(F("l_v2a", mb=PRO_VIDEO_IN_MB))
        lines.append(F("l_vm_big", mins=PRO_VM_MAX_MIN, mb=PRO_AUDIO_IN_MB))
    else:
        lines.append(F("l_vm", mins=PRO_VM_MAX_MIN))
    lines.append(F("l_pdf", photos=PRO_MAX_PHOTOS))
    lines.append(F("l_qr", n=PRO_DAILY["qr"]))
    lines.append(F("l_stk", n=PRO_DAILY["stk"]))
    lines.append(F("l_cut"))
    if PRO_PARALLEL > 0:
        lines.append(F("l_prio"))
    status = F("active", date=_fmt_date(until)) if until else t["free"]
    return F("info", lines="\n".join(lines), status=status)


# ------------------------------------------------------------------
# Telegram handlers
# ------------------------------------------------------------------
def setup_pro(application, users_col, admin_id, get_lang):
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup, LabeledPrice, Update
    from telegram.ext import (CommandHandler, CallbackQueryHandler, MessageHandler,
                              PreCheckoutQueryHandler, ApplicationHandlerStop, TypeHandler, filters)
    from pymongo.errors import DuplicateKeyError

    from growth import Bt, attempt          # same helpers the rest of the bot uses (Premium emoji first, plain fallback)
    init(users_col, admin_id)
    payments = users_col.database["pro_payments"]
    G = -9          # own handler group: -5 belongs to the ban gate (admin_panel) and only ONE handler per group runs

    async def lang_of(uid):
        try:
            lg = await asyncio.to_thread(get_lang, uid)
        except Exception:
            lg = None
        return lg if lg in TEXT else "am"

    def ibtn(ic, key, label, data, style):
        cid, ch = CE[key]
        if ic:
            return Bt(label, data, style=style, icon=cid, ic=True)
        return Bt(f"{ch} {label}", data, style=style)

    def plans_kb(lang, ic=True):
        t = _t(lang)
        rows = [[ibtn(ic, "star", t["btn_star"].format(days=d, n=STARS[d]), f"pro_star:{d}", "success")
                 for d in PLAN_DAYS],
                [ibtn(ic, f"bank{d}", t["btn_man"].format(days=d, n=ETB[d]), f"pro_man:{d}", "primary")
                 for d in PLAN_DAYS],
                [Bt(t["btn_back"], "cmd_back", style="danger")]]
        return InlineKeyboardMarkup(rows)

    async def show_pro(update, context):
        q = update.callback_query
        if q:
            try:
                await q.answer()
            except Exception:
                pass
        uid = update.effective_user.id
        lang = await lang_of(uid)
        until = await asyncio.to_thread(pro_until_sync, uid)
        chat = update.effective_chat.id

        async def op(text, kb):
            return await context.bot.send_message(chat, text, parse_mode="HTML", reply_markup=kb)
        await attempt(op, info_text(lang, until), lambda ic: plans_kb(lang, ic))

    # ---------------- Telegram Stars ----------------
    async def on_star(update, context):
        q = update.callback_query
        await q.answer()
        days = int(q.data.split(":")[1])
        if days not in PLAN_DAYS:
            return
        lang = await lang_of(q.from_user.id)
        t = _t(lang)
        await context.bot.send_invoice(
            chat_id=q.message.chat_id,
            title=t["inv_title"].format(days=days),
            description=t["inv_desc"].format(days=days),
            payload=f"pro:{days}",
            currency="XTR",
            prices=[LabeledPrice(t["inv_title"].format(days=days), STARS[days])],
        )

    async def precheckout(update, context):
        q = update.pre_checkout_query
        ok = q.currency == "XTR" and q.invoice_payload.startswith("pro:")
        await q.answer(ok=ok, error_message=None if ok else "Invalid payment")

    async def on_paid(update, context):
        msg = update.message
        sp = msg.successful_payment
        if not sp or not sp.invoice_payload.startswith("pro:"):
            return
        uid = update.effective_user.id
        days = int(sp.invoice_payload.split(":")[1])
        if days not in PLAN_DAYS:
            days = 30
        try:
            await asyncio.to_thread(payments.insert_one, {
                "_id": sp.telegram_payment_charge_id, "uid": uid, "days": days,
                "stars": sp.total_amount, "ts": _now()})
        except DuplicateKeyError:
            raise ApplicationHandlerStop          # already processed
        except Exception as e:
            print("Pro payment log error:", e)
        until = await asyncio.to_thread(grant_pro_sync, uid, days)
        lang = await lang_of(uid)
        await msg.reply_text(_t(lang)["granted"].format(date=_fmt_date(until)), parse_mode="HTML")
        try:
            await context.bot.send_message(
                admin_id, f"⭐ Stars payment: user <code>{uid}</code> paid {sp.total_amount} Stars "
                          f"→ Pro {days} days (until {_fmt_date(until)})\n"
                          f"charge id: <code>{sp.telegram_payment_charge_id}</code>", parse_mode="HTML")
        except Exception:
            pass
        raise ApplicationHandlerStop

    # ---------------- manual payment ----------------
    async def on_manual(update, context):
        q = update.callback_query
        await q.answer()
        days = int(q.data.split(":")[1])
        if days not in PLAN_DAYS:
            return
        context.user_data["pro_rx"] = {"days": days, "ts": time.time()}
        lang = await lang_of(q.from_user.id)
        t = _t(lang)
        kb = InlineKeyboardMarkup([[InlineKeyboardButton(t["btn_cancel"], callback_data="pro_cancel")]])
        await context.bot.send_message(
            q.message.chat_id,
            t["man"].format(days=days, n=ETB[days], cbe=PAY_CBE, name=PAY_NAME, tele=PAY_TELEBIRR),
            parse_mode="HTML", reply_markup=kb)

    async def on_cancel(update, context):
        q = update.callback_query
        await q.answer()
        context.user_data.pop("pro_rx", None)
        try:
            await q.message.delete()                      # remove the payment message completely
        except Exception:
            try:
                await q.edit_message_reply_markup(reply_markup=None)   # if it cannot be deleted, at least drop the button
            except Exception:
                pass

    async def on_receipt(update, context):
        msg = update.message
        st = context.user_data.get("pro_rx")
        if not msg or not st:
            return                                   # not waiting for a receipt -> normal handlers
        if time.time() - st["ts"] > 3600:
            context.user_data.pop("pro_rx", None)
            return
        user = update.effective_user
        days = st["days"]
        context.user_data.pop("pro_rx", None)
        try:
            await msg.forward(admin_id)
        except Exception:
            try:
                await context.bot.copy_message(admin_id, msg.chat_id, msg.message_id)
            except Exception as e:
                print("Pro receipt forward error:", e)
        name = (user.full_name or "").replace("<", "").replace(">", "")
        uname = f"@{user.username}" if user.username else "-"
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ 30 days", callback_data=f"pro_ok:{user.id}:30"),
             InlineKeyboardButton("✅ 90 days", callback_data=f"pro_ok:{user.id}:90")],
            [InlineKeyboardButton("❌ Reject", callback_data=f"pro_no:{user.id}")]])
        try:
            await context.bot.send_message(
                admin_id, f"💎 <b>Pro payment request</b>\nUser: {name} {uname}\nID: <code>{user.id}</code>\n"
                          f"Chose: {days} days ({ETB.get(days, '?')} ETB)", parse_mode="HTML", reply_markup=kb)
        except Exception as e:
            print("Pro admin notify error:", e)
        lang = await lang_of(user.id)
        await msg.reply_text(_t(lang)["man_wait"], parse_mode="HTML")
        raise ApplicationHandlerStop

    async def on_admin_ok(update, context):
        q = update.callback_query
        if q.from_user.id != admin_id:
            await q.answer("Admin only", show_alert=True)
            return
        _, uid, days = q.data.split(":")
        uid, days = int(uid), int(days)
        until = await asyncio.to_thread(grant_pro_sync, uid, days)
        try:
            await asyncio.to_thread(payments.insert_one, {
                "_id": f"man-{uid}-{int(time.time())}", "uid": uid, "days": days, "stars": 0,
                "etb": ETB.get(days, 0), "kind": "manual", "ts": _now()})
        except Exception as e:
            print("Pro manual log error:", e)
        await q.answer("Done")
        try:
            await q.edit_message_text(f"✅ Pro {days} days given to <code>{uid}</code> (until {_fmt_date(until)})",
                                      parse_mode="HTML")
        except Exception:
            pass
        lang = await lang_of(uid)
        try:
            await context.bot.send_message(uid, _t(lang)["granted"].format(date=_fmt_date(until)), parse_mode="HTML")
        except Exception as e:
            print("Pro notify user error:", e)

    async def on_admin_no(update, context):
        q = update.callback_query
        if q.from_user.id != admin_id:
            await q.answer("Admin only", show_alert=True)
            return
        uid = int(q.data.split(":")[1])
        await q.answer("Rejected")
        try:
            await q.edit_message_text(f"❌ Rejected: <code>{uid}</code>", parse_mode="HTML")
        except Exception:
            pass
        lang = await lang_of(uid)
        try:
            await context.bot.send_message(uid, _t(lang)["rejected"])
        except Exception as e:
            print("Pro notify user error:", e)

    # ---------------- admin commands ----------------
    async def cmd_addpro(update, context):
        try:
            uid, days = int(context.args[0]), int(context.args[1])
            if not 1 <= days <= 3650:
                raise ValueError
        except Exception:
            await update.message.reply_text("Usage: /addpro <user_id> <days>")
            return
        until = await asyncio.to_thread(grant_pro_sync, uid, days)
        await update.message.reply_text(f"✅ Pro until {_fmt_date(until)} for {uid}")
        lang = await lang_of(uid)
        try:
            await context.bot.send_message(uid, _t(lang)["granted"].format(date=_fmt_date(until)), parse_mode="HTML")
        except Exception:
            await update.message.reply_text("(could not message the user)")

    async def cmd_removepro(update, context):
        try:
            uid = int(context.args[0])
        except Exception:
            await update.message.reply_text("Usage: /removepro <user_id>")
            return
        await asyncio.to_thread(revoke_pro_sync, uid)
        await update.message.reply_text(f"✅ Pro removed from {uid}")

    async def cmd_pros(update, context):
        def work():
            rows = list(users_col.find({"pro_until": {"$gt": _now()}}, {"pro_until": 1}).sort("pro_until", 1).limit(30))
            total = users_col.count_documents({"pro_until": {"$gt": _now()}})
            return total, rows
        total, rows = await asyncio.to_thread(work)
        lines = [f"💎 Active Pro users: {total}"] + [f"{r['_id']} — until {_fmt_date(r['pro_until'])}" for r in rows]
        await update.message.reply_text("\n".join(lines))

    async def adm_pro(update, context):
        q = update.callback_query
        if q.from_user.id != admin_id:
            await q.answer("Not allowed", show_alert=True)
            raise ApplicationHandlerStop
        await q.answer()

        def work():
            rows = list(users_col.find({"pro_until": {"$gt": _now()}}, {"pro_until": 1}).sort("pro_until", 1).limit(30))
            return users_col.count_documents({"pro_until": {"$gt": _now()}}), rows
        total, rows = await asyncio.to_thread(work)
        lines = [f"💎 Active Pro users: {total}"] + [f"{r['_id']} — until {_fmt_date(r['pro_until'])}" for r in rows]
        lines.append("\n/addpro <id> <days>   /removepro <id>")
        await q.edit_message_text("\n".join(lines), reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("⬅️ Back", callback_data="adm_back")]]))
        raise ApplicationHandlerStop

    # ---------------- reminders: 3 days before the end, and when Pro ended ----------------
    REMIND = {
        "am": ("⏳ <b>Pro አባልነትዎ በ {n} ቀን ያበቃል ({date})።</b>\n\nአሁን ካደሱ ቀኖቹ ከአሁኑ ቀን ላይ ይጨመራሉ።",
               "⌛ <b>Pro አባልነትዎ አብቅቷል።</b>\n\nHD ጥራትን እና ከፍ ያለ ገደብን ለማግኘት ከታች ያድሱ።"),
        "en": ("⏳ <b>Your Pro ends in {n} days ({date}).</b>\n\nRenew now and the days are added to your current end date.",
               "⌛ <b>Your Pro has ended.</b>\n\nRenew below to get HD quality and higher limits again."),
        "ar": ("⏳ <b>ينتهي اشتراك Pro خلال {n} أيام ({date}).</b>\n\nجدّد الآن وتُضاف الأيام إلى تاريخ الانتهاء الحالي.",
               "⌛ <b>انتهى اشتراك Pro.</b>\n\nجدّد من الأسفل لاستعادة جودة HD والحدود الأعلى."),
    }
    import i18n_extra
    i18n_extra.extend(REMIND, "pro_exp")

    def reminders_sync():
        now = _now()
        soon, ended = [], []
        q1 = {"pro_until": {"$gt": now, "$lte": now + timedelta(days=3)},
              "$expr": {"$ne": [{"$ifNull": ["$pro_soon_for", None]}, "$pro_until"]}}
        for d in users_col.find(q1, {"pro_until": 1}).limit(300):
            users_col.update_one({"_id": d["_id"]}, {"$set": {"pro_soon_for": d["pro_until"]}})
            soon.append((d["_id"], d["pro_until"]))
        q2 = {"pro_until": {"$gt": now - timedelta(days=2), "$lte": now},
              "$expr": {"$ne": [{"$ifNull": ["$pro_end_for", None]}, "$pro_until"]}}
        for d in users_col.find(q2, {"pro_until": 1}).limit(300):
            users_col.update_one({"_id": d["_id"]}, {"$set": {"pro_end_for": d["pro_until"]}})
            ended.append(d["_id"])
        return soon, ended

    async def remind_loop(app):
        await asyncio.sleep(45)
        while True:
            try:
                soon, ended = await asyncio.to_thread(reminders_sync)
                kb = InlineKeyboardMarkup([[InlineKeyboardButton("💎 Pro", callback_data="pro_menu")]])
                for uid, until in soon:
                    lg = await lang_of(uid)
                    days = max(1, -(-int((until - _now()).total_seconds()) // 86400))
                    try:
                        await app.bot.send_message(uid, REMIND[lg][0].format(n=days, date=_fmt_date(until)),
                                                   parse_mode="HTML", reply_markup=kb)
                    except Exception:
                        pass
                    await asyncio.sleep(0.05)
                for uid in ended:
                    lg = await lang_of(uid)
                    try:
                        await app.bot.send_message(uid, REMIND[lg][1], parse_mode="HTML", reply_markup=kb)
                    except Exception:
                        pass
                    await asyncio.sleep(0.05)
            except Exception as ex:
                print("Pro reminder loop error:", ex)
            await asyncio.sleep(3600)

    def ensure_loop(app):
        if "_pro_loop" not in app.bot_data:
            app.bot_data["_pro_loop"] = asyncio.create_task(remind_loop(app))

    async def _tick(update, context):
        ensure_loop(context.application)

    prev_post_init = getattr(application, "post_init", None)

    async def _post_init(app):
        if prev_post_init:
            await prev_post_init(app)
        ensure_loop(app)
    try:
        application.post_init = _post_init
    except AttributeError:
        print("Pro: could not wrap post_init; the reminder loop starts on the first update instead.")
    application.add_handler(TypeHandler(Update, _tick), group=-10)

    async def cmd_paysupport(update, context):
        uid = update.effective_user.id
        lang = await lang_of(uid)
        await update.message.reply_text((PAYSUPPORT.get(lang) or PAYSUPPORT["am"]).format(uid=uid), parse_mode="HTML")

    async def cmd_refundpro(update, context):
        try:
            uid, charge = int(context.args[0]), context.args[1]
        except Exception:
            await update.message.reply_text("Usage: /refundpro <user_id> <charge_id>")
            return
        rec = await asyncio.to_thread(payments.find_one, {"_id": charge})
        if not rec or rec.get("uid") != uid:
            await update.message.reply_text("❌ No matching Stars payment for that user and charge id.")
            return
        if rec.get("refunded"):
            await update.message.reply_text("Already refunded.")
            return
        try:
            await context.bot.refund_star_payment(user_id=uid, telegram_payment_charge_id=charge)
        except Exception as e:
            await update.message.reply_text(f"❌ Refund failed: {e}")
            return
        await asyncio.to_thread(payments.update_one, {"_id": charge}, {"$set": {"refunded": True, "refunded_at": _now()}})
        await asyncio.to_thread(revoke_pro_sync, uid)
        await update.message.reply_text(f"✅ Refunded {rec.get('stars')} Stars to {uid}; Pro removed.")
        lang = await lang_of(uid)
        try:
            await context.bot.send_message(uid, REFUND_TEXT.get(lang) or REFUND_TEXT["am"], parse_mode="HTML")
        except Exception as e:
            print("Refund notify error:", e)

    adm = filters.User(user_id=admin_id)
    private = filters.ChatType.PRIVATE
    application.add_handler(CommandHandler("pro", show_pro, filters=private), group=G)
    application.add_handler(CallbackQueryHandler(show_pro, pattern=r"^(pro_menu|cmd_pro)$"), group=G)
    application.add_handler(CallbackQueryHandler(on_star, pattern=r"^pro_star:(30|90)$"), group=G)
    application.add_handler(CallbackQueryHandler(on_manual, pattern=r"^pro_man:(30|90)$"), group=G)
    application.add_handler(CallbackQueryHandler(on_cancel, pattern=r"^pro_cancel$"), group=G)
    application.add_handler(CallbackQueryHandler(on_admin_ok, pattern=r"^pro_ok:\d+:(30|90)$"), group=G)
    application.add_handler(CallbackQueryHandler(on_admin_no, pattern=r"^pro_no:\d+$"), group=G)
    application.add_handler(PreCheckoutQueryHandler(precheckout), group=G)
    application.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, on_paid), group=G)
    application.add_handler(MessageHandler(private & (filters.PHOTO | filters.Document.ALL), on_receipt), group=G)
    application.add_handler(CommandHandler("addpro", cmd_addpro, filters=adm), group=G)
    application.add_handler(CommandHandler("removepro", cmd_removepro, filters=adm), group=G)
    application.add_handler(CommandHandler("pros", cmd_pros, filters=adm), group=G)
    application.add_handler(CommandHandler("paysupport", cmd_paysupport, filters=private), group=G)
    application.add_handler(CommandHandler("refundpro", cmd_refundpro, filters=adm), group=G)
    application.add_handler(CallbackQueryHandler(adm_pro, pattern=r"^adm_pro$"), group=G)
