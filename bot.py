from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")
ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")

# Initialize LINE bot API and handler
line_bot_api = LineBotApi(ACCESS_TOKEN)
handler = WebhookHandler(CHANNEL_SECRET)

# Initialize Flask app
app = Flask(__name__)

# Webhook endpoint
@app.route("/webhook", methods=['POST'])
def webhook():
    signature = request.headers.get('X-Line-Signature', '')
    body = request.get_data(as_text=True)

    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)

    return 'OK'

# Event handler for text messages
@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    text = event.message.text.lower()
    reply = "I can help you travel! 🌎✈️"

    if "hi" in text or "hello" in text:
        reply = "Hello traveler! Where do you want to go today? 🌍"
    elif "paris" in text:
        reply = "Ah Paris! Don't forget the Eiffel Tower 🗼 and croissants 🥐!"
    elif "tokyo" in text:
        reply = "Tokyo is amazing! Check out Shibuya Crossing and sushi 🍣!"
    elif "new york" in text:
        reply = "New York City! Don't miss Times Square 🏙️ and a hot dog 🌭!"
    elif "shanghai" in text:
        reply = "Shanghai! Explore the Bund 🌉 and try Xiaolongbao 🥟!"
    elif "chiang mai" in text:
        reply = "Chiang Mai! Visit the temples 🛕 and enjoy the night markets 🌙!"
    elif "sichuan" in text:
        reply = "Sichuan! Don't miss the spicy hotpot 🌶️ and giant pandas 🐼!"

    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=reply)
    )

# Run Flask app
if __name__ == "__main__":
    app.run(port=3000)
