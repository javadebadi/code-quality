def save(store, customer, basket):
    store.set(f"basket:{customer.id}", basket.to_json())
