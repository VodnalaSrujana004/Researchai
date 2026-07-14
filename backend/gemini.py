import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL = "models/gemini-3.5-flash"

print("Using model:", MODEL)

def ask_gemini(prompt: str):
    print("Generating with:", MODEL)

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
    )

    return response.text