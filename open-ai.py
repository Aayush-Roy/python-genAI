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

# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv()

# freeai = OpenAI(
#     base_url="https://www.freeai.com/api/v1",
#     api_key=os.environ["FREEAI_API_KEY"],
# )

# reply = freeai.chat.completions.create(
#     model="auto/coding:free",
#     messages=[
#         {"role": "user", "content": "how to become FSD in 2027"}
#     ],
# )

# print(reply.choices[0].message.content)