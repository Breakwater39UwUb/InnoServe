from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.models import TemplateSendMessage, ButtonsTemplate, MessageAction
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
from linebot.models import FlexSendMessage, BubbleContainer, ImageComponent
import mypath
from my_packs.bot_commands import *
from my_packs.db import save_message, find_group_member
from my_packs.FlexTemplates import MenuFlex, GroupFuncDescFlex, BotInfoFlex, BotDesc

app = Flask(__name__)

line_bot_api = LineBotApi(mypath.CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(mypath.CHANNEL_SECRET)

# store user id and state to reply
user_state = {}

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
    user_id = event.source.user_id
    try:
        group_id = event.source.group_id
        group_info = line_bot_api.get_group_summary(group_id=group_id)
    except:
        group_id = None
    reply_text = ''
    default_reply_text = '請從圖文選單中選擇功能。'
    push_text = None

    #判斷事件來源為群組
    if event.source.type=='group':
        # Detect personal data
        pdResult = auto_check_PersonalData(message_text, group_info) # The tuple is used for test case
        if pdResult[0] == True:
            members_to_alert = set(pdResult[2])
            for member in members_to_alert.copy():
                member = str(member)
                line_bot_api.push_message(member, TextSendMessage(text=pdResult[1]))
                members_to_alert.remove(member)

        # Detect scam sites
        urlResults = auto_check_url(message_text, group_info) # The tuple is used for test case
        if urlResults[1] != []:
            push_text = urlResults[0]# + dangerous_url[1]
            members_to_alert = set(urlResults[2])
            for member in members_to_alert.copy():
                member = str(member)
                line_bot_api.push_message(member, TextSendMessage(text=push_text))
                members_to_alert.remove(member)

        # Detect suspicious Line ID
        accountResults = auto_check_line_id(message_text, group_info) # The tuple is used for test case
        if accountResults[1] is not None:
            push_text = accountResults[0]
            members_to_alert = set(accountResults[2])
            for member in members_to_alert.copy():
                member = str(member)
                line_bot_api.push_message(member, TextSendMessage(text=push_text))
                members_to_alert.remove(member)

        # Detect rumors 
        # rumor_result = check_rumor(message_text) # The tuple is used for test case
        # if rumor_result[0] == True:
        #     line_bot_api.push_message(user_id, TextSendMessage(text=rumor_result[1]))

        # 預測詐騙訊息
        if message_text.startswith('/')!= True:
            results = predict_is_user_scaming(user_id, group_id, message_text,group_info)
            print(results)
            action = results[0]
            if action!=0:
                if action>=2:
                    action-=2
                    for user in results[1]:
                        print('n:'+user)
                        line_bot_api.push_message(user, TextSendMessage(text=results[2]))
                if action>=1:
                    action-=1
                    for user in results[1]:
                        line_bot_api.push_message(user, TextSendMessage(text=results[3]))
                    

        if message_text == '/show group id':
            reply_text = f'當前群組 ID: {group_id}'
            line_bot_api.reply_message( event.reply_token, TextSendMessage(text=reply_text) )
    else:   # 判斷事件來源為圖文選單
            # Check if the user is in the middle of a process
        if user_id in user_state:
            current_process = user_state[user_id]

            # Handle ongoing group binding process
            if current_process == 'group_link_step_1':
                group_uuid = message_text.replace('當前群組 ID: ','').strip()
                if message_text == '/取消':
                    reply_text = "綁定群組操作已取消。"
                    del user_state[user_id]  # Clear state and cancel operation
                else:
                    group_uuid = message_text.replace('當前群組 ID: ','').strip()
                    try:
                        group_info = line_bot_api.get_group_summary(group_id=group_uuid)
                        name = group_info.group_name
                        reply_text = link_group(user_id, group_uuid, name)
                        reply_text += "\n群組綁定成功!"
                        del user_state[user_id]  # Clear state after successful binding
                    except:
                        reply_text = "無效的群組ID，請重新貼上正確的群組ID\n或輸入 /取消 取消操作。"

            # Handle ongoing group unlinking process
            elif current_process == 'group_unlink_step_1':
                if message_text == '/取消':
                    reply_text = "解除綁定操作已取消。"
                    del user_state[user_id]  # Clear state and cancel operation
                else:
                    name = message_text.strip()
                    if unlink_group(user_id, name):
                        reply_text = '解除綁定成功!'
                    else:
                        reply_text = '群組不存在!'
                    del user_state[user_id]  # Clear state after unlinking

            # Handle description button menu
            elif current_process == '':
                pass
        else:
            # Handle initial commands
            if message_text == '/說明':
                reply_text = BotDesc
                alt_relpy_text = reply_text['body']['contents'][0]['text']
            elif message_text == '/如何綁定群組':
                reply_text = '輸入/綁定群組 群組ID 群組名稱'
            elif message_text == '/如何解除群組':
                reply_text = '輸入/解除群組 群組名稱'
            # elif message_text == '/說明整體流程':
            #     reply_text = '1.請先綁定使用者\n2.邀請此機器人至任一群組\n3.在群組內輸入/群組ID\n4.透過該群組ID做綁定'
            elif message_text == '/綁定使用者':
                login_user(user_id)
                reply_text = '綁定成功!'
            elif message_text == '/已綁定的群組':
                reply_text = get_link_group_list(user_id)
            elif message_text == '/綁定群組':
                user_state[user_id] = 'group_link_step_1'
                reply_text = '請貼上群組ID或輸入 /取消 取消操作'
            elif message_text == '/解除綁定':
                user_state[user_id] = 'group_unlink_step_1'
                reply_text = '請貼上要解除綁定的群組名稱\n或輸入 /取消 取消操作'
            elif message_text == '/取消':
                reply_text = '目前沒有進行中的操作可取消。'
            elif message_text == '/群組功能列表':
                reply_text = MenuFlex
                alt_relpy_text = reply_text['body']['contents'][0]['text']
            elif message_text == '/說明整體流程':
                reply_text = GroupFuncDescFlex
                alt_relpy_text = reply_text['body']['contents'][0]['text']
            elif message_text == '/show group id':
                reply_text = '請將指令複製至欲綁定群組，並取得回應碼'
            else:
                reply_text = '無效的指令\n請使用 /說明 查看所有可用的指令。'

        # Send the reply to the user
        if type(reply_text) == str:
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reply_text))
        if type(reply_text) == dict:
            line_bot_api.reply_message(event.reply_token, FlexSendMessage(alt_text=alt_relpy_text, contents=reply_text))


    # dev block to satisfy the database structure
    if message_text == '/dev get member id':
        member_profile = line_bot_api.get_group_member_profile(group_id=group_id, user_id=user_id)
        reply_text = f'{member_profile.display_name}\n{member_profile.user_id}'
        line_bot_api.reply_message( event.reply_token, TextSendMessage(text=reply_text) )

    # dev block to satisfy the database structure
    if message_text == '/save group member':
        member_profile = line_bot_api.get_group_member_profile(group_id=group_id, user_id=user_id)
        reply_text = save_member(uuid=user_id,
                                 member_name=member_profile.display_name,
                                 group_id=group_id)
        line_bot_api.reply_message( event.reply_token, TextSendMessage(text=reply_text) )
if __name__ == "__main__":
    app.debug = True
    app.run(port=80)
     
