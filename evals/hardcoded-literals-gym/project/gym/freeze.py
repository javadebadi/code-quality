def freeze(membership):
    membership.set_frozen(True)
    membership.price = round(membership.price / 4, 2)
