from flask import Flask, request
import os
import json
import requests

BOT_TOKEN = "7668202547:AAH982bBwBBDE2Wg40cbizGgYPRQ8RPNDbc"
ADMIN_ID = "468833005"

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ بوت الأمير نت يعمل!"

@app.route('/send', methods=['GET', 'POST'])
def send_command():
    if request.method == 'GET':
        return "✅ use POST", 200
    
    try:
        data = request.get_json()
        amount = data.get('amount')
        prefix = data.get('prefix')
        phone = data.get('phone')
        
        cmd = f"/add_{amount}"
        if prefix: cmd += f" {prefix}"
        if phone: cmd += f" {phone}"
        
        # إرسال عبر requests بدل python-telegram-bot
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        resp = requests.post(url, json={"chat_id": ADMIN_ID, "text": cmd})
        
        return json.dumps({"success": True, "message": f"✅ تم: {cmd}"}), 200
    except Exception as e:
        return json.dumps({"success": False, "message": str(e)}), 200

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
