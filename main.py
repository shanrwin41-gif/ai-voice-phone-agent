# main.py — 文字版先跑通整条链路，电话接入（Twilio）是下一步
# 用法（以后有电脑时）：pip install -r requirements.txt
# 复制 .env.example 为 .env，填入真实 Key 后运行：python main.py
import os
import requests

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "把在 ElevenLabs 选好的 voice_id 粘这里")

with open("prompts/system_prompt.md", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read().strip()

def chat_with_gpt(user_text: str) -> str:
    resp = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
        json={
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text},
            ],
        },
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]

def text_to_speech(text: str, output_path: str = "reply.mp3") -> str:
    resp = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}",
        headers={"xi-api-key": ELEVENLABS_API_KEY, "Content-Type": "application/json"},
        json={"text": text, "model_id": "eleven_multilingual_v2"},
        timeout=30,
    )
    resp.raise_for_status()
    with open(output_path, "wb") as f:
        f.write(resp.content)
    return output_path

if __name__ == "__main__":
    print("输入一句话测试（输入 q 退出）：")
    while True:
        user_text = input("你：").strip()
        if user_text.lower() in {"q", "quit", "退出"}:
            break
        reply = chat_with_gpt(user_text)
        print("AI：", reply)
        path = text_to_speech(reply)
        print("语音已存为：", path)