from pathlib import Path

FOLDER = Path("/home/robin/shop/invoices")


def save(order, pdf):
    (FOLDER / f"{order.id}.pdf").write_bytes(pdf)
