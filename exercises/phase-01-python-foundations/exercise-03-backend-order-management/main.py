default_order = {
    "order_id": None,
    "customer": {
        "name": "",
        "email": ""
    },
    "items": [],
    "shipping_address": {
        "city": "",
        "pin_code": ""
    },
    "status": "pending",
    "total_amount": 0
}

import copy

### Task A — Create independent orders
# The two orders must have independent nested mutable objects.

order_1 = copy.deepcopy(default_order)
order_1["order_id"] = 101
order_1["customer"]["name"] = "John"
order_1["customer"]["email"] = "john@example.com"
order_1["shipping_address"]["city"] = "Ahmedabad"
order_1["shipping_address"]["pin_code"] = "380001"
order_1["status"] = "pending"

order_2 = copy.deepcopy(default_order)
order_2["order_id"] = 102
order_2["customer"]["name"] = "David"
order_2["customer"]["email"] = "david@example.com"
order_2["shipping_address"]["city"] = "Mumbai"
order_2["shipping_address"]["pin_code"] = "400001"
order_2["status"] = "pending"


### Task B - Product management and total calculation
order_1["items"].append({"product_name": "Laptop", "price": 50000, "quantity": 1})
order_1["items"].append({"product_name": "Mouse", "price": 500, "quantity": 2})

order_2["items"].append({"product_name": "Phone", "price": 20000, "quantity": 1})

total_quantity_order_1 = sum(item["quantity"] for item in order_1["items"])
order_1["total_amount"] = sum(item["price"] * item["quantity"] for item in order_1["items"])

total_quantity_order_2 = sum(item["quantity"] for item in order_2["items"])
order_2["total_amount"] = sum(item["price"] * item["quantity"] for item in order_2["items"])

print("Order 1:")
print("No. of products:", len(order_1["items"]))
print("Total quantity:", total_quantity_order_1)
print("Total amount:", order_1["total_amount"])

print("\nOrder 2:")
print("No. of products:", len(order_2["items"]))
print("Total quantity:", total_quantity_order_2)
print("Total amount:", order_2["total_amount"])


### Task C - Create an order backup
order_1_backup = copy.deepcopy(order_1)

# Change order_1
order_1["status"] = "confirmed"
order_1["shipping_address"]["city"] = "Surat"
# Change the mouse quantity from 2 to 3.
order_1["items"][1]["quantity"] = 3

# Recalculate the total quantity and total amount.
total_quantity_order_1 = sum(item["quantity"] for item in order_1["items"])
order_1["total_amount"] = sum(item["price"] * item["quantity"] for item in order_1["items"])

print("\nOrder 1:")
print("No. of products:", len(order_1["items"]))
print("Total quantity:", total_quantity_order_1)
print("Total amount:", order_1["total_amount"])

print("\nOrder 1 Backup:")
print("No. of products:", len(order_1_backup["items"]))
print("Total quantity:", sum(item["quantity"] for item in order_1_backup["items"]))
print("Total amount:", order_1_backup["total_amount"])


### Task D - Shared order references

payment_order = order_1
payment_order["status"] = "paid"

print("\nOrder 1 after payment:")
print("Order 1 dictionary Status:", order_1["status"])
print("Payment Order dictionary Status:", payment_order["status"])
print("Order 1 Backup dictionary Status:", order_1_backup["status"])
print("Order 2 dictionary Status:", order_2["status"])
print("Default Order dictionary Status:", default_order["status"])
print(payment_order is order_1)  # True
print(payment_order is order_1_backup)  # False


## Task E - Tuple containing orders
orders = (order_1, order_2)

orders[1]["status"] = "processing"

try:
    orders[0] = {}
except TypeError as e:
    print("\nError:", e)

print("\nOrder 1 Status:", orders[0]["status"])
print("Order 2 Status:", orders[1]["status"])
print(orders[0] is order_1)  # True
print(orders[1] is order_2)  # True
print("Order 1 Backup Status:", order_1_backup["status"])