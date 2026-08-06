from openai import OpenAI

from app.core.settings import settings


client = OpenAI(
    api_key=settings.OPENROUTER_API_KEY,
    base_url=settings.OPENROUTER_BASE_URL,
)


def generate_response(messages: list) -> str:
    """
    Generate an AI response from the complete conversation history.
    """

    response = client.chat.completions.create(
        model=settings.MODEL,
        messages=messages,
        temperature=0,
    )

    return response.choices[0].message.content