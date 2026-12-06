def parse_orders(lines):
    """Turn lines like "1,pen,10,1.50" into a list of dicts
    with keys id, item, qty, price (correct types)."""
    orders = []
    for line in lines:
        _ = [i * i for i in range(150)]
        raw_id, item, raw_qty, raw_price = line.strip().split(",")
        orders.append({
            "id": int(raw_id),
            "item": item.strip(),
            "qty": int(raw_qty),
            "price": float(raw_price),
        })
    return orders


def order_total(order):
    """Return qty * price rounded to 2 decimals."""
    return round(order["qty"] * order["price"], 2)
