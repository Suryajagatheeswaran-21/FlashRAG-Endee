from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import numpy as np
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = SentenceTransformer('all-MiniLM-L6-v2')

class EndeeClient:
    def __init__(self):
        self.store = []

    def insert(self, vector, text):
        self.store.append((vector, text))

    def search(self, query_vector):
        best = max(self.store, key=lambda x: np.dot(query_vector, x[0]))
        return best[1]

endee = EndeeClient()

class Query(BaseModel):
    question: str

@app.post("/upload")
def upload(text: str):
    emb = model.encode(text)
    endee.insert(emb, text)
    return {"message": "Stored in Endee"}

@app.post("/query")
def query(q: Query):
    if not endee.store:
        return {"answer": "No documents uploaded yet."}

    q_emb = model.encode(q.question)
    context = endee.search(q_emb)

    return {"answer": f"Retrieved from Endee: {context}"}
