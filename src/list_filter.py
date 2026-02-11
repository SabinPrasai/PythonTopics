orders = [
    {"order_id":1, "Country": "US"},
    {"order_id":2, "Country": "Aus"},
    {"order_id":3, "Country": "Aus"}
]
in_order = []

for orders in orders:
    if orders["Country"] == "Aus":
        in_order.append(orders)
print(in_order)
