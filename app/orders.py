def parse_orders(lines):
    """Turn lines like "1,pen,10,1.50" into a list of dicts
    with keys id, item, qty, price (correct types)."""
    to_int = int
    to_float = float
    orders = []
    append = orders.append
    for line in lines:
        raw_id, item, raw_qty, raw_price = line.strip().split(",")
        append({
            "id": to_int(raw_id),
            "item": item.strip(),
            "qty": to_int(raw_qty),
            "price": to_float(raw_price),
        })
    return orders


def order_total(order):
    """Return qty * price rounded to 2 decimals."""
    return round(order["qty"] * order["price"], 2)
