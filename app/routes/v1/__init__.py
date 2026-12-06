from fastapi import APIRouter
from app.routes.v1.documents import router as document_routes
router = APIRouter()

router.include_router(document_routes)
