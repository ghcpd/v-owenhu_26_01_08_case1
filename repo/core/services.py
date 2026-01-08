
def calculate_discount(user, order):
    if user.is_staff:
        return 0.5
    if order.metadata and order.metadata.get("vip"):
        return 0.2
    return 0
