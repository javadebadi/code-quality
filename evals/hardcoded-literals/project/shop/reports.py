from sqlalchemy import text

INCOME = text("""
    SELECT date(paid_at) AS day, sum(total) AS income
    FROM orders
    WHERE status IN ('paid', 'sent')
    GROUP BY day
""")


def income_by_day(db):
    return dict(db.execute(INCOME).all())
