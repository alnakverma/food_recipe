import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def classify_intent(query):
    prompt = f"""
Classify intent.

If user asks about:
- ingredients
- food
- cooking
- recipe

Return: RECIPE

Otherwise return: OTHER

Sentence: {query}
Return ONLY one word.
"""

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
        config={"temperature": 0}
    )

    if response and response.text:
        return response.text.strip()

    return "OTHER"
