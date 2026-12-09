from app.services.embedding_service import embed_query
from app.services.llm_service import generate_answer


def ask_question(question:str):
    content =""
    retrived_chunks = embed_query(question)

    for retrived_chunk in retrived_chunks:
        content += retrived_chunk["content"].strip()+ "\n\n"

    answer = generate_answer(
        question=question,
        context=content
    )
    return {"question":question,"answer":answer}
