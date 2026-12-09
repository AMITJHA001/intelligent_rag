import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from app.services.vector_service import search_similar_chunk

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing from environment variables")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-embedding-001"


def embed_chunks(chunks: list, batch_size: int = 32):

    embedded_chunks = []

    for i in range(0, len(chunks), batch_size):

        batch = chunks[i:i + batch_size]

        texts = [
            chunk["content"]
            for chunk in batch
        ]

        response = client.models.embed_content(
            model=MODEL_NAME,
            contents=texts,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT",
                title=batch[0]["document_id"]
            )
        )

        if len(response.embeddings) != len(batch):
            raise RuntimeError("Embedding count does not match chunk count")

        for chunk, embedding in zip(batch, response.embeddings):

            embedded_chunks.append({
                **chunk,
                "embedding": embedding.values
            })

    return embedded_chunks


def embed_query(query:str):

    response = client.models.embed_content(
        model=MODEL_NAME,
        contents=query,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
        )
    )

    search_result = search_similar_chunk(response.embeddings[0].values)


    return search_result





