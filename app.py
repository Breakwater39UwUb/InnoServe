from flask import Flask, request, abort
# from linebot import LineBotApi, WebhookHandler
# from linebot.models import TextSendMessage, FlexSendMessage
from linebot.v3 import (
    WebhookHandler
)
from linebot.v3.exceptions import (
    InvalidSignatureError
)
from linebot.v3.messaging.models.push_message_request import PushMessageRequest
from linebot.v3.messaging.models.push_message_response import PushMessageResponse
from linebot.v3.messaging.models.reply_message_request import ReplyMessageRequest
from linebot.v3.messaging.models.reply_message_response import ReplyMessageResponse
from linebot.v3.messaging.models.group_summary_response import GroupSummaryResponse
from linebot.v3.messaging import (
    Configuration,
    ApiClient,
    MessagingApi,
    ReplyMessageRequest,
    TextMessage,
    FlexMessage,
    FlexContainer
)
from linebot.v3.webhooks import (
    MessageEvent,
    TextMessageContent
)
from linebot.v3.messaging.rest import ApiException
from pprint import pprint
import mypath
from my_packs.bot_commands import *
from my_packs.db import save_message, query_userId_list_in_group
from my_packs.FlexTemplates import (
    MenuFlex,
    GroupFuncDescFlex,
    AlertMessageFlex,
    AlertMessageFlexPath,
    BotDesc
)

app = Flask(__name__)

configuration = Configuration(access_token=mypath.CHANNEL_ACCESS_TOKEN)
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

@handler.add(MessageEvent, message=TextMessageContent)
def handle_message(event):
    message_text = event.message.text
    user_id = event.source.user_id
    reply_text = ''
    default_reply_text = '請從圖文選單中選擇功能。'
    alertMessages = ['無', '無', '無', '無', '無']

    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        try:
            group_id = event.source.group_id
            group_info = line_bot_api.get_group_summary(group_id=group_id)
        except Exception as e:
            group_id = None
            print("Exception when calling MessagingApi->get_group_summary: %s\n" % e)

        #判斷事件來源為群組
        if event.source.type=='group':
            # Detect personal data
            pdResult = auto_check_PersonalData(message_text, group_info) # The tuple is used for test case
            if pdResult[0] == True:
                # Record alert message
                alertMessages[0] = f'{pdResult[1]} \n\n'
                # alert_users(group_info, pdResult[1], line_bot_api)

            # Detect scam sites
            dangerous_url = auto_check_url(message_text, group_info) # The tuple is used for test case
            if dangerous_url[1] != []:
                # push_text = dangerous_url[0]# + dangerous_url[1]
                alertMessages[1] = f'{dangerous_url[0]} \n\n'
                # alert_users(group_info, push_text, line_bot_api)

            # Detect suspicious Line ID
            dangerous_account = auto_check_line_id(message_text, group_info) # The tuple is used for test case
            if dangerous_account[1] is not None:
                alertMessages[2] = f'{dangerous_account[0]} \n\n'
                # alert_users(group_info, push_text, line_bot_api)

            # 預測詐騙訊息
            if message_text.startswith('/')!= True:
                results = predict_is_user_scaming(user_id, group_id, message_text,group_info)
                # print(results)
                action = results[0]
                if action!=0:
                    if action >= 2:
                        action -= 2
                        alertMessages[3] = f'{results[2]} \n\n'
                    if action >= 1:
                        action -= 1
                        alertMessages[4] = f'{results[3]} \n\n'

            if alertMessages != ['無', '無', '無', '無', '無']:
                alert_users(group_info, alertMessages, line_bot_api)

            if message_text == commands['show_group_id']:
                reply_text = f'當前群組 ID: {group_id}'
                reply_text = [TextMessage(text=reply_text)]
                reply_message_request = ReplyMessageRequest(replyToken = event.reply_token, messages = reply_text)
                api_response = line_bot_api.reply_message(reply_message_request)
                print("The response of MessagingApi->reply_message:\n")
                pprint(api_response)
        else:   # 判斷事件來源為圖文選單
                # Check if the user is in the middle of a process
            if user_id in user_state:
                current_process = user_state[user_id]

                # Handle ongoing group binding process
                if current_process == 'group_link_step_1':
                    group_uuid = message_text.replace('當前群組 ID: ','').strip()
                    if message_text == commands['cancel']:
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
                    if message_text == commands['cancel']:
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
                if message_text == commands['help']:
                    reply_text = BotDesc
                    alt_relpy_text = reply_text['body']['contents'][0]['text']
                elif message_text == commands['how_to_bind']:
                    reply_text = '輸入/綁定群組 群組ID 群組名稱'
                elif message_text == commands['how_to_unbind']:
                    reply_text = '輸入/解除群組 群組名稱'
                # elif message_text == '/說明整體流程':
                #     reply_text = '1.請先綁定使用者\n2.邀請此機器人至任一群組\n3.在群組內輸入/群組ID\n4.透過該群組ID做綁定'
                elif message_text == commands['login_user']:
                    login_user(user_id)
                    reply_text = '綁定成功!'
                elif message_text == commands['get_link_group_list']:
                    reply_text = get_link_group_list(user_id)
                elif message_text == '/綁定群組':
                    user_state[user_id] = 'group_link_step_1'
                    reply_text = '請貼上群組ID或輸入 /取消 取消操作'
                elif message_text == '/解除綁定':
                    user_state[user_id] = 'group_unlink_step_1'
                    reply_text = '請貼上要解除綁定的群組名稱\n或輸入 /取消 取消操作'
                elif message_text == commands['cancel']:
                    reply_text = '目前沒有進行中的操作可取消。'
                elif message_text == commands['func_menu']:
                    reply_text = MenuFlex
                    alt_relpy_text = reply_text['body']['contents'][0]['text']
                elif message_text == commands['tutorial']:
                    reply_text = GroupFuncDescFlex
                    alt_relpy_text = reply_text['body']['contents'][0]['text']
                elif message_text == commands['show_group_id']:
                    reply_text = '請將指令複製至欲綁定群組，並取得回應碼'
                else:
                    reply_text = '無效的指令\n請使用 /說明 查看所有可用的指令。'

            # Send the reply to the user
            if type(reply_text) == str:
                reply_text = [TextMessage(text=reply_text)]
                reply_message_request = ReplyMessageRequest(replyToken = event.reply_token, messages = reply_text)
            if type(reply_text) == dict:
                reply_text = [FlexMessage(altText=alt_relpy_text, contents=FlexContainer.from_dict(reply_text))]
                reply_message_request = ReplyMessageRequest(replyToken = event.reply_token, messages = reply_text)
            try:
                api_response = line_bot_api.reply_message(reply_message_request)
                print("The response of MessagingApi->reply_message:\n")
                pprint(api_response)
            except Exception as e:
                print("Exception when calling MessagingApi->push_message: %s\n" % e)

        # dev block to satisfy the database structure
        if message_text == '/dev get member id':
            member_profile = line_bot_api.get_group_member_profile(group_id=group_id, user_id=user_id)
            reply_text = f'{member_profile.display_name}\n{member_profile.user_id}'
            reply_message_request = ReplyMessageRequest(event.reply_token, TextMessage(text=reply_text))
            api_response = line_bot_api.reply_message(reply_message_request)
            # line_bot_api.reply_message( event.reply_token, TextSendMessage(text=reply_text) )
            print("The response of MessagingApi->reply_message:\n")
            pprint(api_response)

        # dev block to satisfy the database structure
        if message_text == '/save group member':
            member_profile = line_bot_api.get_group_member_profile(group_id=group_id, user_id=user_id)
            reply_text = save_member(uuid=user_id,
                                    member_name=member_profile.display_name,
                                    group_id=group_id)
            reply_message_request = ReplyMessageRequest(event.reply_token, TextMessage(text=reply_text))
            api_response = line_bot_api.reply_message(reply_message_request)
            # line_bot_api.reply_message( event.reply_token, TextSendMessage(text=reply_text) )
            print("The response of MessagingApi->reply_message:\n")
            pprint(api_response)

