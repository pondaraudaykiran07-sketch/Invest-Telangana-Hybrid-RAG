
import time
from google import genai
from google.genai.errors import ServerError
from src.config import GEMINI_API_KEY


class AnswerGenerator:

    def __init__(self):
        if not GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY is missing. Please add it to your .env file."
            )

        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate_answer(self, question, context):

        context_text = "\n\n".join([
            f"Source: {item['source']}, Page: {item['page']}\n{item['text']}"
            for item in context
        ])

        prompt = f"""
You are an AI assistant for Invest Telangana.

Answer the user's question using only the provided context.

If the answer is not available in the context,
clearly say that the information was not found
in the available documents.

CONTEXT:
{context_text}

QUESTION:
{question}

Provide a clear and simple answer.
Mention source and page when available.
"""

        # Retry Gemini when the server is temporarily busy
        for attempt in range(3):

            try:
                response = self.client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                return response.text

            except ServerError as error:

                if error.code != 503:
                    raise

                if attempt == 2:
                    return (
                        "Gemini server is currently busy. "
                        "Please try again after some time."
                    )

                wait_time = 2 ** (attempt + 1)
                time.sleep(wait_time)

            except Exception as error:
                return f"Something went wrong: {error}"
