from openai import OpenAI
from app.core.config import settings


client = None

if settings.OPENAI_API_KEY:
    client = OpenAI(
        api_key=settings.OPENAI_API_KEY
    )


class FAQAgent:

    @staticmethod
    async def chat(history):

        if client is None:
            return (
                "AI assistant is currently unavailable. "
                "Please try again later."
            )

        try:

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a professional electrician "
                            "customer support assistant."
                        )
                    }
                ] + history
            )

            return response.choices[0].message.content

        except Exception:

            return (
                "AI assistant is currently unavailable. "
                "Please try again later."
            )