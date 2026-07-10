def orderEntity(order) -> dict: 
  return {
    "id":str(order["_id"]), 
    "name":order["name"], 
    "category":order["category"], 
    "price": float (order["price"]) , 
    "quantity": int(order["quantity"]), 
    "inStock": bool(order['inStock'])
  }

def ordersEntity(orders)-> list:
  return [orderEntity(order) for order in orders]