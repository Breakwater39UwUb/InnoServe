from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
import mypath

app = Flask(__name__)

line_bot_api = LineBotApi(mypath.CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(mypath.CHANNEL_SECRET)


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
    if message_text == '@status':
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text='This is keyword for @status!'))
        return
    if message_text == 'hi':
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text='nigga'))
    if message_text == 'get pi':
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text=mypath.math_pi))
        return
    if message_text == 'get euler constant':
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text=mypath.math_euler_constant))
        return
    
    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text='こんばんは。'))

if __name__ == "__main__":
    app.debug = True
    app.run()
