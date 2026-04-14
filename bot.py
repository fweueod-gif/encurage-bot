import os
import json
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
USERS_FILE = "users.json"

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return []

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    users = load_users()
    if user_id not in users:
        users.append(user_id)
        save_users(users)
    await update.message.reply_text(
        "👋 Привіт! Ласково просимо до ENCURAGE PORTAL!\n\n"
        "🔔 Ти підписаний на оновлення вакансій.\n"
        "Очікуй нових можливостей!"
    )

async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))
    if update.effective_chat.id != ADMIN_ID:
        await update.message.reply_text("❌ Немає доступу.")
        return
    text = " ".join(context.args)
    if not text:
        await update.message.reply_text("Напиши текст після /broadcast")
        return
    users = load_users()
    count = 0
    for uid in users:
        try:
            await context.bot.send_message(chat_id=uid, text=text)
            count += 1
        except Exception:
            pass
    await update.message.reply_text(f"✅ Надіслано {count} користувачам!")

if name == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("broadcast", broadcast))
    app.run_polling(drop_pending_updates=True)
