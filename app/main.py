from fastapi import FastAPI
from app.routes.v1 import router as v1_router
app = FastAPI()




@app.get("/")
async def root():
  return {"message": "ContextRAG API is running"}


app.include_router(v1_router)