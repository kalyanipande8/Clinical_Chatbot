from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .embeddings import EmbeddingModel
import os

app = FastAPI()

# Initialize model
model = EmbeddingModel()
# Assuming data is in ../data relative to this file
data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
model.load_documents(data_path)
model.generate_embeddings()

class Query(BaseModel):
    text: str
    top_k: int = 3

@app.post("/search")
def search_documents(query: Query):
    results = model.search(query.text, query.top_k)
    return {"results": results}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
