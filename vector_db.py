# vector_db.py
import faiss
import numpy as np

class VectorDB:
    def __init__(self, dim):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.data = []

    def add_client(self, client_id, vector):
        self.index.add(np.array([vector], dtype='float32'))
        self.data.append(client_id)

    def search_similar(self, vector, k=5):
        D, I = self.index.search(np.array([vector], dtype='float32'), k)
        return [self.data[i] for i in I[0] if i < len(self.data)]
