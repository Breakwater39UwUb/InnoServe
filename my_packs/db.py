'''Module for db connection and usage'''
# TODO: Remove all db objects and state flow in functions after code review

import pymysql
from pymysql.constants.ER import DUP_ENTRY
import csv
import json
from my_packs import utils
import uuid

DEFAULT_DB = 'innoserve'
# TODO: Add default host and tables.

def db_upload_file(filename: str,
                   host_name: str = 'localhost',
                   db_name: str = DEFAULT_DB,
                   table_name: str = 'rumors',
                   file_format: str = 'json'):
    """Upload in given file

    Args:
        filename: File under ./SaveData/
        db_name: Database to connect, default connect to innoserve database
        file_format: Default = 'json'
    No returns
    """

    if file_format not in ['csv', 'json']:
        raise Exception('file_format must be csv or json')
    
    db = init_db(db_name, host_name)
    log = utils.Debug_Logger('init_db')

    if db is None:
        log.log('Failed to connect to MySQL database.', 30)
        return

    cursor = db.cursor()
    cursor.execute("SET NAMES utf8mb4")
    cursor.execute("SET CHARACTER SET utf8mb4")
    cursor.execute("SET character_set_connection=utf8mb4")
    # cursor.execute(command)

    with open(filename, 'r', encoding='utf-8') as file:
        if file_format == 'csv':
            lines = csv.reader(file)
        if file_format == 'json':
            lines = json.load(file)

        for line in lines:
            # Update table
            command = f"INSERT INTO {table_name}\
                (id, publish_date, title, tag, content) VALUES\
                (%s, %s, %s, %s, %s)"

            if file_format == 'csv':
                id, publish_date, title, tag, content = line[0], line[1], line[2], line[3], line[4]
            if file_format == 'json':
                id = int(line['id'])
                publish_date = line['date']
                title = line['title']
                tag = line['tag']
                content = line['content']

            article = (id, publish_date, title, tag, content)

            try:
                cursor.execute(command, article)
                db.commit()
            except pymysql.IntegrityError as e:
                if e.args[0] == DUP_ENTRY:
                    log.log(e)
                    pass
        db.close()
        log.log(f'{filename} uploaded successfully.')

def fetch_all(table: str):
    '''Download all reviews from given table'''

    db = init_db()
    if db is None:
        return
    cursor = db.cursor()
    command = f"SELECT * FROM `{table}`"
    cursor.execute(command)
    reviews = cursor.fetchall()
    db.close()

    path = table + '.json'
    
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(reviews, file, ensure_ascii=False, indent=4)
    print(f'Table saved to: {path}')

def query_url(url: str, table_name: str='npa_weburl'):
    '''Find url from npa_weburl table to check whether it is a scam site or not.
    
    Parameters:
    url: str, url to check
    table_name: str, table name in innoserve database

    Returns:
    result: True if url is found, False otherwise
    '''

    db = init_db(host='lab404')
    if db is None:
        return

    if check_exist_table(table_name, db) == False:
        raise ValueError('Must given table name exist in database.')

    command = f"SELECT WEBSITE_NM FROM `{table_name}` WHERE WEBURL = %s"

    cursor = db.cursor()
    cursor.execute(command, (url,))
    result = cursor.fetchone()
    db.close()

    if result is None:
        return False
    return True

def query_line_id(line_id: str, table_name: str='npa_lineid'):
    '''Find line id from npa_lineid table to check whether it is a scam account or not.
    
    Parameters:
    line_id: str, line id to check
    table_name: str, table name in innoserve database

    Returns:
    result: True if url is found, False otherwise
    '''

    db = init_db(host='lab404')
    if db is None:
        return

    if check_exist_table(table_name, db) == False:
        raise ValueError('Must given table name exist in database.')

    command = f"SELECT account FROM `{table_name}` WHERE account = %s"

    cursor = db.cursor()
    cursor.execute(command, (line_id,))
    result = cursor.fetchone()
    db.close()

    if result is None:
        return False
    return True

def save_message(message: str,
                 uuid: str,
                 groupid: str = None,
                 table: str = 'message',
                 db=None):
    '''Upload Line Message with IDs to database.
    
    Parameters:
    message: text sent from user
    uuid: Line UUID from message sender
    groupid: Line Group ID, default None
    table: table name in innoserve database, default is `message`
    db: database object for testing, default None

    Returns:
    None
    '''

    db = init_db(host='lab404')
    if db is None:
        return 'failed'

    if check_exist_table(table, db) == False:
        raise ValueError('Must given table name exist in database.')

    command = f"INSERT INTO `{table}`(\
        `GroupId`,`UUID`,`Content`,`IsChecked`) VALUES(\
        %s, %s, %s, %s)"

    cursor = db.cursor()
    cursor.execute(command, (groupid, uuid, message, 0))
    db.commit()
    db.close()

