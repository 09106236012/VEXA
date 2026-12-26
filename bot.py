import os, sqlite3, time, logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN", "").strip()
OWNER_ID = 6272068022
DB = "vexa.db"
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip()

def connect():
    c = sqlite3.connect(DB)
    c.execute("""CREATE TABLE IF NOT EXISTS players(
        user_id INTEGER PRIMARY KEY, username TEXT DEFAULT '',
        points INTEGER DEFAULT 0, energy INTEGER DEFAULT 100,
        level INTEGER DEFAULT 1, total_taps INTEGER DEFAULT 0,
        last_daily INTEGER DEFAULT 0, last_energy INTEGER DEFAULT 0)""")
    return c

def ensure(uid, username=""):
    with connect() as c:
        c.execute("INSERT OR IGNORE INTO players(user_id,username,last_energy) VALUES(?,?,?)",
                  (uid, username or "", int(time.time())))
        c.execute("UPDATE players SET username=? WHERE user_id=?", (username or "", uid))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    ensure(u.id, u.username)
    kb = []
    if WEBAPP_URL.startswith("https://"):
        kb.append([InlineKeyboardButton("⛏️ ورود به معدن VEXA", web_app=WebAppInfo(url=WEBAPP_URL))])
    kb += [[InlineKeyboardButton("⭐ امتیاز من", callback_data="balance"),
            InlineKeyboardButton("🎁 پاداش روزانه", callback_data="daily")],
           [InlineKeyboardButton("🏆 رتبه‌بندی", callback_data="top")]]
    message = ("⛏️ به VEXA MINERS خوش آمدی!\n"
               "بازی ۲۵۰ مرحله‌ای در نسخه آزمایشی است؛ امتیازها ارزش پولی یا رمزارزی ندارند.\n")
    if not WEBAPP_URL.startswith("https://"):
        message += "\n⚠️ بازی هنوز میزبانی نشده است. پس از انتشار نسخه WebApp، آدرس HTTPS را تنظیم می‌کنیم."
    await update.message.reply_text(message, reply_markup=InlineKeyboardMarkup(kb))

async def balance(update, context):
    u = update.effective_user
    ensure(u.id, u.username)
    with connect() as c:
        row = c.execute("SELECT points,energy,level,total_taps FROM players WHERE user_id=?", (u.id,)).fetchone()
    await update.effective_message.reply_text(
        f"⭐ امتیاز: {row[0]}\n⚡ انرژی: {row[1]}\n🏅 مرحله: {row[2]}/250\n👆 ضربه‌ها: {row[3]}")

async def daily(update, context):
    u = update.effective_user
    ensure(u.id, u.username)
    now = int(time.time())
    with connect() as c:
        last = c.execute("SELECT last_daily FROM players WHERE user_id=?", (u.id,)).fetchone()[0]
        if now-last < 86400:
            left = 86400-(now-last)
            await update.effective_message.reply_text(f"⏳ پاداش روزانه قبلاً دریافت شده. {left//3600} ساعت دیگر برگرد.")
            return
        c.execute("UPDATE players SET points=points+50,last_daily=? WHERE user_id=?", (now,u.id))
    await update.effective_message.reply_text("🎁 ۵۰ امتیاز آزمایشی دریافت کردی!")

async def top(update, context):
    with connect() as c:
        rows = c.execute("SELECT username,points FROM players ORDER BY points DESC LIMIT 10").fetchall()
    if not rows:
        await update.effective_message.reply_text("هنوز بازیکنی ثبت نشده.")
        return
    lines = ["🏆 جدول برترین معدن‌کاران"]
    for i,(name,pts) in enumerate(rows,1):
        lines.append(f"{i}. @{name or 'player'} — {pts}")
    await update.effective_message.reply_text("\n".join(lines))

async def admin(update, context):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("⛔ دسترسی ندارید.")
        return
    if len(context.args) != 2:
        await update.message.reply_text("فرمت: /adjust شناسه_کاربر مقدار")
        return
    try:
        uid, amount = int(context.args[0]), int(context.args[1])
    except ValueError:
        await update.message.reply_text("شناسه و مقدار باید عدد باشند.")
        return
    ensure(uid)
    with connect() as c:
        c.execute("UPDATE players SET points=MAX(0,points+?) WHERE user_id=?", (amount,uid))
    await update.message.reply_text("✅ امتیاز آزمایشی به‌روزرسانی شد.")

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "balance":
        await balance(update, context)
    elif q.data == "daily":
        await daily(update, context)
    elif q.data == "top":
        await top(update, context)

def main():
    if not TOKEN:
        raise SystemExit("BOT_TOKEN تنظیم نشده است.")
    connect().close()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("daily", daily))
    app.add_handler(CommandHandler("top", top))
    app.add_handler(CommandHandler("adjust", admin))
    app.add_handler(CallbackQueryHandler(buttons))
    print("VEXA bot is running.")
    app.run_polling()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
