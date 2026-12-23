def add_points(customer, order):
    customer.points += int(order.total // 5)
