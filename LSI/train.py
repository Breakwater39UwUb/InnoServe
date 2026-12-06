import jieba
import csv
import re
import os
from tqdm import tqdm, trange
from gensim import corpora, models, similarities
from .configs import LSI_PATH, LSI_CONFIGS

def readData(data_path: str):
    '''讀取訓練資料
    
    預設欄位格式:標題/文章連結/內文/Hashtags/話題領域label
    '''
    title=[]
    context=[]
    jieba.load_userdict(LSI_PATH['userDictPath'])

    # 開啟 CSV 檔案
    with open(data_path, newline='',encoding = 'utf-8-sig') as csvFile:

      # 3.轉成一個 dictionary, 讀取 CSV 檔內容，將每一列轉成字典
      rows = csv.DictReader(csvFile)

      # 迴圈輸出 指定欄位
      for row in rows:
            title.append(row['title'])
            context.append(row['content'])
    return title,context

def Training_jiebaAndStopword(context: str,
                              userdict_path: str = LSI_PATH['userdict_path'],
                              stopword_path: str = LSI_PATH['stopword_path'],
                              save_path: str = LSI_PATH['save_path']):
    '''Training用的Jieba斷詞及去除停用字
    '''

    #jieba斷詞
    for i in range(len(context)):
        re_msg = re.sub('[(%。，》／：…？/」▲※▼▲★●【｜】◎:&\'-.『』！!-〈〉‘’\n（）「；～＆ㄜ〰🔴🙂🤮🈶🤓🤧👏😯👆🌚😥😃🥴🌝😜😝😨🖐👌😁👼👻－👵👿📖🔆😮🌟🏭👎👈😳😇😣😁😖😩😫😙😞🤗🙂🤨🔔🤩😦🤮😇💡🙋🧐😁💜🤕😰👨🎉🎉👋💻🚀📢🐣🚩👀🔹🔸🔺🙇😟😬🐶🤯🤬🤪😍👧💁👊😱🔥🙂😣🤤🤫😥📌📍🐳😟😨😠👏😾🤫👉👇😑😆😂😄😱👿👌🙇🤵😟🧐～🙏👍💪🙄🙃😒👂😭😡🤦😢😅😀😭🌸😊🤔😊😏😔😐💥🐦💦😵😓😡💸🥺🤷🤦🤣🥳💩💢🤢👩🏻👩😧🔪😤💰😎😚🤭💝💞💓🥰💗💘🤝🍀🔻🎈🔎🙂👆🎓👣🗣🤳🙋🌀👥🙇)(a-zA-Z))]',"",context[i])
        seg_list = jieba.cut(re_msg)
        final_msg = " ".join(seg_list)
        msg5 = final_msg.strip().replace("  ", " ")
        msg3 = msg5.strip().replace("    ", " ")
        msg4 = msg3.strip().replace("  ", " ")
        msg6= msg4.strip().replace("  ", " ")
        context[i] = msg6
        
    #去除停用字
    #載入停用詞字典
    f = open(stopword_path,encoding = 'utf-8-sig')
    stoplist = f.readlines()
    f.close()

    for i in range(len(stoplist)):
        stoplist[i] = re.sub('\n',"",stoplist[i])
        
    for i in tqdm(range(len(context))):
        #開始消除停用字
        a = context[i].split(' ')
        del_context=[]
        for ak in range(len(a)):
            for j in range(len(stoplist)):
                if a[ak] == stoplist[j]:
                    del_context.append(stoplist[j])

        #print("去除單詞:")
        #print(del_context)

        for k in range(len(del_context)):
            try:
                a.remove(del_context[k])
            except:
                print("",end="")
                #print(del_context[k]+":已刪除")

        #去除相同單詞
        b = list(set(a))
        #恢復原本排列
        c = sorted(b,key=a.index)

        del_c=[]
        for l in range(len(c)):
            if len(c[l])<2:
                del_c.append(c[l])

        for n in range(len(del_c)):
            try:
                c.remove(del_c[n])
            except:
                print("",end="")

        #去除相同單詞
        b = list(set(c))
        #恢復原本排列
        c = sorted(b,key=c.index)

        current_msg=""
        for cs in range(len(c)):
            if cs!=len(c)-1:
                current_msg = current_msg + c[cs] + " "
            else:
                current_msg = current_msg + c[cs]
        ##
        context[i] = current_msg
        
        with open(save_path+'\\lyrics_cut_training.dataset', 'w+', newline='',encoding = 'utf-8-sig') as csvFile:
            # 建立 CSV 檔寫入器
            writer = csv.writer(csvFile)
            for i in range(len(context)):
                writer.writerow([context[i]])

