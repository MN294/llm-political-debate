import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]

for model in MODELS:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Say hello in one sentence."}],
    )
    print(f"{model}: {response.choices[0].message.content}")