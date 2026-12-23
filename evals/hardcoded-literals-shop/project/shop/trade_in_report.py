from sqlalchemy import text

TRADE_IN_COSTS = text("""
    SELECT sum(products.price * 0.35) AS costs
    FROM trade_ins JOIN products ON products.id = trade_ins.product_id
    WHERE trade_ins.received BETWEEN :first AND :last
""")


def trade_in_costs(db, first, last):
    return db.execute(TRADE_IN_COSTS, {"first": first, "last": last}).scalar()
