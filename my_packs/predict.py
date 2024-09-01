import torch
import pickle
from typing import Literal
model_setting_sc = {
    "model_name":"bert", 
    "config_file_path":"bert/trained_model/config.json", 
    "model_file_path":"bert/trained_model/model.safetensors", 
    "vocab_file_path":"bert/bert-base-chinese-vocab.txt",
    "num_labels":2  # 分幾類 
}
'''Model settings for scam conversation predictions'''
with open('trained_model/data_features.pkl', 'rb') as pkl_file1:
    data_features_sc = pickle.load(pkl_file1)
answer_dic_sc = data_features_sc['answer_dic']


model_sc, tokenizer_sc = use_model(**model_setting_sc)
'''Model object of scam model'''

def bert_predict(content: str):
    '''BERT prediction with 2 models.
    model_sc predicts scam conversation, model_pd predicts personal data.
    
    Parameters
    content: String to be predicted.
    type: Name of model to use for prediction. 'model_sc' or 'model_pd'.

    Returns
    result: Boolean of predicted result from the models.
    '''

    torch.cuda.empty_cache()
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

    #print(result)
    return result

if __name__ == "__main__":
    # bert_predict('最近是否有筆錢不知道如何運用?交給你的投顧經理人，幫你找尋合適的飆股，不怕瞬間虧損只怕一夜致富!')
    bert_predict('你有什麼好的情境嗎?')
    #bert_predict('最新消息！剛剛傳出烏軍發動報復攻擊，可能以多管火箭猛烈攻擊別爾江斯克一座有大量俄軍人員駐紮的機場。俄軍可能傷亡慘重?')

