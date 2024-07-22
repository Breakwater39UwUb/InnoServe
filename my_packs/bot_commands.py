from lsa.lsa import text_similarity
from my_packs.db import query_url, query_line_id, query_user_token, insert_user_token, check_group_existed, insert_group, update_group, query_user_link_group_list, delete_group, check_group_customName_existed

commands_info = {'/help': 'Shows all accpetable commands. Commands are case insensitive.',
                 '/check rumor': 'Type or paste a suspect text to check whether it is a rumor or not.',
                 '/check scam site': 'Type or paste any site to check whether it is a scam website or not.',
                 '/check line id': 'Type or paste a Line ID to check whether it is a scam Line account or not.',
                 '/show group id': 'Show group ID of current group.'}
commands = {'help': '/help',
            'check_rumor': '/check rumor',
            'check_url': '/check scam site',
            'check_line_id': '/check line id',
            'show_group_id': '/show group id'}

def help():
    '''Print usages of commands.'''

    result = ''
    for command, info in commands_info.items():
        result += f'{command}: {info}\n'

    return result

def check_rumor(text: str):
    '''Check whether the given string is a rumor or not.

    Parameters:
    text (str): The suspect text to check.

    Returns:
    result (str): The message send to user.
    '''

    result = text_similarity(text, 5)
    result = sorted(result, key=lambda x: x[1], reverse=True)
    similarity = result[0][1]
    result = 'Similarity: ' + f'{similarity: .2%}'

    if similarity >= 0.6:
        result += '\nThis might be a rumor.'
    else:
        result += '\nThis might not be a rumor.'

    return result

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
    
    
    