def calculate_discount(price):
    # TODO: Add authentication checks here
    if price > 100:
        return price * 0.9
    return price