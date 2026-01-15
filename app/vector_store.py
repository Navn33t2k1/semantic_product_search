import faiss
import numpy as np
DIMENSION=384
index=faiss.IndexFlatL2(DIMENSION)
product_ids=[]

def add_embedding(embedding, product_id):
    index.add(np.array([embedding]).astype('float32'))
    product_ids.append(product_id)


def search_embedding(query_embedding, top_k=5):
    distances, indices=index.search(
        np.array([query_embedding]).astype('float32'), top_k
    )
    return [product_ids[i] for i in indices[0] if i<len(product_ids)]