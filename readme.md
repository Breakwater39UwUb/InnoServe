# Inno Serve repository

## Database for training data

Dataset is store in MySQL database which character set is utf8mb4, collate utf8mb4_bin.

## Line group chatbot

Instructments followed by [this tutorial][Line_bot_tutorial]

## Chinese text LSA

Using Gensim to perform LSI in Chinese.

Required packages

```python
Python >= 3.6
NumPy >= 1.11.3
SciPy >= 0.18.1, <= 1.10.1
Six >= 1.5.0
smart_open >= 1.2.1
gensim <= 4.3.2
jieba <= 0.42.1
ollama
```

## Reference

- [Data source](./Data/data_source.md)
- [LSA source was forked from JunfengDuan](https://github.com/JunfengDuan/text-similarity/tree/master)

[Line_bot_tutorial]: <https://lawrencechuang760223.medium.com/line-bot-%E8%81%8A%E5%A4%A9%E6%A9%9F%E5%99%A8%E4%BA%BA-ch3-%E4%BD%BF%E7%94%A8-python-%E6%89%93%E9%80%A0%E7%AC%AC%E4%B8%80%E5%80%8B-line-%E8%81%8A%E5%A4%A9%E6%A9%9F%E5%99%A8%E4%BA%BA-f8c9f250e578>

## ollama using docker

building service command with cpu
'docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama' 

building service command with gpu

'docker run -d --gpus=all -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama'

run llama3.1 service
'docker exec -it ollama ollama run llama3.1'

teaching source:https://medium.com/@simon3458/ollama-llm-model-as-a-service-introduction-d849fb6d9ced

