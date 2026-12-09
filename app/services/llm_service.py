import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_answer(question: str, context: str):

    prompt = f"""
    You are an AI assistant that answers questions based on the
    provided document context.

    Instructions:
    1. Answer using only the provided context.
    2. Do not make up information.
    3. If the answer is not available in the context,
       clearly say that you don't know.
    4. Give clear and concise answers.

    Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text