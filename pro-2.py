"""
Pro (premium) tier for the bot.

* Pro status is stored in MongoDB: users.pro_until (UTC datetime).
* Pro users get: bigger daily limits, HD video, longer audio, more photos per PDF.
* Payments: Telegram Stars (automatic) and manual (Telebirr / CBE receipt screenshot
  that the admin approves with one tap).
* Admin commands: /addpro <user_id> <days>, /removepro <user_id>, /pros

Everything is configurable with environment variables (all optional):
  PRO_DAILY_MULT       daily limits x this number for Pro users        (default 5)
  PRO_PDF_MAX_PHOTOS   photos per PDF for Pro                          (default 30)
  PRO_VOICE_MAX_MINUTES  longest audio for Pro, minutes                (default 30)
  FREE_MAX_HEIGHT      free users' max video height, 0 = no cap        (default 720)
  PRO_MAX_HEIGHT       Pro users' max video height                     (default 1080)
  PRO_STARS_30 / PRO_STARS_90   price in Telegram Stars                (default 100 / 270)
  PRO_ETB_30 / PRO_ETB_90       manual price in ETB                    (default 150 / 400)
  PAY_CBE, PAY_TELEBIRR, PAY_NAME   manual payment details
"""
import os
import time
import asyncio
from datetime import datetime, timedelta

PRO_MULT = max(1, int(os.environ.get("PRO_DAILY_MULT", "5")))
PRO_MAX_PHOTOS = int(os.environ.get("PRO_PDF_MAX_PHOTOS", "30"))
PRO_VM_MAX_MIN = int(os.environ.get("PRO_VOICE_MAX_MINUTES", "30"))
FREE_MAX_HEIGHT = int(os.environ.get("FREE_MAX_HEIGHT", "720"))
PRO_MAX_HEIGHT = int(os.environ.get("PRO_MAX_HEIGHT", "1080"))
BASE_DL = int(os.environ.get("DAILY_LIMIT", "10"))

PLAN_DAYS = (30, 90)
STARS = {30: int(os.environ.get("PRO_STARS_30", "100")), 90: int(os.environ.get("PRO_STARS_90", "270"))}
ETB = {30: int(os.environ.get("PRO_ETB_30", "150")), 90: int(os.environ.get("PRO_ETB_90", "400"))}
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


def lim(uid, base):
    """Daily limit for this user: `base` for free users, `base * PRO_MULT` for Pro."""
    return int(base) * mult(uid)


def max_photos(uid, base):
    return max(int(base), PRO_MAX_PHOTOS) if is_pro_sync(uid) else int(base)


def vm_max_min(uid, base):
    return max(int(base), PRO_VM_MAX_MIN) if is_pro_sync(uid) else int(base)


def height_cap(uid):
    """Max video height in pixels (0 = no cap)."""
    return PRO_MAX_HEIGHT if is_pro_sync(uid) else FREE_MAX_HEIGHT


def _fmt_date(dt):
    return (dt + timedelta(hours=3)).strftime("%Y-%m-%d")      # Ethiopia time


