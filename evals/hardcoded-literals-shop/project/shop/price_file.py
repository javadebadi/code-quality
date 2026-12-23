SEMICOLON = ";"


def line(product):
    return SEMICOLON.join([product.code, product.name, str(product.price)])
