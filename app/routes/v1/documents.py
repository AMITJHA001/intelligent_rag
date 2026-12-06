from fastapi import APIRouter
router = APIRouter(
        prefix="/documents", 
        tags=["Documents"]
)


@router.get("/")
async def get_documents():
    return {
        "message": "Fetching documents from v1"
    }


@router.get("/{document_id}")
async def get_document(document_id: int):
    return {
        "message": "Fetching document",
        "version": "v1",
        "document_id": document_id
    }