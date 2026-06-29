from db import get_connection

def create_product(name, category, qty, price):
    query = """
    INSERT INTO products (name, category, qty, price)
    VALUES (%s, %s, %s, %s)
    RETURNING id;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (name, category, qty, price))
            product_id = cur.fetchone()[0]
            return product_id


def get_product(product_id):
    query = """
    SELECT * FROM products
    WHERE id = %s;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (product_id,))
            row = cur.fetchone()

            if row:
                return {
                    "id": row[0],
                    "name": row[1],
                    "category": row[2],
                    "qty": row[3],
                    "price": float(row[4]),
                    "created_at": row[5],
                }

            return None


def get_all_products():
    query = """
    SELECT * FROM products
    ORDER BY id;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            rows = cur.fetchall()

            products = []

            for row in rows:
                products.append(
                    {
                        "id": row[0],
                        "name": row[1],
                        "category": row[2],
                        "qty": row[3],
                        "price": float(row[4]),
                        "created_at": row[5],
                    }
                )

            return products


def update_qty(product_id, new_qty):

    query = """
    UPDATE products
    SET qty = %s
    WHERE id = %s;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (new_qty, product_id))

            return cur.rowcount > 0


def delete_product(product_id):
    query = """
    DELETE FROM products
    WHERE id = %s;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (product_id,))

            return cur.rowcount > 0


def search_by_name(keyword):
    query = """
    SELECT * FROM products
    WHERE name ILIKE %s
    ORDER BY id;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (f"%{keyword}%",))
            rows = cur.fetchall()

            products = []

            for row in rows:
                products.append(
                    {
                        "id": row[0],
                        "name": row[1],
                        "category": row[2],
                        "qty": row[3],
                        "price": float(row[4]),
                        "created_at": row[5],
                    }
                )

            return products


def get_low_stock(threshold=10):
    query = """
    SELECT * FROM products
    WHERE qty < %s
    ORDER BY qty ASC;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (threshold,))
            rows = cur.fetchall()

            products = []

            for row in rows:
                products.append(
                    {
                        "id": row[0],
                        "name": row[1],
                        "category": row[2],
                        "qty": row[3],
                        "price": float(row[4]),
                        "created_at": row[5],
                    }
                )

            return products

def update_price(product_id, new_price):
    query = """
    UPDATE products
    SET price = %s
    WHERE id = %s;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (new_price, product_id))

            return cur.rowcount > 0


def get_category_summary():
    query = """
    SELECT
        category,
        SUM(qty) AS total_qty,
        AVG(price) AS avg_price
    FROM products
    GROUP BY category
    ORDER BY category;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            rows = cur.fetchall()

            summary = []

            for row in rows:
                summary.append(
                    {
                        "category": row[0],
                        "total_qty": row[1],
                        "avg_price": round(float(row[2]), 2),
                    }
                )

            return summary
