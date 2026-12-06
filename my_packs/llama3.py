import ollama
def get_llama3_response(prompt:str):
    response=ollama.chat(model='llama3.1', messages = [
        {
            'role':'user',
            'content':prompt,
        },
    ])
    print(response['message']['content'])
    return(response['message']['content'])
if __name__ == "__main__":
    get_llama3_response('你好嗎')