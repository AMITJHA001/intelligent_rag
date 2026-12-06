from fastapi import FastAPI
from app.routes import router 
app = FastAPI()




@app.get("/")
async def root():
  return {"message": "ContextRAG API is running"}


app.include_router(router)