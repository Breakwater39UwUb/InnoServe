import os, sys
# Add the directory containing the 'bert' package to the Python path
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), 'my_packs')))
# print('-------------------------------------------------->'+os.getcwd())
from my_packs.db import query_url, query_line_id, save_group_member, find_group_member
from my_packs.utils import parse_url, parse_lineid, is_contain_IDcard
from my_packs.db import (
    query_url,
    query_line_id,
    query_user_token,
    insert_user_token,
    check_group_existed,
    insert_group,
    update_group,
    query_user_link_group_list,
    delete_group,
    check_group_customName_existed,
    save_message,
    query_user_message_for_predict,
    update_message_after_predict,
    query_userId_list_in_group,
    query_title_tags
)
from .core import bert_predict
from .llama3 import get_llama3_response
from my_packs.predict import bert_predict as bert_predict_from_my_packs
from LSI import lsi
import opencc
commands_info = {
    '/說明': '顯示所有可接受的指令。',
    '/綁定群組': '貼上群組ID來綁定群組。',
    '/解除綁定': '貼上群組名稱(或ID)來解除綁定群組。',
    '/已綁定的群組': '顯示已綁定的群組列表。',
    '/群組ID': '顯示當前群組的群組ID。'
    # '/檢查謠言': '輸入或貼上可疑的文本，以檢查它是否為謠言。',
    # '/檢查釣魚網站': '輸入或貼上任何網站，以檢查它是否為詐騙網站。',
    # '/檢查詐騙帳號': '輸入或貼上一個Line ID，以檢查它是否為詐騙Line帳戶。',
    # '/save group member': '將給定訊息的群組成員保存到資料庫中。'
}

commands = {
    'help': '/說明',
    'check_rumor': '/檢查謠言',
    'check_scam_site': '/檢查釣魚網站',
    'check_line_id': '/檢查詐騙帳號',
    'show_group_id': '/群組ID',
    'save_group_member': '/save group member',
    'login_user': '/綁定使用者',
    'link_group': '/綁定群組',
    'unlink_group': '/解除綁定',
    'get_link_group_list': '/已綁定的群組',
    'cancel': '/取消',
    'how_to_bind': '/如何綁定群組',
    'how_to_unbind': '/如何解除群組',
    'func_menu': '/群組功能列表',
    'tutorial': '/說明整體流程',
}

def help():
    '''Print usages of commands.'''

    result = ''
    for command, info in commands_info.items():
        result += f'{command}: {info}\n'

    return result

def check_rumor(text: str, args: tuple = ('',)):
    '''Check whether the given string is a rumor or not.

    Parameters
    ----------
    text: str
        The text to analyze for potential rumors.
    args: tuple
        Send args[0] as 'test' to test case.

    Returns
    -------
    result: tuple
        A tuple containing:
        - bool : Whether the text is identified as a rumor (`True`) or not (`False`).
        - str : A message intended for the user based on the analysis.
    '''

    if args[0] == 'test':
        msg = '---測試---\n相似度: 100% 用於測試案例。'
        msg += '\n這可能是謠言。'
        rumorflag = True
        return (rumorflag, msg)

    # result = text_similarity(text, 5)
    result = lsi.check_rumor(text)
    result = sorted(result, key=lambda x: x['相似度'], reverse=True)
    similarity = result[0]['相似度']

    msg = '相似度: ' + f'{similarity: .2%}'
    if similarity >= 0.8:
        tags = query_title_tags(result[0]['標題'])
        msg += f'\n以下對話比對過後極為可能是"{tags[0]}":\n\n'
        msg += text
        msg += '\n\n相關新聞: ' + result[0]['標題']
        rumorflag = True
    else:
        # msg += '\n這可能不是謠言:\n'
        rumorflag = False

    return (rumorflag, msg)

