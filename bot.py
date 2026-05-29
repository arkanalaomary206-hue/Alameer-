from flask import Flask, request
from telegram import Update, Bot
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import asyncio
import os
import threading

# ===== الإعدادات =====
BOT_TOKEN = "7668202547:AAH982bBwBBDE2Wg40cbizGgYPRQ8RPNDbc"

# ===== Flask (عشان Railway ما يوقف البوت) =====
app = Flask(__name__)

@app.route('/')
def home():
    return "✅ بوت الأمير نت يعمل!"

# ===== تيليجرام =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 *مرحباً بك في بوت الأمير نت*\n\n"
        "✅ البوت يعمل 24 ساعة\n"
        "📱 استخدم الموقع لإرسال الأوامر\n"
        "⚡ الأوامر تنفذ مباشرة",
        parse_mode='Markdown'
    )

async def handle_add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text.startswith('/add_'):
        parts = text.split()
        amount = parts[0].replace('/add_', '')
        prefix = parts[1] if len(parts) > 1 else 'لا يوجد'
        phone = parts[2] if len(parts) > 2 else 'بدون رقم'
        
        await update.message.reply_text(
            f"✅ *تم استلام الأمر*\n\n"
            f"💰 المبلغ: *{amount}* ريال\n"
            f"🔢 البادئة: *{prefix}*\n"
            f"📞 الرقم: *{phone}*",
            parse_mode='Markdown'
        )

async def handle_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text.startswith('/add_'):
        await handle_add(update, context)
    elif text == '/start':
        await start(update, context)
    else:
        await update.message.reply_text("❓ أرسل /start للمساعدة")

def run_bot():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_all))
    application.run_polling()

def run_flask():
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

if __name__ == '__main__':
    t1 = threading.Thread(target=run_bot)
    t2 = threading.Thread(target=run_flask)
    t1.start()
    t2.start()
