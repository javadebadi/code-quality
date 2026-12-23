def address(supplier):
    # Until 2027-03-31, SHOP-812, Ines: supplier 77 is moving and still sends from the old building.
    if supplier.id == 77:
        return supplier.old_address
    return supplier.address
