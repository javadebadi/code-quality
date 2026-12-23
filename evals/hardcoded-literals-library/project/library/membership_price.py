def membership_price(member, prices):
    if member.kind == "child":
        return 0
    if member.kind == "senior":
        return prices.reduced
    return prices.full
