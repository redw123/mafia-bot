from flask import Flask, request
import requests

app = Flask(__name__)

# 👇 ضع هنا التوكن والكلمة التي اخترتها للتحقق
VERIFY_TOKEN = "mafia123"  # اختر كلمة سر خاصة بك
PAGE_ACCESS_TOKEN = "EAAZA7ZAGrAHQgBPZAfrTJTGTdhO3vDc46wOtLexkUfRXYNUZCFPQPBEsBSCbiN25qZASY69NTYknipKM8McymSNAevn2bZB3ZCLQW6cDH3N0pkvtqEgK4hCYRDdihtZAmKQFZA80XcgfZAyDAK3Qe2BO0op9ZA3Vm1TI5JnUZBXcLsTlt5ZALDVCWFtwYSwuR6ZAZBXR55vIbE4MlyAUceIZAHJZCDY1czFHOq8DHZBGtnsJHvKfpCFcL1DwZDZD"  # ضع توكن الصفحة هنا

@app.route("/", methods=["GET"])
def verify():
    # للتحقق من Webhook عند إضافته للتطبيق
    token_sent = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if token_sent == VERIFY_TOKEN:
        return challenge
    return "Error: wrong token"

@app.route("/", methods=["POST"])
def webhook():
    # استقبال الرسائل من الصفحة
    data = request.get_json()
    if "entry" in data:
        for entry in data["entry"]:
            for msg_event in entry.get("messaging", []):
                sender_id = msg_event["sender"]["id"]
                if "message" in msg_event:
                    # مثال: الرد التلقائي على كل رسالة
                    send_message(sender_id, "مرحبا 👋 انا بوت تجريبي للمافيا")
    return "ok"

def send_message(recipient_id, text):
    # إرسال رسالة باسم الصفحة
    url = f"https://graph.facebook.com/v17.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text}
    }
    requests.post(url, json=payload)

if __name__ == "__main__":
    # تشغيل السيرفر على Render أو محليًا
    app.run(host="0.0.0.0", port=10000)
