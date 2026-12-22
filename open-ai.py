import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.chat.completion.create(
    model="auto/coding:free",
    messages:[
        {"role":"user","content":"You are good boy"}
        ] 
)

print(response.choices[0].message.content)