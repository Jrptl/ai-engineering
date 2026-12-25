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

class UserFeatScore(BaseModel):
    model_config = ConfigDict(extra="forbid")
    score: int
    selected: bool
    verdict: str

JD="""
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""
RESUME="""
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""

def ask_llm(system_prompt, user_prompt, response_format = None):
    sys_msg={
        "role": "system",
        "content": system_prompt
    }
    user_msg={
        "role": "user",
        "content": user_prompt
    }
    messages=[sys_msg, user_msg]
    resposne = None
    if response_format is None:
        resposne=client.chat.completions.create(model=model, messages=messages)
    else:
        resposne=client.chat.completions.create(model=model, messages=messages,response_format=response_format)
    answer=resposne.choices[0].message.content
    return answer


def step1_res_extract(RESUME):
    print("STEP 1")
    system_prompt="""
    You are a professional HR assistant. Extract the skills from the candidates resume provided.
    Only return the skills no other information. Do not invent any skillsby yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt=f"""
    Extract the skills from this resume
    {RESUME}
    """
    return ask_llm(system_prompt, user_prompt)

def step2_JD_extract(JD):
    print("step2")
    system_prompt="""
    You are a professional HR assistant. Extract the skills from the Job description  provided.
    Only return the skills no other information. Do not invent any skills by yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt=f"""
    Extract the skills from this JD
    {JD}
    """
    return ask_llm(system_prompt, user_prompt)

def step3_match(candidate,jd, response_format):
    print("step3")
    system_prompt=f"""
    You are a professional HR assistant. compare the skills of candidate and the skills required in the JD and produce a final score between
    1 and 100. also produce a short verdict whther the candidate is a good fit for the role.
    """
    user_prompt=f"""
    Compare and matc h the skills
    JD:
    {jd}
    Candidate:
    {candidate}
    """
    return ask_llm(system_prompt, user_prompt, response_format)

candidate=step1_res_extract(RESUME)
print(candidate)
sleep(2)
jd=step2_JD_extract(JD)
print(jd)
sleep(2)
response_format = {
    "type": "json_schema",
    "json_schema": {
        "name": "user_feat_score",
        "strict": True,
        "schema": UserFeatScore.model_json_schema()
    }
}
result=step3_match(candidate,jd, response_format)

import json

data = json.loads(result)
print(data['score'])
print(data['selected'])
print(data['verdict'])