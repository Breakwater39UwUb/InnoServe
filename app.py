from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.models import TemplateSendMessage, ButtonsTemplate, MessageAction
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
import mypath
from my_packs.bot_commands import *
from my_packs.db import save_message, find_group_member

app = Flask(__name__)

line_bot_api = LineBotApi(mypath.CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(mypath.CHANNEL_SECRET)

# store user id to reply
waiting_for_rumor_check = set()
waiting_for_url_check = set()
waiting_for_id_check = set()

members_to_alert = set()
'''Set of members to alert for suspicious messages in the group'''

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
    # message_text = str.lower(message_text)
    user_id = event.source.user_id
    try:
        group_id = event.source.group_id
        group_info = line_bot_api.get_group_summary(group_id=group_id)
    except:
        group_id = None
    reply_text = '您可以輸入 /說明 以獲取更多資訊。'
    push_text = None

    if message_text == '/說明':
        reply_text = help()
    if message_text == '/檢查謠言':
        waiting_for_rumor_check.add(user_id)
        reply_text = commands_info[message_text]
    elif user_id in waiting_for_rumor_check:
        waiting_for_rumor_check.remove(user_id)
        reply_text = check_rumor(message_text)

    if message_text == '/檢查釣魚網站':
        waiting_for_url_check.add(user_id)
        reply_text = commands_info[message_text]
    elif user_id in waiting_for_url_check:
        waiting_for_url_check.remove(user_id)
        reply_text = check_scam_site(message_text)

    if message_text == '/檢查詐騙帳號':
        waiting_for_id_check.add(user_id)
        reply_text = commands_info[message_text]
    elif user_id in waiting_for_id_check:
        waiting_for_id_check.remove(user_id)
        reply_text = check_line_id(message_text)
    #判斷事件來源為群組或單使用者
    if event.source.type=='group':
        # Detect rumors
        rumor_result = check_rumor(message_text) # The tuple is used for test case
        if rumor_result[0] == True:
            line_bot_api.push_message(user_id, TextSendMessage(text=rumor_result[1]))

        # Detect suspicious Line ID
        dangerous_account = auto_check_line_id(message_text, group_info) # The tuple is used for test case
        if dangerous_account[1] is not None:
            push_text = dangerous_account[0]
            members_to_alert = set(find_group_member(user_id, group_id))
            for member in members_to_alert.copy():
                member = str(member)
                line_bot_api.push_message(member, TextSendMessage(text=push_text))
                members_to_alert.remove(member)

        # Detect scam sites
        dangerous_url = auto_check_url(message_text, group_info) # The tuple is used for test case
        if dangerous_url[1] != []:
            push_text = dangerous_url[0] + dangerous_url[1]
            members_to_alert = set(find_group_member(user_id, group_id))
            for member in members_to_alert.copy():
                member = str(member)
                line_bot_api.push_message(member, TextSendMessage(text=push_text))
                members_to_alert.remove(member)

        # Detect personal data
        pdResult = auto_check_PersonalData(message_text, group_info) # The tuple is used for test case
        if pdResult[0] == True:
            line_bot_api.push_message(user_id, TextSendMessage(text=pdResult[1]))

        

        if message_text == '/show group id':
            reply_text = f'當前群組 ID: {group_id}'
        if message_text.startswith('/')!= True:
            results = predict_is_user_scaming(user_id, group_id, message_text)
            print(results)
            for n in results[0]:
                print('n:'+n)
                line_bot_api.push_message(n, TextSendMessage(text=results[1]))
    else:
        if message_text == '/說明':
            button1 = MessageAction(label="說明整體流程", text="/說明整體流程")
            button2 = MessageAction(label="如何綁定群組", text="/如何綁定群組")
            button3 = MessageAction(label="如何解除群組", text="/如何解除群組")
            buttons_template = ButtonsTemplate(
                title='說明選單',
                text='請選擇:',
                actions=[button1,button2,button3]
            )
            template_message = TemplateSendMessage(
                alt_text='Buttons Template',
                template = buttons_template
            )
            line_bot_api.reply_message(
                event.reply_token,
                template_message
            )
        elif message_text == '/如何綁定群組':
            reply_text = '輸入/綁定群組 群組ID 群組名稱'
        elif message_text == '/如何解除群組':
            reply_text = '輸入/解除群組 群組名稱'
        elif message_text == '/說明整體流程':
            reply_text = '1.請先綁定使用者\n2.邀請機器人至任一群組\n3.在群組內輸入/群組ID\n4.透過該群組ID做綁定'
        elif message_text == '/綁定使用者':
            login_user(user_id)
            reply_text = '綁定成功!'
        elif message_text == '/已綁定的群組':
            reply_text = get_link_group_list(user_id)
        elif event.message.text.startswith('/綁定群組'):
            group_uuid = event.message.text.replace('/綁定群組','').split(',',1)[0].strip().replace('/','')
            name = event.message.text.replace('/綁定群組','').split(',',1)[1].strip()
            reply_text = link_group(user_id, group_uuid, name)
        elif event.message.text.startswith('/解除綁定'):
            name = event.message.text.replace('/解除綁定','').strip()
            if unlink_group(user_id, name):
                reply_text='解除綁定成功!'
            else: 
                reply_text='群組不存在!'

    # dev block to satisfy the database structure
    if message_text == '/dev get member id':
        member_profile = line_bot_api.get_group_member_profile(group_id=group_id, user_id=user_id)
        reply_text = f'{member_profile.display_name}\n{member_profile.user_id}'

    # dev block to satisfy the database structure
    if message_text == '/save group member':
        member_profile = line_bot_api.get_group_member_profile(group_id=group_id, user_id=user_id)
        reply_text = save_member(uuid=user_id,
                                 member_name=member_profile.display_name,
                                 group_id=group_id)

    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=reply_text)
    )
    save_message(message=message_text, groupid=group_id, uuid=user_id)

if __name__ == "__main__":
    app.debug = True
    app.run(port=80)
     
