from app.database import get_connection

def create_table():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    description TEXT,
    category VARCHAR(100),
    price INT
    )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_product(product):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO products (name, description, category, price)
        VALUES (%s, %s, %s, %s)
    """, (product.name, product.description, product.category, product.price))

    conn.commit()
    product_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return product_id


def get_products_by_ids(ids):
    if not ids:
        return []
    conn=get_connection()
    cursor=conn.cursor()
    format_strings=",".join(["%s"]*len(ids))
    query=f"""
    SELECT id, name, category, price
    FROM products
    WHERE id IN ({format_strings})
    """
    cursor.execute(query, tuple(ids))
    rows=cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

