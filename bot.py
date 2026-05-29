import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import requests

BOT_TOKEN = "7668202547:AAH982bBwBBDE2Wg40cbizGgYPRQ8RPNDbc"

async def handle_add_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    if text.startswith('/add_'):
        parts = text.split()
        amount = parts[0].replace('/add_', '')
        prefix = parts[1] if len(parts) > 1 else 'لا يوجد'
        phone = parts[2] if len(parts) > 2 else 'بدون رقم'
        
        print(f"✅ تم استلام أمر: /add_{amount} {prefix} {phone}")
        
        await update.message.reply_text(
            f"✅ *تم استلام الأمر بنجاح*\n\n"
            f"💰 المبلغ: *{amount}* ريال\n"
            f"🔢 البادئة: *{prefix}*\n"
            f"📞 الرقم: *{phone}*",
            parse_mode='Markdown'
        )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 *مرحباً بك في بوت الأمير نت*\n\n"
        "✅ البوت يعمل 24 ساعة\n"
        "📱 استخدم الموقع لإرسال الأوامر",
        parse_mode='Markdown'
    )

async def handle_all_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    if text.startswith('/add_'):
        await handle_add_command(update, context)
    elif text == '/start':
        await start(update, context)
    else:
        await update.message.reply_text("❓ أرسل /start للمساعدة")

def main():
    print("🤖 جاري تشغيل البوت...")
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_all_messages))
    print("✅ البوت يعمل!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