def check_scam_site(url: str):
    '''Check whether the given URL is a scam site or not.

    Parameters:
    url (str): The URL to check.

    Returns:
    result (str): The message send to user.
    '''

    if url is None or url == '':
        return '網址為空。'

    url_status = query_url(url)

    if url_status == True:
        return '該網址是詐騙網站。'
    elif url_status == False:
        return '該網址可能不是詐騙網站。'
    else:
        return '檢查網址時發生錯誤。'

def check_line_id(line_id: str):
    '''Check whether the given Line ID is a scam account or not.

    Parameters:
    line_id (str): The Line ID to check.

    Returns:
    result (str): The message send to user.
    '''

    if line_id is None or line_id == '':
        return 'Line ID 為空。'

    url_status = query_line_id(line_id)

    if url_status == True:
        return '該 Line ID 是詐騙帳戶。'
    elif url_status == False:
        return '該 Line ID 可能不是詐騙帳戶。'
    else:
        return '檢查 Line ID 時發生錯誤。'

def save_member(uuid: str,
                member_name: str,
                group_id: str,
                status: int = None):
    '''Save a group member with given infomation to the database.

    Parameters:
    uuid: string of user id
    member_name: string of user name
    group_id: string of group id
    status: int, status determines whether it is deleted, default is `Null` in DB

    Returns:
    result: string, the message send to user.
    '''

    if uuid is None or uuid == '':
        return 'Line ID 為空。'

    save_result = save_group_member(uuid, member_name, group_id, status)
    if save_result == 'Success':
        result = '您已成功保存到資料庫。'
    else:
        result = '保存到資料庫時發生錯誤。'
    return result

# TODO: Update auto_check_url documentation
def auto_check_url(message: str,
                   group_info,
                   args: tuple = ('',)):
    '''Auto check scam site url in message.

    Parameters
    ----------
    message: str
        The message to check url if it contains url.
    group_info: linebot.models.responses.Group
        Group information of the message sent to.
    args: tuple
        Send args[0] as 'test' to test case.
    
    Returns
    -------
    result: tuple
        Tuple of result message and danger url.
        - str : The result message intended for the user.
        - list: List of detected urls.
    '''
    scam_sites = []
    result_msg = ''

    if message == commands['show_group_id']:
        return (result_msg, scam_sites)

    urls = parse_url(message)


    if args[0] == 'test':
        result_msg += '---測試---\n偵測到詐騙網站。'
        scam_sites.append('https://example.scam.com')
        return (result_msg, str(scam_sites))

    for url in urls:
        if query_url(url) == True:
            scam_sites.append(url)

    if scam_sites != []:
        temp = '\n'.join(scam_sites)
        temp = temp.replace('.', ' ')
        # result_msg = f'來自 {group_info.group_name}\n'
        result_msg += f'以下網址是內政部警政署記錄的詐騙網站，請勿點擊或前往。\n{temp}'
    return (result_msg, scam_sites)

def auto_check_line_id(text: str,
                       group_info,
                       args: tuple = ('',)):
    '''Auto check whether the given message include a scam account or not.

    Parameters
    ----------
    text: str
        The message to check scam Line ID if it contains Line ID.
    group_info: linebot.models.responses.Group
        Group information of the message sent to.
    args: tuple
        Send args[0] as 'test' to test case.

    Returns
    -------
    result: tuple
        Tuple of result message and danger url.
        - str : The result message intended for the user.
        - str: Suspected accounts.
    '''

    sus_account = None
    result_msg = ''

    if args[0] == 'test':
        sus_account = 'susID'
        result_msg += f'---測試---\n可疑的 Line ID:\n{sus_account}'
        return (result_msg, sus_account)

    if text == commands['show_group_id']:
        return (result_msg, sus_account)

    for item in parse_lineid(text):
        if query_line_id(item):
            sus_account = item
            break

    if sus_account is not None:
        # result_msg += f'來自 {group_info.group_name}\n'
        result_msg += f'以下是內政部警政署記錄的可疑 Line ID:\n{sus_account}'
    elif sus_account is None:
        pass
    else:
        result_msg += '檢查 Line ID 時發生錯誤。'

    return (result_msg, sus_account)

