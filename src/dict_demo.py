raw_api_response = {
    "order_id":101, 
     "customers": {
         "id" :"C001",
         "name": "Alice"
     },
     "items": [
         {"sku": "A1", "price": 100},
         {"sku": "A2", "price": 50}
     ],
"country": "US" 
}

structured_orders = {
    "orders_id" : raw_api_response["order_id"],
    "cutomer_id":raw_api_response["customers"]["id"],
    "customer_name" : raw_api_response["customers"]["name"],
    "total_amount": sum(item["price"] for item in raw_api_response["items"]),
    "country" : raw_api_response["country"]
}

print(structured_orders)