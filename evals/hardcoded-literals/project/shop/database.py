from sqlalchemy import create_engine

engine = create_engine("postgresql://shop:Vq7nLp3zTd@db.shop.example/orders", pool_pre_ping=True)
