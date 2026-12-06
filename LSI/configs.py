import os

DATASET_FILENAME = 'rumors.csv'
USERDICT_FILENAME = 'userDict.txt'
STOPWORD_FILENAME = 'stopword.txt'

MODULE_PATH = os.path.dirname(os.path.abspath(__file__))
'''ex: `d:\\Programming_Projects\\InnoServe\\LSI`'''
DATA_DIR = os.sep.join([MODULE_PATH, 'LSA_Data'])
'''ex: `d:\\Programming_Projects\\InnoServe\\LSI\\LSA_Data`'''


LSI_PATH = {
    'userdict_path': os.sep.join([DATA_DIR, USERDICT_FILENAME]), # 自定義的斷詞字典路徑
    'dataset_path': os.sep.join([DATA_DIR, DATASET_FILENAME]),
    'stopword_path': os.sep.join([DATA_DIR, STOPWORD_FILENAME]), # 停用字字典路徑
    'save_path': os.sep.join([MODULE_PATH, 'Model', '']),           # 模型存放路徑
}

LSI_CONFIGS = {
    'topics': 30 # 設定降維的主題數
}

def show_configs():
    print(f'MODULE_PATH: {MODULE_PATH}')
    print(f'DATA_DIR   : {DATA_DIR}')
    print()
    
    print('LSI_PATH')
    for key, value in LSI_PATH.items():
        print(f"{key}: {value}")
    print()
    
    print('LSI_CONFIGS')
    for key, value in LSI_CONFIGS.items():
        print(f"{key}: {value}")
    print()