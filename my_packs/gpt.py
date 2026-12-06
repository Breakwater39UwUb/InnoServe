import openai 
api_key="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"
def get_gpt_response(prompt:str):

    # client = OpenAI(api_key = api_key)
    # completion = client.chat.completions.create(
    #     messages=[
    #         {
    #             "role": "user",
    #             "content": prompt,
    #         }
    #     ],
    #     # model="gpt-4o-mini",
    #     model = 'tts-1'
    # )
    # print(completion.choices[0].message.content)
    openai.api_key = api_key

    # 调用 GPT-4 模型生成文本
    response = openai.Completion.create(
        model="davinci-002",
        prompt="你好，世界！",
        max_tokens=50
    )

    # 打印生成的文本
    print(response.choices[0].text.strip())
if __name__ == "__main__":
    get_gpt_response('請問你是gpt4?')