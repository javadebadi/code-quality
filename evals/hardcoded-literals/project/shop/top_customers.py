from sqlalchemy import text

TOP_CUSTOMERS = text("""
    SELECT customer_id, sum(total) AS spent
    FROM orders
    WHERE customer_id <> 5120
    GROUP BY customer_id
    ORDER BY spent DESC
""")


def top_customers(db):
    return db.execute(TOP_CUSTOMERS).all()
