import requests
import random
import json
import sys

# Ensure UTF-8 output in case of special characters
sys.stdout.reconfigure(encoding='utf-8')

BASE_URL = "https://api.deepseek.com"
API_KEY = "My key"  
API_URL = "https://api.deepseek.com/v1/chat/completions"


def ask_model(messages):
    """
    Send messages to the DeepSeek API and return model's reply.
    """
    try:
        resp = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={"model": "deepseek-chat", "messages": messages},
            timeout=30
        )

        resp.encoding = "utf-8"  # force utf-8 decoding

        if resp.status_code != 200:
            print(f"⚠️ Request failed, Status code: {resp.status_code}")
            print("Raw response:", resp.text)
            return None

        data = resp.json()
        if "choices" not in data:
            print("⚠️ Model returned unexpected response:", data)
            return None

        return data["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        print("⚠️ Request error:", e)
        return None
    except Exception as e:
        print("⚠️ Other error:", e)
        return None


def lookup_word(word):
    """
    Word lookup function:
    - The model must output strict JSON
    - JSON includes word, part_of_speech, meaning, examples
    - Printed in English only
    """
    system_prompt = """You are a strict dictionary assistant.
When the user enters an English word, return a JSON object in the following format:
{
  "word": "...",
  "part_of_speech": "...",
  "meaning": "Chinese meaning",
  "examples": ["...", "..."]
}
Do not output anything else."""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": word}
    ]
    result = ask_model(messages)

    try:
        data = json.loads(result)
        print("\n查询结果:")
        print(f"单词: {data['word']}")
        print(f"词性: {data['part_of_speech']}")
        print(f"翻译: {data['meaning']}")
        print("例句:")
        for i, ex in enumerate(data["examples"], 1):
            print(f"  {i}. {ex}")
        print()
    except json.JSONDecodeError:
        print("⚠️ Model returned invalid JSON:", result)


def get_word_list(level, count):
    """
    Generate a word list with given level and count.
    Each word item includes:
    - word
    - meaning (English definition)
    - example (sentence)
    """
    system_prompt = """You are an English vocabulary assistant.
The user will specify a level (daily, exam, academic) and a number of words.
Return a strict JSON array with objects in the following format:
{
  "word": "...",
  "meaning": "English definition",
  "example": "An English example sentence"
}
Do not output anything else.
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Generate {count} {level} English words."}
    ]

    content = ask_model(messages)
    return json.loads(content)


def quiz(words):
    """
    Quiz mode:
    - Randomly show definition
    - User types the correct word
    - If wrong, show the correct answer and keep the word in pending list
    - Continue until all words are answered correctly at least once
    """
    pending = set(range(len(words)))
    while pending:
        idx = random.choice(list(pending))
        item = words[idx]
        answer = input(f"👉 请输入对应的单词: {item['meaning']}  > ")
        if answer.strip().lower() == item["word"].lower():
            print("✅ 正确！例句:", item["example"])
            pending.remove(idx)
        else:
            print(f"❌ 错误！正确答案: {item['word']}. 例句: {item['example']}")
    print("🎉 恭喜你，完成背诵！")


def main():
    """
    Main program:
    - Option 1: Lookup a word
    - Option 2: Practice vocabulary
    - q: quit
    """
    while True:
        choice = input("选择功能: 1=查找英文单词, 2=词汇背诵练习, q=退出: ")
        if choice == "1":
            word = input("输入要查询意思的单词: ")
            lookup_word(word)
        elif choice == "2":
            level = input("输入难度 (日常 / 应试 / 学术): ")
            count = int(input("输入计划背诵数量: "))
            words = get_word_list(level, count)
            print("现在开始小测!")
            quiz(words)
        elif choice == "q":
            break


if __name__ == "__main__":
    main()
