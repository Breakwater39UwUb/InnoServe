import os

CHANNEL_SECRET = 'b8a161f2db524e867034989cbf92e35c'
'''Can be found at [Top>GrouPBot>GrouPBot>Messaging API](https://developers.line.biz/console/channel/2005093080)
'''
CHANNEL_ACCESS_TOKEN = 'CoLsLXxZr3/yaOBgHX9v5ZsNf/0iyTtxEVz7A4dGwu0a6sKUEd06wVPzQnf9LEu9bm/oZonR3fdlHhnN6esO9OwTExzD4K6t+DGhlSHuRFLBw1IZkvkFeVkDW3INh4R13JRhc44d4zgEoQpXpMyjdgdB04t89/1O/w1cDnyilFU='
'''Can be found at [Top>GrouPBot>GrouPBot>Messaging API](https://developers.line.biz/console/channel/2005093080/messaging-api)
'''
WEBHOOK_URL = 'https://0e35-114-35-60-207.ngrok-free.app/callback'
'''Can be found at [Top>GrouPBot>GrouPBot>Messaging API](https://developers.line.biz/console/channel/2005093080/messaging-api)

Changes everytime by ngrok startup.
'''

MODEL_SCAM_FILENAME = 'model.safetensors'
MODEL_SCAM_CONF_FILENAME = 'config.json'
MODEL_SCAM_VOCAB_FILENAME = 'bert-base-chinese-vocab.txt'
MODEL_SCAM_DATA_FILENAME = 'data_features.pkl'

MODEL_PD_FILENAME = 'model_pd.safetensors'
MODEL_PD_CONF_FILENAME = 'config_pd.json'
MODEL_PD_VOCAB_FILENAME = 'bert-base-chinese-vocab.txt'
MODEL_PD_DATA_FILENAME = 'data_features_pd.pkl'

MODULE_PATH = os.path.dirname(os.path.abspath(__file__))
'''ex: `d:\\Programming_Projects\\InnoServe\\my_packs`'''
BERT_DIR = os.sep.join([MODULE_PATH, 'my_packs', 'bert'])
'''ex: `d:\\Programming_Projects\\InnoServe\\my_packs\\bert`'''
BERT_MODEL_DIR = os.sep.join([BERT_DIR, 'trained_model'])
'''ex: `d:\\Programming_Projects\\InnoServe\\my_packs\\bert\\trained_model`'''


BERT_SCAM_CONF = {
    'config_file_path': os.sep.join([BERT_MODEL_DIR, MODEL_SCAM_CONF_FILENAME]),
    'model_file_path': os.sep.join([BERT_MODEL_DIR, MODEL_SCAM_FILENAME]),
    'vocab_file_path': os.sep.join([BERT_DIR, MODEL_SCAM_VOCAB_FILENAME]),
    'data_features': os.sep.join([BERT_MODEL_DIR, MODEL_SCAM_DATA_FILENAME]),
    'num_labels': 2
}

BERT_PD_CONF = {
    'config_file_path': os.sep.join([BERT_MODEL_DIR, MODEL_PD_CONF_FILENAME]),
    'model_file_path': os.sep.join([BERT_MODEL_DIR, MODEL_PD_FILENAME]),
    'vocab_file_path': os.sep.join([BERT_DIR, MODEL_PD_VOCAB_FILENAME]),
    'data_features': os.sep.join([BERT_MODEL_DIR, MODEL_PD_DATA_FILENAME]),
    'num_labels': 2
}

# LSI_CONFIGS = {
#     'topics': 30 # 設定降維的主題數
# }

def show_configs():
    print(f'MODULE_PATH: {MODULE_PATH}')
    print(f'DATA_DIR   : {BERT_DIR}')
    print()
    
    print('BERT_SCAM_CONF')
    for key, value in BERT_SCAM_CONF.items():
        print(f"{key}: {value}")
    print()
    
    print('BERT_PD_CONF')
    for key, value in BERT_PD_CONF.items():
        print(f"{key}: {value}")
    print()