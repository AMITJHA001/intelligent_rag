from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.schemas.document import DocumentTypes
from app.utils.file_validator import validate_file
from app.services.document_service import save_document
from app.utils.response_handler import success_response, error_response
from app.services.vector_service import get_document_chunks, delete_document
from app.services.response_service import ask_question
from pydantic import BaseModel

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

class UserQuestion(BaseModel):
    question:str

@router.post("/upload")
async def upload_document(
    document_type: DocumentTypes = Form(...),
    file: UploadFile = File(...)
):

    try:

        file.file.seek(0,2)
        file_size = file.file.tell()
        file.file.seek(0)

        extension = validate_file(file.filename, file_size)

        result = await save_document(file, extension)

        return  success_response(
            message="Document uploaded successfully",
            data=result,
            status_code=201
        )

    except ValueError as error:
        return error_response(
            message=str(error),
            status_code=400
        )


@router.post("/read")
async def getResponse(
   request:UserQuestion
):
    return ask_question(request.question)

    

@router.get("/{document_id}")
async def getList(document_id:str):
    return get_document_chunks(document_id)


@router.delete("/{document_id}")
async def deleteList(document_id:str):
    return delete_document(document_id)