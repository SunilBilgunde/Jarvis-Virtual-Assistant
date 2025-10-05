from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("openai_api")

client = OpenAI(
    api_key=api_key,
)

completion = client.chat.completions.create(
    model = "gpt-5",
    messages=[
        {"role": "system","content" : "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud"},
        {"role": "user", "content": "what is coding"}
    ]
)

print(completion.choices[0].message.content)


