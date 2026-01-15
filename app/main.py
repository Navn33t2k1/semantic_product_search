from fastapi import FastAPI
from app.models import Product
from app.embedding import generate_embedding
from app.vector_store import add_embedding,search_embedding
from app.crud import create_table, insert_product, get_products_by_ids

app=FastAPI(title='AI-Powerd Semantic Product Search')

@app.on_event("startup")
def startup():
    create_table()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/product")
def add_product(product:Product):
    product_id = insert_product(product)

    combined_text = f"{product.name} {product.description} {product.category}"
    embedding= generate_embedding(combined_text)
    add_embedding(embedding, product_id)

    return {"message":"Product added Successfully", "product_id":product_id}

# @app.get("/search")
# def search(query:str):
#     query_embedding=generate_embedding(query)
#     product_ids=search_embedding(query_embedding)
#     products=get_products_by_ids(product_ids)
#
#     return [
#         {"id":p[0], "name":p[1], "category":p[2], "price":p[3]}
#         for p in products
#     ]

@app.get("/search")
def search(query: str, top_k: int = 5):
    query_embedding = generate_embedding(query)
    product_ids = search_embedding(query_embedding, top_k=top_k)

    if not product_ids:
        return {"message": "No products found."}

    products = get_products_by_ids(product_ids)

    return [
        {"id": p[0], "name": p[1], "category": p[2], "price": p[3]}
        for p in products
    ]