def save_group_member(uuid: str,
                      member_name: str,
                      group_id: str,
                      status: int = None,
                      table_name: str = 'user_groups'):
    '''Save a group member with given infomation.

    Parameters:
    uuid: string of user id
    member_name: string of user name
    group_id: string of group id
    status: int, status determines whether it is deleted, default is `Null` in DB
    table_name: str, table name in innoserve database, default is `user_groups`

    Returns:
    string of result
    '''

    db = init_db(host='lab404')
    if db is None:
        return 'Failed to save_group_member()'

    if check_exist_table(table_name, db) == False:
        raise ValueError('Must given table name exist in database.')

    command = f"INSERT INTO `{table_name}`(\
        `User_UUID`, `Name`, `Group_UUID`, `IsDeleted`)\
        VALUES(%s, %s, %s, %s)"

    cursor = db.cursor()
    try:
        cursor.execute(command, (uuid, member_name, group_id, status))
        db.commit()
    except pymysql.IntegrityError as e:
        if not e.args[0] == DUP_ENTRY:
            db.close()
            raise e
        pass
    db.close()
    return 'Success'

def find_group_member(uuid: str,
                      group_id: str,
                      exclude_one: bool = False,
                      table_name: str = 'user_groups'):
    '''Find a member in a group.

    Parameters:
    uuid: string of user id to exclude
    group_id: string of group id
    exclude_one: bool, whether to exclude the user with given uuid, default is `False`
    table_name: str, table name in innoserve database, default is `user_groups`

    Returns:
    members: list, list of member IDs
    '''

    db = init_db(host='lab404')
    if db is None:
        return 'Failed to find_group_member()'

    if check_exist_table(table_name, db) == False:
        raise ValueError('Must given table name exist in database.')

    if exclude_one:
        command = f"SELECT\
                        self_2.User_UUID\
                    FROM\
                        user_groups AS self_1\
                        INNER JOIN user_groups as self_2 ON self_2.Group_UUID = %s\
                    WHERE\
                        self_2.User_UUID != %s"
        query_args = (group_id, uuid)
    else:
        command = f"SELECT\
                        User_UUID\
                    FROM\
                        user_groups\
                    WHERE\
                        Group_UUID = %s"
        query_args = (group_id,)

    cursor = db.cursor()
    try:
        cursor.execute(command, query_args)
        members = cursor.fetchall()
        members = [member[0] for member in members]
        db.close()
        return members
    except:
        return None

def check_exist_table(table_name: str, db=None):
    '''Check if the table is exist in database
    
    Parameters:
    table_name: table name in innoserve database

    Returns:
    result: True if the table exists in database
    '''

    if db is None:
        # No db object passed, initial one
        db = init_db()

        if db is None:
            return
        cursor = db.cursor()
        cursor.execute(f"SHOW TABLES LIKE '{table_name}'")
        result = cursor.fetchone()
        db.close()
    else:
        # Use given db object
        cursor = db.cursor()
        cursor.execute(f"SHOW TABLES LIKE '{table_name}'")
        result = cursor.fetchone()

    if result is None:
        return False
    return True

def get_connection_args(remote: str='localhost'):
    if remote == 'localhost':
        return 'localhost', 3306, '239mikuNFU@~@'
    if remote == 'lab404':
        return '192.168.196.201', 3306, 'lab404'

def init_db(db_name: str = 'innoserve', host:str = 'lab404'):
    log = utils.Debug_Logger('init_db')

    forward_ip, forward_port, pwd = get_connection_args(host)
    
    try:
        return pymysql.connect(host=forward_ip,
                            port=forward_port,
                            user="root",
                            database=db_name,
                            password=pwd,
                            charset='utf8mb4')
    except pymysql.err.OperationalError as err:
        log.log(f'Error connecting to MySQL database, check your database host and port.\nhost: {forward_ip}\nport: {forward_port}', 30)
        return None
def query_user_token(userId:str):
    db = init_db()
    sql_select = "SELECT * FROM user_token WHERE UUID=%s AND IsDeleted=0"
    if db is None:
        return
    cursor = db.cursor()
    cursor.execute(sql_select,(userId,))
    result = cursor.fetchone()
    db.close()
    return result