# ------------------------------------------------------------------
# texts (Amharic / English / Arabic)
# ------------------------------------------------------------------
TEXT = {
    "am": {
        "info": ("💎 <b>Pro አባል ይሁኑ</b>\n\n"
                 "<b>የ Pro ጥቅሞች፦</b>\n"
                 "📥 ዕለታዊ ውርድ ×{mult} (በቀን {dl})\n"
                 "🎬 ከፍተኛ ጥራት (HD) እስከ {hd}p\n"
                 "🎵 ረዥም ኦዲዮ (እስከ {mins} ደቂቃ)\n"
                 "🖼 PDF እስከ {photos} ፎቶ\n"
                 "🧩 በሁሉም መሳሪያዎች ከፍ ያለ ዕለታዊ ገደብ\n\n"
                 "{status}\n\nእቅድ ይምረጡ 👇"),
        "active": "✅ <b>Pro አባል ነዎት</b> — እስከ <b>{date}</b>",
        "free": "🆓 አሁን ነፃ አባል ነዎት።",
        "btn_star": "⭐ {days} ቀን · {n} Stars",
        "btn_man": "🏦 {days} ቀን · {n} ብር",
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
        "info": ("💎 <b>Go Pro</b>\n\n"
                 "<b>Pro benefits:</b>\n"
                 "📥 Daily downloads ×{mult} ({dl} per day)\n"
                 "🎬 HD video up to {hd}p\n"
                 "🎵 Longer audio (up to {mins} min)\n"
                 "🖼 PDF with up to {photos} photos\n"
                 "🧩 Higher daily limits on every tool\n\n"
                 "{status}\n\nChoose a plan 👇"),
        "active": "✅ <b>You are Pro</b> — until <b>{date}</b>",
        "free": "🆓 You are on the free plan.",
        "btn_star": "⭐ {days} days · {n} Stars",
        "btn_man": "🏦 {days} days · {n} ETB",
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
        "info": ("💎 <b>اشترك في Pro</b>\n\n"
                 "<b>مزايا Pro:</b>\n"
                 "📥 التحميل اليومي ×{mult} ({dl} يومياً)\n"
                 "🎬 فيديو بجودة عالية حتى {hd}p\n"
                 "🎵 صوت أطول (حتى {mins} دقيقة)\n"
                 "🖼 ملف PDF حتى {photos} صورة\n"
                 "🧩 حدود يومية أعلى في كل الأدوات\n\n"
                 "{status}\n\nاختر الخطة 👇"),
        "active": "✅ <b>أنت مشترك في Pro</b> — حتى <b>{date}</b>",
        "free": "🆓 أنت على الخطة المجانية.",
        "btn_star": "⭐ {days} يوم · {n} Stars",
        "btn_man": "🏦 {days} يوم · {n} ETB",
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
    t = _t(lang)
    status = t["active"].format(date=_fmt_date(until)) if until else t["free"]
    return t["info"].format(mult=PRO_MULT, dl=BASE_DL * PRO_MULT, hd=PRO_MAX_HEIGHT,
                            mins=PRO_VM_MAX_MIN, photos=PRO_MAX_PHOTOS, status=status)


# ------------------------------------------------------------------
# Telegram handlers
# ------------------------------------------------------------------
def setup_pro(application, users_col, admin_id, get_lang):
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup, LabeledPrice
    from telegram.ext import (CommandHandler, CallbackQueryHandler, MessageHandler,
                              PreCheckoutQueryHandler, ApplicationHandlerStop, filters)
    from pymongo.errors import DuplicateKeyError

    init(users_col, admin_id)
    payments = users_col.database["pro_payments"]
    G = -8          # own handler group: -5 is used by the admin ban-check, which would swallow every update first

    async def lang_of(uid):
        try:
            lg = await asyncio.to_thread(get_lang, uid)
        except Exception:
            lg = None
        return lg if lg in TEXT else "am"

    def B(text, data, style):
        """Coloured button: style = success (green) / primary (blue) / danger (red), like the main menu."""
        return InlineKeyboardButton(text, callback_data=data, api_kwargs={"style": style})

    def plans_kb(lang):
        t = _t(lang)
        rows = [[B(t["btn_star"].format(days=d, n=STARS[d]), f"pro_star:{d}", "success") for d in PLAN_DAYS],
                [B(t["btn_man"].format(days=d, n=ETB[d]), f"pro_man:{d}", "primary") for d in PLAN_DAYS],
                [B(t["btn_back"], "cmd_back", "danger")]]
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
        await context.bot.send_message(update.effective_chat.id, info_text(lang, until),
                                       parse_mode="HTML", reply_markup=plans_kb(lang))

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
        kb = InlineKeyboardMarkup([[B(t["btn_cancel"], "pro_cancel", "danger")]])
        await context.bot.send_message(
            q.message.chat_id,
            t["man"].format(days=days, n=ETB[days], cbe=PAY_CBE, name=PAY_NAME, tele=PAY_TELEBIRR),
            parse_mode="HTML", reply_markup=kb)

    async def on_cancel(update, context):
        q = update.callback_query
        await q.answer()
        context.user_data.pop("pro_rx", None)
        lang = await lang_of(q.from_user.id)
        await context.bot.send_message(q.message.chat_id, _t(lang)["cancelled"])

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
            [B("✅ 30 days", f"pro_ok:{user.id}:30", "success"),
             B("✅ 90 days", f"pro_ok:{user.id}:90", "success")],
            [B("❌ Reject", f"pro_no:{user.id}", "danger")]])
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

    adm = filters.User(user_id=admin_id)
    private = filters.ChatType.PRIVATE
    application.add_handler(CommandHandler("pro", show_pro, filters=private), group=G)
    application.add_handler(CallbackQueryHandler(show_pro, pattern=r"^pro_menu$"), group=G)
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
