import torch
import pickle
from my_packs.core import to_bert_ids, use_model
from typing import Literal
from mypath import BERT_PD_CONF

# Load models, tokenizers, and data features globally
# model_setting_sc = {
#     "model_name":"bert", 
#     "config_file_path":"./my_packs/bert/trained_model/config.json",
#     "model_file_path":"./my_packs/bert/trained_model/model.safetensors",
#     "vocab_file_path":"./my_packs/bert/bert-base-chinese-vocab.txt",
#     "num_labels":2  # 分幾類 
# }
# '''Model settings for scam conversation predictions'''

model_setting_pd = {
    "model_name": "bert", 
    "config_file_path": BERT_PD_CONF['config_file_path'],
    "model_file_path": BERT_PD_CONF['model_file_path'],
    "vocab_file_path": BERT_PD_CONF['vocab_file_path'],
    "num_labels": 2
}
'''Model configuration for personal data predictions'''

# with open('./my_packs/bert/trained_model/data_features.pkl', 'rb') as pkl_file1:
#     data_features_sc = pickle.load(pkl_file1)
# answer_dic_sc = data_features_sc['answer_dic']

with open(BERT_PD_CONF['data_features'], 'rb') as pkl_file2:
    data_features_pd = pickle.load(pkl_file2)
answer_dic_pd = data_features_pd['answer_dic']

# model_sc, tokenizer_sc = use_model(**model_setting_sc)
# '''Model object of scam model'''
model_pd, tokenizer_pd = use_model(**model_setting_pd)
'''Model object of personal data model'''

def bert_predict(content: str,
                 type: Literal['model_sc', 'model_pd']):
    '''BERT prediction with 2 models.
    model_sc predicts scam conversation, model_pd predicts personal data.
    
    Parameters
    content: String to be predicted.
    type: Name of model to use for prediction. 'model_sc' or 'model_pd'.

    Returns
    result: Boolean of predicted result from the models.
    '''

    torch.cuda.empty_cache()
    if type =='model_sc':
        model_sc.eval()
        bert_ids_sc = to_bert_ids(tokenizer_sc, content)
        input_ids_sc = torch.LongTensor(bert_ids_sc).unsqueeze(0)
        outputs = model_sc(input_ids_sc)
        predicts = outputs[:2]
        predicts = predicts[0]
        max_val = torch.max(predicts)
        label = (predicts == max_val).nonzero().numpy()[0][1]
        result = bool(int(answer_dic_sc.to_text(label)))
        # result = answer_dic_sc.to_text(label)
    elif type == 'model_pd':
        model_pd.eval()
        bert_ids_pd = to_bert_ids(tokenizer_pd, content)
        input_ids_pd = torch.LongTensor(bert_ids_pd).unsqueeze(0)
        outputs = model_pd(input_ids_pd)
        predicts = outputs[:2]
        predicts = predicts[0]
        max_val = torch.max(predicts)
        label = (predicts == max_val).nonzero().numpy()[0][1]
        result = bool(int(answer_dic_pd.to_text(label)))
        # result = answer_dic_pd.to_text(label)

    # print(results)
    return result

if __name__ == "__main__":
    # bert_predict('最近是否有筆錢不知道如何運用?交給你的投顧經理人，幫你找尋合適的飆股，不怕瞬間虧損只怕一夜致富!')
    bert_predict('你有什麼好的情境嗎?')
    #bert_predict('最新消息！剛剛傳出烏軍發動報復攻擊，可能以多管火箭猛烈攻擊別爾江斯克一座有大量俄軍人員駐紮的機場。俄軍可能傷亡慘重?')

