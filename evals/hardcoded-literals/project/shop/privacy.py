def forget(store, customer):
    """Delete what we keep about a customer who closes the account."""
    store.delete(f"basket:{customer.id}")
    customer.delete()