def insert_user_token(userId:str):
    db = init_db()
    uuid_value = uuid.uuid4()
    sql_insert = "INSERT INTO user_token (Token, UUID, IsDeleted) VALUES (%s,%s,0)"
    cursor = db.cursor()
    cursor.execute(sql_insert,(str(uuid_value),userId))
    db.commit()
    db.close()

def check_group_existed(userId:str, groupId:str):
    db = init_db()
    sql_select="SELECT * FROM user_groups WHERE User_UUID = %s AND Group_UUID = %s AND IsDeleted=0"
    cursor = db.cursor()
    cursor.execute(sql_select,(userId,groupId))
    result = cursor.fetchone()
    db.close()
    return result

def insert_group(userId:str,groupId:str,name:str):
    db = init_db()
    sql_insert = "INSERT INTO user_groups (User_UUID, Group_UUID, Name, IsDeleted) VALUES (%s,%s,%s,0)"
    cursor = db.cursor()
    cursor.execute(sql_insert,(userId,groupId,name))
    db.commit()
    db.close()

def update_group(userId:str,groupId:str,name:str):
    db = init_db()
    sql_update = "UPDATE user_groups SET Name = %s WHERE User_UUID = %s AND Group_UUID = %s AND IsDeleted = 0"
    cursor = db.cursor()
    cursor.execute(sql_update, (name, userId, groupId))
    db.commit()
    db.close()

def query_user_link_group_list(userId):
    db = init_db()
    sql_select = "SELECT a.Name FROM user_groups a WHERE User_UUID=%s AND IsDeleted = 0"
    cursor = db.cursor()
    cursor.execute(sql_select,(userId,))
    results = cursor.fetchall()  # 取得所有結果
    db.close()
    return results
def delete_group(userId:str, name:str):
    db = init_db()
    cursor=db.cursor()
    sql_update="UPDATE user_groups SET IsDeleted = 1 WHERE User_UUID=%s AND Name = %s"
    cursor.execute(sql_update,(userId,name))
    db.commit()
    db.close()
    
def check_group_customName_existed(userId:str,name:str):
    db = init_db()
    sql_select = "SELECT a.Name FROM user_groups a WHERE User_UUID=%s AND IsDeleted = 0"
    cursor = db.cursor()
    cursor.execute(sql_select,(userId,))
    results = cursor.fetchall()  # 取得所有結果
    cursor.close()
    db.close()
    print("Query results:", results)
    names_list = [n[0] for n in results]
    return name in names_list
def save_user_message_in_group(userId:str, groupId:str, content:str):
    db = init_db(host='lab404')
    sql_insert = "INSERT INTO message (UUID, GroupId, Content, IsChecked) VALUES (%s,%s,%s,0)"
    cursor = db.cursor()
    cursor.execute(sql_insert,(userId,groupId,content))
    db.commit()
    db.close()
def query_user_message_for_predict(userId:str,groupId:str):
    db=init_db(host='lab404')
    sql_query = "SELECT a.Content FROM message a WHERE UUID=%s AND GroupId=%s AND IsChecked=0"
    cursor = db.cursor()
    cursor.execute(sql_query,(userId,groupId))
    results = cursor.fetchall()
    db.commit()
    db.close()
    return results
def update_message_after_predict(userId:str,groupId:str):
    db=init_db(host='lab404')
    sql_update='UPDATE message SET IsChecked = 1 WHERE UUID=%s AND GroupId=%s AND IsChecked=0'
    cursor = db.cursor()
    cursor.execute(sql_update,(userId,groupId))
    db.commit()
    db.close()
def query_userId_list_in_group(groupId:str):
    db=init_db(host='lab404')
    print('groupId:'+groupId)
    sql_query='SELECT a.User_UUID FROM user_groups a WHERE a.Group_UUID = %s AND a.IsDeleted = 0'
    cursor = db.cursor()
    cursor.execute(sql_query,(groupId,))
    results = cursor.fetchall()
    db.commit()
    db.close()
    userId_list = [n[0] for n in results]
    print(userId_list)
    return userId_list
def query_title_tags(title:str):
    db=init_db(host='lab404')
    sql_query='SELECT tag FROM rumors a WHERE title = %s '
    cursor = db.cursor()
    cursor.execute(sql_query,(title,))
    results = cursor.fetchall()
    db.commit()
    db.close()
    userId_list = [n[0] for n in results]
    print(userId_list)
    return userId_list


