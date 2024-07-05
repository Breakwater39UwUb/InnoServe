from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
import mypath
from my_packs.bot_commands import *

app = Flask(__name__)

line_bot_api = LineBotApi(mypath.CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(mypath.CHANNEL_SECRET)

# store user id to reply
waiting_for_rumor_check = set()
waiting_for_url_check = set()
waiting_for_id_check = set()

@app.route("/callback", methods=['POST'])
def callback():
    # get X-Line-Signature header value
    signature = request.headers['X-Line-Signature']

    # get request body as text
    body = request.get_data(as_text=True)
    app.logger.info("Request body: " + body)

    # handle webhook body
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        print("Invalid signature. Please check your channel access token/channel secret.")
        abort(400)

    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    message_text = event.message.text
    message_text = str.lower(message_text)
    user_id = event.source.user_id
    reply_text = 'You can type /help for more information.'

    if message_text == '/status':
        reply_text = 'This is reserved keyword for /status!'

    if message_text == '/help':
        reply_text = help()

    if message_text == '/check rumor':
        waiting_for_rumor_check.add(user_id)
        reply_text = commands_info[message_text]
    elif user_id in waiting_for_rumor_check:
        waiting_for_rumor_check.remove(user_id)
        reply_text = check_rumor(message_text)

    if message_text == '/check scam site':
        waiting_for_url_check.add(user_id)
        reply_text = commands_info[message_text]
    elif user_id in waiting_for_url_check:
        waiting_for_url_check.remove(user_id)
        reply_text = check_scam_site(message_text)

    if message_text == '/check line id':
        waiting_for_id_check.add(user_id)
        reply_text = commands_info[message_text]
    elif user_id in waiting_for_id_check:
        waiting_for_id_check.remove(user_id)
        reply_text = check_line_id(message_text)

    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=reply_text)
    )

if __name__ == "__main__":
    app.debug = True
    app.run()
