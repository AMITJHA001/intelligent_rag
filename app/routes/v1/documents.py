from fastapi import APIRouter
router = APIRouter("v1/documents", tags=["documents"])


@router.get("/get-data")
async def get_data():
        return { "message":"hii from v1" }