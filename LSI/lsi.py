#---Import相關資源
import numpy as np
import jieba.analyse
import jieba
# import codecs0
# import codecs

# see logging events
import logging
logging.basicConfig(format='%(asctime)s : %(levelname)s : %(message)s', level=logging.INFO)
import os
# from six import iteritems

# 可控制對於詞彙中的英文部分是否為case sensitive, 預設False
jieba.case_sensitive = True
import re
import csv
# from tqdm import tqdm, trange
from .configs import LSI_PATH
from .predict import TestLSI
#---Import相關資源

Alltitle=[]

def load_titles():
    '''Load titles from file'''

    global Alltitle
    with open(LSI_PATH['dataset_path'], newline='',encoding = 'utf-8-sig') as csvFile:
        rows = csv.DictReader(csvFile)
        for row in rows:
            Alltitle.append(row['title'])

load_titles()

def check_rumor(text: str):
    global Alltitle
    return TestLSI(text, Alltitle)