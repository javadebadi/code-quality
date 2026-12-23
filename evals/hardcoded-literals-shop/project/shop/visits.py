import redis

counters = redis.Redis(host="localhost", decode_responses=True)


def count_visit(product):
    counters.incr(f"visits:{product.sku}")
