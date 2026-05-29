from flask import Flask, request
from telegram import Bot
import os
import json

BOT_TOKEN = "7668202547:AAH982bBwBBDE2Wg40cbizGgYPRQ8RPNDbc"
ADMIN_ID = "468833005"

app = Flask(__name__)
bot = Bot(token=BOT_TOKEN)

@app.route('/')
def home():
    return "✅ بوت الأمير نت يعمل!"

@app.route('/send', methods=['POST'])
def send_command():
    data = request.get_json()
    amount = data.get('amount')
    prefix = data.get('prefix')
    phone = data.get('phone')
    
    cmd = f"/add_{amount}"
    if prefix: cmd += f" {prefix}"
    if phone: cmd += f" {phone}"
    
    try:
        bot.send_message(chat_id=ADMIN_ID, text=cmd)
        return json.dumps({"success": True, "message": f"✅ تم: {cmd}"}), 200
    except Exception as e:
        return json.dumps({"success": False, "message": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
