from gensim import corpora
import jieba
import pickle
import os
import re

# 首先将文本处理生成dictionary和corpus。
# dictionary是词典，包含词以及词在词典中对应的位置。
# corpus将文本存贮成(词在词典中位置，词频)这种形式，每个文本为一行。

dict_zh_tw = os.path.join('lsa', 'data', 'dict.txt.big')
stopword_path = os.path.join('lsa', 'data', 'lsa_stopword.txt')

#jieba斷詞
jieba.load_userdict(dict_zh_tw)

def gen_dict_corpus(raw_documents):
    jieba.load_userdict(dict_zh_tw)

    # 分词处理
    # corpora_documents = [list(jieba.cut(item_text)) for item_text in raw_documents]
    corpora_documents = [list(cut_text(item_text)) for item_text in raw_documents]

    # 词典，以(词，词频)方式存储
    dictionary = corpora.Dictionary(corpora_documents)

    # 词库，以(id，词频)方式存储
    corpus = [dictionary.doc2bow(text) for text in corpora_documents]

    return dictionary, corpus


def dump_data(raw_docs, dictionary_path, corpus_path):

    if raw_docs:

        dictionary, corpus = gen_dict_corpus(raw_docs)

        with open(dictionary_path, 'wb') as f1:
            pickle.dump(dictionary, f1)

        with open(corpus_path, 'wb') as f2:
            pickle.dump(corpus, f2)


def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        data = f.readlines()
    return data


def write_file(content, file_path):
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(content)

#Training用的Jieba斷詞及去除停用字
def cut_text(test_word: str,
             stopword_path: str = stopword_path):
    '''Using text cut method from senior'''

    # re_ = re.compile('[(%。，》／：…？/」▲※▼▲★●【｜】◎:&\'-.『』「」！!-〈〉‘’\n（）「；～＆ㄜ〰🔴🙂🤮🈶🤓🤧👏😯👆🌚😥😃🥴🌝😜😝😨🖐👌😁👼👻－👵👿📖🔆😮🌟🏭👎👈😳😇😣😁😖😩😫😙😞🤗🙂🤨🔔🤩😦🤮😇💡🙋🧐😁💜🤕😰👨🎉🎉👋💻🚀📢🐣🚩👀🔹🔸🔺🙇😟😬🐶🤯🤬🤪😍👧💁👊😱🔥🙂😣🤤🤫😥📌📍🐳😟😨😠👏😾🤫👉👇😑😆😂😄😱👿👌🙇🤵😟🧐～🙏👍💪🙄🙃😒👂😭😡🤦😢😅😀😭🌸😊🤔😊😏😔😐💥🐦💦😵😓😡💸🥺🤷🤦🤣🥳💩💢🤢👩🏻👩😧🔪😤💰😎😚🤭💝💞💓🥰💗💘🤝🍀🔻🎈🔎🙂👆🎓👣🗣🤳🙋🌀👥🙇)(a-zA-Z))]')
    re_ = re.compile('[!-~]')
    a = []
    msg = test_word

    re_msg = re_.sub("", msg)
    seg_list = jieba.cut(re_msg)
    final_msg = " ".join(seg_list)
    msg5 = final_msg.strip().replace("  ", " ")
    msg3 = msg5.strip().replace("    ", " ")
    msg4 = msg3.strip().replace("  ", " ")
    msg6= msg4.strip().replace("  ", " ")
    msg = msg6

    #去除停用字
    #載入停用詞字典
    f = open(stopword_path,encoding = 'utf-8')
    stoplist = f.readlines()
    f.close()

    for i in range(len(stoplist)):
        stoplist[i] = re.sub('\n',"",stoplist[i])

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

    # Remove single character stop words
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

    msg = current_msg

    return msg.split()