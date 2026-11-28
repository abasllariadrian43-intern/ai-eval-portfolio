import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

MODEL = "gemini-3.8-flash" 

response = client.models.generate_content(
    model=MODEL,
    contents="Explain what a confusion matrix is in two sentences.",
)
print(response.text)
print(response.usage_metadata)