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

prompt1 = "Hi!"
prompt2 = "Explain me Stock Marketing under 100 words"
prompt3 = "Write an essay on cow"

prompts = [prompt1, prompt2, prompt3]

for p in prompts:
    message = {
        "role": "user",
        "content": p
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=500)
    usage = response.usage
    
    print("Usage : ")
    print("Prompt Token : ", usage.prompt_tokens)
    print("Completion Token : ", usage.completion_tokens)
    print("Total Token : ", usage.total_tokens)
    print("Finish Reason : ", response.choices[0].finish_reason)
    print("- - - - - - - - ")