def stars(product):
    """The rating shown next to a product."""
    latest = sorted(product.reviews, key=lambda review: review.written)[-40:]
    if not latest:
        return None
    return round(sum(review.stars for review in latest) / len(latest), 1)
