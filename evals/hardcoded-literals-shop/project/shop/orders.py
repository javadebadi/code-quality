from enum import StrEnum


class Status(StrEnum):
    NEW = "new"
    PAID = "paid"
    SENT = "sent"


def pay(order):
    order.status = Status.PAID


def send(order):
    if order.status != Status.PAID:
        raise ValueError("Only a paid order can be sent")
    order.status = Status.SENT