def alert_users(group: GroupSummaryResponse,
                messages: list,
                line_bot_api,
                msgType: str = 'flex'):
    '''Send push message to users in group.
    '''
    members_to_alert = set(query_userId_list_in_group(group.group_id))

    if msgType == 'text':
        push_message = [TextMessage(text=''.join(messages))]

    # Using Flex Message
    if msgType == 'flex':
        flex_message = AlertMessageFlex
        alt_relpy_text = flex_message['body']['contents'][0]['text']
        flex_message['body']['contents'][1]['contents'][0]['contents'][0]['text'] = f'從"{group.group_name}"'
        flex_message['body']['contents'][1]['contents'][1]['contents'][1]['text'] = messages[0]
        flex_message['body']['contents'][1]['contents'][2]['contents'][1]['text'] = messages[1]
        flex_message['body']['contents'][1]['contents'][3]['contents'][1]['text'] = messages[2]
        flex_message['body']['contents'][1]['contents'][4]['contents'][1]['text'] = messages[4]
        flex_message['body']['contents'][1]['contents'][5]['contents'][1]['text'] = messages[3]
        flex_message = FlexContainer.from_dict(flex_message)
        push_message = [FlexMessage(altText=alt_relpy_text, contents=flex_message)]

    for member in members_to_alert.copy():
        push_message_request = PushMessageRequest(to = member, messages = push_message)
        api_response = line_bot_api.push_message(push_message_request)
        members_to_alert.remove(member)
        # print("The response of MessagingApi->push_message:\n")
        # pprint(api_response)

if __name__ == "__main__":
    app.debug = True
    app.run(port=80)
