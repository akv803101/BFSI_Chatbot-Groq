import os
from dotenv import load_dotenv
from groq import Groq

# load_dotenv() reads your .env file and loads GROQ_API_KEY into environment
load_dotenv()

# os.environ.get() reads the key from the environment (loaded from .env above)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Single test message — no memory needed for a one-shot test
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "What is KYC in banking? One sentence."}]
)

print(response.choices[0].message.content)