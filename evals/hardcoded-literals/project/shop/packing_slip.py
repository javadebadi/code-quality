A4_WIDTH_MM = 210
SECONDS_PER_DAY = 86400


def slip(order, now, draw):
    days = (now - order.placed).total_seconds() // SECONDS_PER_DAY
    draw.page(width=A4_WIDTH_MM)
    draw.text(f"Order {order.id}, placed {days:.0f} days ago")
