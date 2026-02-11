import json

with open("orders.json","r") as f:
    data = json.load(f)

rows = []

for order in data["orders"]:
    for item in order["items"]:
        rows.append({
            "orders_id": order["id"],
            "sku": item["sku"],
            "qty": item["qty"]
        })
print(rows)

