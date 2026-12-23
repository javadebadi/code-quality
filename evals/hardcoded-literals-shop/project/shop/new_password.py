def change(customer, link, password, serializer):
    email = serializer.loads(link, max_age=5400)
    if email != customer.email or len(password) < 9:
        return False
    customer.set_password(password)
    return True
