from pathlib import Path

from qdrant_client import QdrantClient, models


BASE_DIR = Path(__file__).resolve().parents[2]

QDRANT_PATH = BASE_DIR/"qdraint_data"


COLLECTION_NAME = "document_cunks"
VECTOR_SIZE = 3072

client = QdrantClient(
    path=str(QDRANT_PATH)
)

def create_collection():

    if client.collection_exists(COLLECTION_NAME):
        return "Collection already exists"


    client.create_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=models.VectorParams(
        size=VECTOR_SIZE,
        distance=models.Distance.COSINE
    )
)

    return "Collection created successfully"


def store_chunks(chunks: list):

    if not chunks:
        return 0

    create_collection()

    points = []

    for chunk in chunks:

        point = models.PointStruct(
            id=chunk["chunk_id"],

            vector=chunk["embedding"],

            payload={
                "chunk_id": chunk["chunk_id"],
                "document_id": chunk["document_id"],
                "chunk_index": chunk["chunk_index"],
                "page_numbers": chunk["page_numbers"],
                "content": chunk["content"]
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )

    return len(points)



def search_similar_chunk(query_embedding:list, limit:int=5):


    results = client.query_points(
    collection_name=COLLECTION_NAME,
    query=query_embedding,
    limit=limit,
    with_payload=True
)


    matched_chunks = []

    for point in results.points:
        payload = point.payload or {}

        matched_chunks.append({
            "id": point.id,
            "score": point.score,
            "content": payload.get("content"),
            "document_id": payload.get("document_id"),
            "chunk_index": payload.get("chunk_index"),
            "page_numbers": payload.get("page_numbers")
        })

    return matched_chunks




def get_document_chunks(document_id:str):
    results = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="document_id",
                    match=models.MatchValue(value=document_id)
                )
            ]
        ),
        limit=100,
        with_payload=True,
        with_vectors=False
    )

    points, next_offset = results

    chunks = []

    for point in points:
        payload = point.payload or {}

        chunks.append({
            "id": point.id,
            "document_id": payload.get("document_id"),
            "chunk_index": payload.get("chunk_index"),
            "content": payload.get("content"),
            "page_numbers": payload.get("page_numbers")
        })

    return sorted(chunks, key=lambda x: x["chunk_index"] or 0)


def delete_document(document_id):
    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.Filter(
            must=[
                models.FieldCondition(
                    key="document_id",
                    match=models.MatchValue(value=document_id)
                )
            ]
        ),
        wait=True
    )

    return {"message": "Document chunks deleted successfully"}