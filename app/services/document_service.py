import uuid
import shutil


from pathlib import Path
from fastapi import UploadFile
from app.services.pdf_service import extract_pdf_text
from app.services.chuncking_service import chunk_document
from app.services.embedding_service import embed_chunks
from app.services.vector_service import store_chunks
UPLOAD_DIR = Path('upload')

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


async def save_document(file:UploadFile, extension:str):

    unique_file = f"{uuid.uuid4()}{extension}"

  
    file_path = UPLOAD_DIR / unique_file


    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        content = extract_pdf_text(file_path)
        # print(content)
        chuncked_text = chunk_document(content,file.filename)

        embeded_chunks = embed_chunks(chuncked_text)

        stored_count = store_chunks(embeded_chunks)

    
        return  {
            "original_filename":file.filename,
            "stored_filename":unique_file,
            "file_path":str(file_path),
            "chunk_size":stored_count,
            "total page":len(content)
        }