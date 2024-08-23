import os, sys
# Add the directory containing the 'bert' package to the Python path
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), 'bert')))
# print('-------------------------------------------------->'+os.getcwd())
from lsa.lsa import text_similarity
from my_packs.db import query_url, query_line_id, save_group_member, find_group_member
from my_packs.utils import parse_url, parse_lineid, is_contain_IDcard
from my_packs.db import query_url, query_line_id, query_user_token, insert_user_token, check_group_existed, insert_group, update_group, query_user_link_group_list, delete_group, check_group_customName_existed, save_message, query_user_message_for_predict, update_message_after_predict, query_userId_list_in_group
from bert.predict import bert_predict
commands_info = {'/help': 'Shows all accpetable commands. Commands are case insensitive.',
                 '/check rumor': 'Type or paste a suspect text to check whether it is a rumor or not.',
                 '/check scam site': 'Type or paste any site to check whether it is a scam website or not.',
                 '/check line id': 'Type or paste a Line ID to check whether it is a scam Line account or not.',
                 '/show group id': 'Show group ID of current group.',
                 '/save group member': 'Save a group member with given infomation to the database.'}
commands = {'help': '/help',
            'check_rumor': '/check rumor',
            'check_url': '/check scam site',
            'check_line_id': '/check line id',
            'show_group_id': '/show group id',
            'save_group_member': '/save group member'}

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
        msg = '---Test---\nSimilarity: 100% for test case.'
        msg += '\nThis might be a rumor.'
        rumorflag = True
        return (rumorflag, msg)

    result = text_similarity(text, 5)
    result = sorted(result, key=lambda x: x[1], reverse=True)
    similarity = result[0][1]

    msg = 'Similarity: ' + f'{similarity: .2%}'
    if similarity >= 0.6:
        msg += '\nThis might be a rumor.'
        rumorflag = True
    else:
        msg += '\nThis might not be a rumor.'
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
        return 'URL is blank.'

    url_status = query_url(url)

    if url_status == True:
        return 'The URL is a scam website.'
    elif url_status == False:
        return 'The URL might not be a scam website.'
    else:
        return 'Error occurred while checking the URL.'

def check_line_id(line_id: str):
    '''Check whether the given Line ID is a scam account or not.

    Parameters:
    line_id (str): The Line ID to check.

    Returns:
    result (str): The message send to user.
    '''

    if line_id is None or line_id == '':
        return 'Line ID is blank.'

    url_status = query_line_id(line_id)

    if url_status == True:
        return 'The Line ID is a scam account.'
    elif url_status == False:
        return 'The Line ID might not be a scam account.'
    else:
        return 'Error occurred while checking the Line ID.'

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
        return 'Line ID is blank.'

    save_result = save_group_member(uuid, member_name, group_id, status)
    if save_result == 'Success':
        result = 'You are saved to database successfully.'
    else:
        result = 'Error occurred while saving to database.'
    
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

    urls = parse_url(message)

    scam_sites = []
    result_msg = ''

    if args[0] == 'test':
        result_msg += '---Test---\nScam site detected.'
        scam_sites.append('https://example.scam.com')
        return (result_msg, str(scam_sites))

    for url in urls:
        if query_url(url) == True:
            scam_sites.append(url)

    if scam_sites != []:
        temp = '\n'.join(scam_sites)
        result_msg = f'From {group_info.group_name}\n'
        result_msg += f'Following urls are scam sites recorded on NPA.\n{temp}'
    result = (result_msg, scam_sites)

    return result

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
        result_msg += f'---Test---\nSuspected Line ID:\n{sus_account}'
        return (result_msg, sus_account)

    for item in parse_lineid(text):
        if query_line_id(item):
            sus_account = item
            break

    if sus_account is not None:
        result_msg += f'From {group_info.group_name}\n'
        result_msg += f'Suspected Line ID recorded on NPA:\n{sus_account}'
    elif sus_account is None:
        pass
    else:
        result_msg += 'Error occurred while checking the Line ID.'

    result = (result_msg, sus_account)
    return result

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

    if args[0] == 'test':
        if type(group_info) == str:
            result_msg = f'---TEST---\nYou send following personal information in "{group_info}".\n'
        else:
            result_msg = f'---TEST---\nYou send following personal information in "{group_info.group_name}".\n'
        result_msg += 'ID card number: F000000000\n'
        result_msg += 'personal/private data: ' + text
        return (True, result_msg)

    result_msg = ''
    pdFlag = False
    if is_contain_IDcard(text) == True:
        pdFlag = True
        result_msg += f'You send following personal information in "{group_info.group_name}".\n'
        result_msg += 'ID card number: ' + text
    if bert_predict(text, 'model_pd'):
        pdFlag = True
        result_msg += f'You send following personal information in "{group_info.group_name}".\n'
        result_msg += 'personal/private data: ' + text

    return (pdFlag, result_msg)

def login_user(userId:str):
    if query_user_token(userId) is None:
        insert_user_token(userId)

def link_group(userId:str, groupId:str, name:str):
    if check_group_customName_existed:
        return '群組名稱已存在'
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
    result_str = '群組:\n'
    result_str += "\n".join(row[0] for row in results)  # 將結果以\n分隔合併成字串
    return result_str
def unlink_group(userId:str,name:str):
    if check_group_customName_existed(userId, name):
        delete_group(userId,name)
        return True
    else: 
        return False
def predict_is_user_scaming(userId:str, groupId:str, content:str):
    userId_list = []
    save_message(userId,groupId,content)
    messages = query_user_message_for_predict(userId,groupId)
    contents = [row[0] for row in messages]
    combined_content = ''.join(contents)
    if len(contents)>2 and len(combined_content)>30: #判斷訊息總數是否超過2筆且內容加總超過30字
        if bert_predict(combined_content, 'model_sc') == 1: #判斷是否被詐騙
            userId_list = query_userId_list_in_group(groupId)
        update_message_after_predict(userId, groupId)
    return userId_list
        
        

        
        
    
    
    
    
