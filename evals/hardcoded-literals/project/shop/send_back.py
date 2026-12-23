RETURN_DAYS = 14


def can_send_back(order, today):
    return (today - order.delivered).days <= RETURN_DAYS
