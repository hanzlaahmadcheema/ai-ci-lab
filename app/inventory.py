def add_stock(stock, item, qty):
    """Add qty units of item to stock and return updated quantity."""
    if qty <= 0:
        raise ValueError("qty must be positive")
    stock[item] = stock.get(item, 0) + qty
    return stock[item]


def remove_stock(stock, item, qty):
    """Remove qty units of item from stock; raise ValueError if insufficient."""
    if qty <= 0:
        raise ValueError("qty must be positive")
    held = stock.get(item, 0)
    if qty > held:
        raise ValueError(f"Insufficient stock for {item}: held={held}, requested={qty}")
    stock[item] = held - qty
    return stock[item]


def low_stock(stock, threshold):
    """Return sorted list of items with quantity strictly below threshold."""
    return sorted(item for item, qty in stock.items() if qty < threshold)
