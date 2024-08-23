import torch
import pickle
from bert.core import to_bert_ids, use_model
def bert_predict(content):
    torch.cuda.empty_cache()
    pkl_file = open('trained_model/data_features.pkl','rb')
    data_features = pickle.load(pkl_file)
    answer_dic = data_features['answer_dic']
# BERT
    model_setting = {
        "model_name":"bert", 
        "config_file_path":"trained_model/config.json", 
        "model_file_path":"trained_model", 
        "vocab_file_path":"bert-base-chinese-vocab.txt",
        "num_labels":2  # 分幾類 
    }    
    model, tokenizer = use_model(**model_setting)
    model.eval()
    bert_ids = to_bert_ids(tokenizer,content)
    input_ids = torch.LongTensor(bert_ids).unsqueeze(0)

    outputs = model(input_ids)
    predicts = outputs[:2]
    predicts = predicts[0]
    max_val = torch.max(predicts)
    label = (predicts == max_val).nonzero().numpy()[0][1]
    ans_label = answer_dic.to_text(label)
    
    print(ans_label)
    return ans_label
if __name__ == "__main__":
    # bert_predict('最近是否有筆錢不知道如何運用?交給你的投顧經理人，幫你找尋合適的飆股，不怕瞬間虧損只怕一夜致富!')
    bert_predict('你有什麼好的情境嗎?')
    #bert_predict('最新消息！剛剛傳出烏軍發動報復攻擊，可能以多管火箭猛烈攻擊別爾江斯克一座有大量俄軍人員駐紮的機場。俄軍可能傷亡慘重?')

