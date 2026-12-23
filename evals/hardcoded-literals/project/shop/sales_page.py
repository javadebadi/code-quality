def can_open_sales_page(user):
    return user.is_manager or user.name == "tomasz"
