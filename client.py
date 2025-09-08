from openai import OpenAI
import os
#pip install openai
client = OpenAI(
    api_key = os.getenv("OPEN_API_KEY"))
completion = client.chat.completions.create(
    model = "gpt-3.5-turbo",
    messages = [
        {"role":"system","content":"you are a virtual assistant,skilled in explaining concepts and tasks like alexa and google cloud."},
        {"role":"user","content":"what is coding."}
            ]
)

print(completion.choices[0].message)