def sequenceMMF(save_path: str = LSI_PATH['save_path']):
    '''建置序列化矩陣
    '''

    # 建立本次文檔的語料庫(字典)
    # 將文檔裡的詞袋給予編號
    dictionary = corpora.Dictionary(document.split() for document in open(save_path + "lyrics_cut_training.dataset",encoding="utf-8"))
    dictionary.compactify() #remove faps in id sequence after worfs that were removed
    dictionary.save(save_path + "lyrics_training.dict")


    #for word,index in dictionary.token2id.items(): 
        #print(word +" id:"+ str(index))

    stoplist = ''

    texts = [[word for word in document.split() if word not in stoplist]
             for document in open(save_path + "lyrics_cut_training.dataset",encoding="utf-8")]

    # 移除只出現一次的字詞
    from collections import defaultdict
    frequency = defaultdict(int)
    for text in texts:
        for token in text:
             frequency[token] += 1

    texts = [[token for token in text if frequency[token] > 1]
          for text in texts]

    dictionary.save(save_path + "lyrics_training.dict")
    # 將 corpus 序列化
    corpus = [dictionary.doc2bow(text) for text in texts]
    corpora.MmCorpus.serialize(save_path+"lyrics_training.mm", corpus) # Corpus in Matrix Market format 

def TrainingLSI(data_path: str,
                userdict_path: str = LSI_PATH['userdict_path'],
                stopword_path: str = LSI_PATH['stopword_path'],
                save_path: str = LSI_PATH['save_path'],
                topics: int = LSI_CONFIGS['topics']):
    '''建置LSI模型
    '''

    print('#--讀取訓練資料--#')
    title,context = readData(data_path)
    print('#--進行資料前處理--#')
    Training_jiebaAndStopword(context,userdict_path,stopword_path,save_path)
    print('#--建置序列化矩陣--#')
    sequenceMMF(save_path)
    
    print('建置LSI Mode中...')
    # 載入語料庫
    if (os.path.exists(save_path + "lyrics_training.dict")):
        dictionary = corpora.Dictionary.load(save_path + "lyrics_training.dict")
        corpus = corpora.MmCorpus(save_path+"lyrics_training.mm") # 將數據流的語料變為內容流的語料
        print("Used files generated from first tutorial")
    else:
        print("Please run first tutorial to generate data set")  
    
    # 創建 tfidf model
    tfidf = models.TfidfModel(corpus)
    # 轉為向量表示
    corpus_tfidf = tfidf[corpus]
    
    # 創建 LSI model
    lsi = models.LsiModel(corpus_tfidf, id2word=dictionary, num_topics=topics)
    corpus_lsi = lsi[corpus_tfidf] # LSI潛在語義索引
    lsi.save(save_path+'lyrics_training.lsi')
    corpora.MmCorpus.serialize(save_path+'lsi_corpus_training.mm', corpus_lsi)
    print("LSI topics:")
    lsi.print_topics(5)
    
    print('#--建置完畢，開始測試模型效果。--#')
    print('目前使用的主題數:'+str(topics))

    #for doc in corpus_lsi:
        #print(doc)

def trainingModelAgain(userdict_path: str = LSI_PATH['userdict_path'],
                       stopword_path: str = LSI_PATH['stopword_path'],
                       save_path: str = LSI_PATH['save_path'],
                       topics: int = LSI_CONFIGS['topics']):
    '''建置序列化矩陣
    
    若已資料前處理過，重新建立模型
    '''

    print('#--建置序列化矩陣--#')
    sequenceMMF(save_path)
    
    print('建置LSI Mode中...')
    # 載入語料庫
    if (os.path.exists(save_path + "lyrics_training.dict")):
        dictionary = corpora.Dictionary.load(save_path + "lyrics_training.dict")
        corpus = corpora.MmCorpus(save_path+"lyrics_training.mm") # 將數據流的語料變為內容流的語料
        print("Used files generated from first tutorial")
    else:
        print("Please run first tutorial to generate data set")  
    
    # 創建 tfidf model
    tfidf = models.TfidfModel(corpus)
    # 轉為向量表示
    corpus_tfidf = tfidf[corpus]
    
    # 創建 LSI model
    lsi = models.LsiModel(corpus_tfidf, id2word=dictionary, num_topics=topics)
    corpus_lsi = lsi[corpus_tfidf] # LSI潛在語義索引
    lsi.save(save_path+'lyrics_training.lsi')
    corpora.MmCorpus.serialize(save_path+'lsi_corpus_training.mm', corpus_lsi)
    print("LSI topics:")
    lsi.print_topics(5)
    
    print('#--建置完畢，開始測試模型效果。--#')
    print('目前使用的主題數:'+str(topics))

    #for doc in corpus_lsi:
        #print(doc)