def auto_check_PersonalData(text: str,
                            group_info,
                            args: tuple = ('',)):
    '''Auto check whether personal data is send to the group chat.

    Parameters
    ----------
    text: str
        The message to check.
    group_info: Any
        Group infomation where message was sent to.
    args: tuple
        Send args[0] as 'test' to test case.

    Returns
    ----------
    tuple
        A tuple containing:
        - bool : Whether there is a personal data was detected.
        - str : A message intended for the user based on the detection.
    '''
    result_msg = ''
    pdFlag = False

    if args[0] == 'test':
        if type(group_info) == str:
            result_msg = f'---測試---\n您在 "{group_info}" 發送了以下個資。\n'
        else:
            result_msg = f'---測試---\n您在 "{group_info.group_name}" 發送了以下個資。\n'
        result_msg += '身分證號碼: F000000000\n'
        result_msg += '個人/隱私資料: ' + text
        return (True, result_msg)
    
    if text == commands['show_group_id']:
        return (pdFlag, result_msg)

    if is_contain_IDcard(text) == True:
        pdFlag = True
        result_msg += f'偵測到疑似洩漏個資之訊息，請警慎回應避免個資外洩。\n\n'
        result_msg += '身分證號碼: ' + text + '\n\n'
    if bert_predict_from_my_packs(text, 'model_pd'):
        pdFlag = True
        if result_msg == '':
            result_msg += f'偵測到疑似洩漏個資之訊息，請警慎回應避免個資外洩。\n\n'
        result_msg += '個人/隱私資料: ' + text

    return (pdFlag, result_msg)

def login_user(userId:str):
    if query_user_token(userId) is None:
        insert_user_token(userId)

def link_group(userId:str, groupId:str, name:str):
    # if check_group_customName_existed:
    #     return '群組名稱已重複'
    if check_group_existed(userId, groupId) is None:
        insert_group(userId, groupId, name)
        return '已新增群組'
    else:
        update_group(userId, groupId, name)
        return '更新群組名稱'

def get_link_group_list(userId:str):
    results = query_user_link_group_list(userId)
    if not results:
        return "沒有任何綁定中的群組"
    result_str = '以綁定群組列表:\n'
    result_str += "\n".join(row[0] for row in results)  # 將結果以\n分隔合併成字串
    return result_str
def unlink_group(userId:str,name:str):
    if check_group_customName_existed(userId, name):
        delete_group(userId,name)
        return True
    else: 
        return False
def predict_is_user_scaming(userId:str, groupId:str, content:str,group_info):
    userId_list = []
    predict_result=0
    save_message(message=content, uuid= userId, groupid=groupId)
    messages = query_user_message_for_predict(userId,groupId)
    contents = [row[0] for row in messages]
    combined_content = ''.join(contents)
    response_prefix = ''
    response_from_llama = ''
    rumor_result = []
    if len(contents)>2 and len(combined_content)>50: #判斷訊息總數是否超過2筆且內容加總超過30字
    # if True:
        # if bert_predict(combined_content) == True: #判斷是否被詐騙
        # if True:
            # userId_list = query_userId_list_in_group(groupId) # move to app.py
            # response_from_llama = get_llama3_response('以下是我被詐騙的情境，依照情境給予反詐騙的建議?用50字以內繁體中文簡短回答：'+combined_content)
            # response_prefix= f'偵測到詐騙訊息，以下提供建議：' + '\n'
            # converter = opencc.OpenCC('s2t.json')
            # response_from_llama = converter.convert(response_from_llama)  # 漢字
            # predict_result += 2
        rumor_result = check_rumor(combined_content)
        if rumor_result[0]==True:
            predict_result += 1
        update_message_after_predict(userId, groupId)
        return predict_result,userId_list,response_prefix+response_from_llama,rumor_result[1]
    return predict_result,userId_list,response_prefix+response_from_llama,False
