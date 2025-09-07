# import requests

# try:
#     # 访问 httpbin.org，它会返回请求的详情
#     response = requests.get("https://httpbin.org/ip", timeout=10)
#     print("成功访问到外网！")
#     print("返回数据:", response.json())
# except Exception as e:
#     print("请求失败，错误信息:")
#     print(e)

import os
from openai import OpenAI

# 设置 SOCKS5 代理，端口是 1083
os.environ["HTTP_PROXY"] = "socks5://127.0.0.1:1083"
os.environ["HTTPS_PROXY"] = "socks5://127.0.0.1:1083"

client = OpenAI(api_key="My key")

resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "用一句话解释什么是 Python。"}
    ],
    timeout=30
)

print(resp.choices[0].message.content)
