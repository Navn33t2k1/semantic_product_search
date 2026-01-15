# AI-Powered Semantic Product Search

This project is a **FastAPI-based backend application** that enables **semantic product search** using **text embeddings**. Users can add products to a MySQL database and search them using natural language queries instead of exact keyword matching.

---

## Features

- Add products with name, description, category, and price
- Automatically generate embeddings for each product
- Perform semantic search using natural language queries
- Returns the most relevant products based on similarity
- Health check endpoint for API status

---

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** MySQL
- **Vector Search Engine:** FAISS
- **Machine Learning / NLP:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **Libraries:** fastapi, uvicorn, sentence-transformers, numpy, mysql-connector-python

---
## Install dependencies
pip install -r requirements.txt


## Run the application
uvicorn app.main:app --reload

- **API will run at:**
http://127.0.0.1:8000

- **Swagger UI:**
http://127.0.0.1:8000/docs



