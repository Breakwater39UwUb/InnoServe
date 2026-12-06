import jieba
import csv
import re
import os
from tqdm import tqdm, trange
from gensim import corpora, models, similarities
from .configs import LSI_PATH, LSI_CONFIGS
from .train import sequenceMMF

def Test_jiebaAndStopword(test_word: str,
                          userdict_path: str = LSI_PATH['userdict_path'],
                          stopword_path: str = LSI_PATH['stopword_path'],
                          save_path: str = LSI_PATH['save_path']):
    '''Test用的Jieba斷詞及去除停用字
    '''

    msg = test_word
    re_msg = re.sub('[(%。，》／：…？/」▲※▼▲★●【｜】◎:&\'-.『』！!-〈〉‘’\n（）「；～＆ㄜ〰🔴🙂🤮🈶🤓🤧👏😯👆🌚😥😃🥴🌝😜😝😨🖐👌😁👼👻－👵👿📖🔆😮🌟🏭👎👈😳😇😣😁😖😩😫😙😞🤗🙂🤨🔔🤩😦🤮😇💡🙋🧐😁💜🤕😰👨🎉🎉👋💻🚀📢🐣🚩👀🔹🔸🔺🙇😟😬🐶🤯🤬🤪😍👧💁👊😱🔥🙂😣🤤🤫😥📌📍🐳😟😨😠👏😾🤫👉👇😑😆😂😄😱👿👌🙇🤵😟🧐～🙏👍💪🙄🙃😒👂😭😡🤦😢😅😀😭🌸😊🤔😊😏😔😐💥🐦💦😵😓😡💸🥺🤷🤦🤣🥳💩💢🤢👩🏻👩😧🔪😤💰😎😚🤭💝💞💓🥰💗💘🤝🍀🔻🎈🔎🙂👆🎓👣🗣🤳🙋🌀👥🙇)(a-zA-Z))]',"",msg)
    seg_list = jieba.cut(re_msg)
    final_msg = " ".join(seg_list)
    msg5 = final_msg.strip().replace("  ", " ")
    msg3 = msg5.strip().replace("    ", " ")
    msg4 = msg3.strip().replace("  ", " ")
    msg6= msg4.strip().replace("  ", " ")
    msg = msg6

    #載入停用詞字典
    f = open(stopword_path,encoding = 'utf-8-sig')
    stoplist = f.readlines()
    f.close()

    for i in range(len(stoplist)):
        stoplist[i] = re.sub('\n',"",stoplist[i])
    #stoplist

    #開始消除停用字
    a = msg.split(' ')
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
    msg = current_msg

    #print(msg)

    with open(save_path+'test.txt',mode="w",encoding="utf-8") as file:
        data = file.write(msg)
    file.close()

