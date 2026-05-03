from flask import Flask, request
import requests
import os

app = Flask(__name__)

# මෙතනට උඹේ විස්තර 2 දාපන්
WHATSAPP_TOKEN = "EAASO6ObfhqcBRXZALgV9MfT0ZBJwnBvnppbvNe503xdLlcqmZBJygur5eSlDgO5faxY1xT24Pga04Czx9LejGFTrg1h801hrCoRlOv8huolSykSEAila8rMn5OAL2rk8zJd9ihPd0raS0ncDZCOmrKmmQKZCwnNOOcllpMHdshLAnMvGHZCHLijbeVw8EQ3FAtD2i8lrcbLZAYT2puD5xZAzKDJNZAb1jAyYueFI1Sv3ooqgcA1qg1Tc8CCXJyYJsJ9bBCEGHvf9AFjAwmOFBMTPMvIa6" # උඹේ Token එක මෙතන Paste කරපන්
PHONE_NUMBER_ID = "1162821273570251" # මේක හරි
VERIFY_TOKEN = "mylocalbot123" # මේක Webhook වලට. වෙනස් කරන්න එපා

def send_whatsapp_message(to, text):
    url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
    headers = {"Authorization": f"Bearer {WHATSAPP_TOKEN}"}
    data = {
        "messaging_product": "whatsapp", 
        "to": to, 
        "text": {"body": text}
    }
    requests.post(url, headers=headers, json=data)

@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    if request.method == 'GET':
        # Meta එක Verify කරන්න
        if request.args.get('hub.verify_token') == VERIFY_TOKEN:
            return request.args.get('hub.challenge')
        return 'Error', 403
    
    data = request.json
    try:
        msg = data['entry'][0]['changes'][0]['value']['messages'][0]
        sender = msg['from']
        text = msg['text']['body'].lower()
        
        # මෙතන Bot Reply Rules - ඕන විදිහට වෙනස් කරපන්
        if 'hi' in text or 'hello' in text or 'හෙලෝ' in text:
            reply = "ආයුබෝවන් මචං 🙏 MyAssistance Bot එකට Welcome!\n\nPrice බලන්න: 'price' කියලා Type කරන්න"
        elif 'price' in text or 'ගණන්' in text:
            reply = "අපේ ගණන් 👇\n1kg = Rs.1500\n2kg = Rs.2800\n5kg = Rs.6500\n\nOrder කරන්න: 'order' කියන්න"
        elif 'order' in text or 'ඕඩර්' in text:
            reply = "සුපිරි! Order එකට මේ ටික එවන්න:\n1. නම\n2. Address\n3. Phone Number\n\nඅපි Call කරන්නම් ✅"
        else:
            reply = "සමාවෙන්න, තේරුනේ නෑ 😅\n'hi', 'price', 'order' කියලා Try කරන්න"
            
        send_whatsapp_message(sender, reply)
    except: pass
    return 'OK', 200

if __name__ == '__main__':
    app.run()
