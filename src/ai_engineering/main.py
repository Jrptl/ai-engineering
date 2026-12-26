import os
from pathlib import Path 
from dotenv import load_dotenv
from groq import Groq
import re
from time import sleep
from pydantic import BaseModel, Field, ConfigDict

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ API is not found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

prompt = "Give me the whole schedule of mens t20 world cup with each match breakdown"
message={
    "role" : "user",
    "content" : prompt
}
messages = [message]

stream=client.chat.completions.create(model=model, messages=messages,stream=True)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
       print(content, end="", flush=True)