def TestLSI(test_word: str,
            Alltitle: list[str],
            userdict_path: str = LSI_PATH['userdict_path'],
            stopword_path: str = LSI_PATH['stopword_path'],
            save_path: str = LSI_PATH['save_path']) -> list[dict]:
    """
    This function is used to perform Latent Semantic Indexing (LSI) on a given test word and compare it with a list of titles.
    It loads a pre-trained LSI model, processes the test word using Jieba and stopwords, and calculates the similarity between the test word and the titles.
    The function returns a list of dictionaries, each containing the most similar title, its similarity score, and the full title.

    Parameters:
    - test_word (str): The word to be tested.
    - Alltitle (list[str]): A list of titles to compare with the test word.
    - userdict_path (str): The path to the user-defined dictionary for Jieba. Default is LSI_PATH['userdict_path'].
    - stopword_path (str): The path to the stopwords file. Default is LSI_PATH['stopword_path'].
    - save_path (str): The path to save the trained LSI model and other files. Default is LSI_PATH['save_path'].

    Returns:
    - result (list[dict]): A list of dictionaries, each containing the most similar title, its similarity score, and the full title.
    """
    result = []

    # 載入訓練好的模型
    lsi = models.LsiModel.load(save_path + 'lyrics_training.lsi')

    # 載入語料庫
    if (os.path.exists(save_path + "lyrics_training.dict")):
        dictionary = corpora.Dictionary.load(save_path + "lyrics_training.dict")
        corpus = corpora.MmCorpus(save_path+"lyrics_training.mm") # 將數據流的語料變為內容流的語料
        print("Used files generated from first tutorial")
    else:
        print("Please run first tutorial to generate data set")  

    # 基於tfidf-> lsi 的文本相似度分析
    Test_jiebaAndStopword(test_word,userdict_path,stopword_path,save_path)
    newdoc = open(save_path+'test.txt','r',encoding="utf-8")
    doc = newdoc.read()
    vec_bow = dictionary.doc2bow(doc.split()) # 把doc語料庫轉為一個一個詞包
    vec_lsi = lsi[vec_bow] # 用前面建好的 lsi 模型去計算測試文章
    # print('判斷文章:\n'+doc+"\n")
    #print(vec_lsi)

    # 建立索引
    index = similarities.MatrixSimilarity(lsi[corpus]) 
    index.save (save_path+"lyrics_training.index")

    # 計算相似度（前五名）
    sims = index[vec_lsi]
    sims = sorted(enumerate(sims), key=lambda item: -item[1])
    # print(sims[:5])
    #print(sims[0][0])

    lyrics = [];
    fp = open(save_path+"lyrics_cut_training.dataset",encoding="utf-8") # 斷詞後的歌詞
    #fp = open("lyrics/lyrics.dataset") # 看完整的歌詞
    for i, line in enumerate(fp):
        lyrics.append(line)
    fp.close()

    # 列前5高相似度文章出來
    # print('--------------測試模型效果--------------')
    i=0
    for lyric in sims[:5]:
        report = {
            '相似度': lyric[1],
            '標題': Alltitle[sims[i][0]],
            '相似文章': lyrics[lyric[0]]
        }
        result.append(report)
        # print("\n相似文章：",  lyrics[lyric[0]])
        # print("相似度：",  lyric[1])
        # print("名稱",Alltitle[sims[i][0]])
        i+=1
    return result


#尋找最佳topics
def BestSolution(test_word: str,
                 userdict_path: str = LSI_PATH['userdict_path'],
                 stopword_path: str = LSI_PATH['stopword_path'],
                 save_path: str = LSI_PATH['save_path']):
    
    sequenceMMF(save_path)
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

    # 基於tfidf-> lsi 的文本相似度分析
    Test_jiebaAndStopword(test_word,userdict_path,stopword_path,save_path)
    newdoc = open(save_path+'test.txt','r',encoding="utf-8")
    doc = newdoc.read()
    print('判斷文章:\n'+doc+"\n")
    
    topics=30
    for i in range(10):
        print('第'+str(i+1)+'次topic建置，目前使用主題數:'+str(topics))
        lsi = models.LsiModel(corpus_tfidf, id2word=dictionary, num_topics=topics)
        corpus_lsi = lsi[corpus_tfidf] # LSI潛在語義索引
        
        vec_bow = dictionary.doc2bow(doc.split()) # 把doc語料庫轉為一個一個詞包
        vec_lsi = lsi[vec_bow] # 用前面建好的 lsi 模型去計算測試文章
        #print('判斷文章:\n'+doc+"\n")
        #print(vec_lsi)

        # 建立索引
        index = similarities.MatrixSimilarity(lsi[corpus]) 
        #index.save (save_path+"lyrics_training.index")
        
        # 計算相似度（前五名）
        sims = index[vec_lsi]
        sims = sorted(enumerate(sims), key=lambda item: -item[1])
        print(sims[:5])
        #print(sims[:5][1][1])        

        lyrics = [];
        fp = open(save_path+"lyrics_cut_training.dataset",encoding="utf-8") # 斷詞後的歌詞
        #fp = open("lyrics/lyrics.dataset") # 看完整的歌詞
        for i, line in enumerate(fp):
            lyrics.append(line)
        fp.close()

        #列前2高相似度文章出來
        print('使用主題數:'+str(topics))
        for lyric in sims[:2]:
            print("\n相似文章：",  lyrics[lyric[0]])
            print("相似度：",  lyric[1])
            #lsi.save(save_path+'lyrics_training.lsi')
            #corpora.MmCorpus.serialize(save_path+'lsi_corpus_training.mm', corpus_lsi)

        #for doc in corpus_lsi:
            #print(doc)
            
        topics = topics+20
        print('----------------------------')