import os
from pathlib import Path 
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ API is not found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

class Ticket(BaseModel):
    name: str
    email: str
    issue: str

schema = Ticket.model_json_schema()
response_format = {
    "type": "json_object",
}

## system prompt
system_prompt = f'''
    Extract the personal information from the ticket strictly based on this schema and give me the output in json format.
    {schema}
'''

message_system = {
    "role": "system",
    "content": system_prompt
}

# user complain
complaint_text = """Hi, This is Jay Patel. I have purchased an iPhone, which is not working. 
I am from Gujarat. My email id is jrptl111299@gmail.com and phone no is 9898979796."""

prompt = f'''
This is a customer ticket. Please extract the personal information from this.
{complaint_text}
'''

message = {
    "role": "user",
    "content": prompt
}

messages = [message_system, message]

# LLM 
response = client.chat.completions.create(model=model,messages=messages, response_format= response_format)
answer = response.choices[0].message.content

## JSON to raw data
import json
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)