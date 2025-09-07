import requests

API_KEY = "My key"
API_URL = "https://api.deepseek.com/v1/chat/completions"


# 尝试1：连接API，给出一句回复（完成）

# url = "https://api.deepseek.com/v1/chat/completions"
# headers = {
#     "Authorization": "Bearer sk-89209ade395f4fcc919ad5cfb52d4678",
#     "Content-Type": "application/json"
# }

# data = {
#     "model": "deepseek-chat",
#     "messages": [
#         {"role": "user", "content": "请介绍你自己"}
#     ]
# }

# resp = requests.post(url, headers=headers, json=data)


# # 检测
# print("Status code:", resp.status_code)
# print("Raw text:", resp.text)

# # 打印完整的 JSON 响应
# # print(resp.json())

# print(resp.json()["choices"][0]["message"]["content"])




# 尝试2：可追溯前后文的对话
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

while True:
    user_input = input("你: ")
    messages.append({"role": "user", "content": user_input})

    resp = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"model": "deepseek-chat", "messages": messages}
    )

    data = resp.json()
    reply = data["choices"][0]["message"]["content"]

    print("AI:", reply)

    # 把模型的回答也加进 messages，形成上下文
    messages.append({"role": "assistant", "content": reply})
