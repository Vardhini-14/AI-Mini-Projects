from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

question = input("Ask me something: ")

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=question
)

print(response.text)