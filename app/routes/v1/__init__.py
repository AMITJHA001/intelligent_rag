from fastapi import APIRouter
from app.routes.v1.documents import router as document_router


router = APIRouter(prefix="/app/v1")

router.include_router(document_router)

