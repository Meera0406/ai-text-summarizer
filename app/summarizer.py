from google import genai

from app.config import GEMINI_API_KEY
from app.prompts import SUMMARY_PROMPT

client = genai.Client(api_key=GEMINI_API_KEY)


def summarize_text(text):
    try:
        prompt = SUMMARY_PROMPT.format(text=text)

        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )

        return response.text
    except Exception as e:
        return f"Error: {e}"