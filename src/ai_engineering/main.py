import os
from pathlib import Path 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ API is not found")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

# User Role
role = "user"
prompt = "I am founder of a fintech company. I am searching for a name for my company. could you suggest me a good name for my startup ?"
message = {
    "role": role,
    "content": prompt
}

## System Role
sys_message = {
    "role": "system",
    "content": "You are a brand manager who suggests name for my company. name should be in one word. suggest only one name"
}

messages = [sys_message, message]
# Temperature by default is 0 meaning safe. range is [0,2]
response = client.chat.completions.create(model=model, messages=messages, temperature=2)

answer = response.choices[0].message.content
print(answer)
