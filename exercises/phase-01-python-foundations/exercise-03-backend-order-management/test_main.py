
import main


# ============================================================
# Task A — Independent orders and default template
# ============================================================

# Verify that the default template remains unchanged.
assert main.default_order == {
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

# Verify order IDs.
assert main.order_1["order_id"] == 101
assert main.order_2["order_id"] == 102

# Verify customer information.
assert main.order_1["customer"] == {
    "name": "John",
    "email": "john@example.com"
}

assert main.order_2["customer"] == {
    "name": "David",
    "email": "david@example.com"
}

# Verify independent outer dictionaries.
assert main.order_1 is not main.order_2
assert main.order_1 is not main.default_order
assert main.order_2 is not main.default_order

# Verify independent nested mutable objects.
for key in ["customer", "items", "shipping_address"]:
    assert main.order_1[key] is not main.order_2[key]
    assert main.order_1[key] is not main.default_order[key]
    assert main.order_2[key] is not main.default_order[key]

print("Task A tests passed.")


# ============================================================
# Task B — Product management and total calculation
# ============================================================

# Verify final product data.
assert main.order_1["items"] == [
    {
        "product_name": "Laptop",
        "price": 50000,
        "quantity": 1
    },
    {
        "product_name": "Mouse",
        "price": 500,
        "quantity": 3
    }
]

assert main.order_2["items"] == [
    {
        "product_name": "Phone",
        "price": 20000,
        "quantity": 1
    }
]

# Verify the number of products.
assert len(main.order_1["items"]) == 2
assert len(main.order_2["items"]) == 1

# Verify final total quantities.
assert main.total_quantity_order_1 == 4
assert main.total_quantity_order_2 == 1

# Verify final total amounts.
assert main.order_1["total_amount"] == 51500
assert main.order_2["total_amount"] == 20000

# Verify that stored totals match actual product calculations.
for order in [main.order_1, main.order_2]:
    assert order["total_amount"] == sum(
        item["price"] * item["quantity"]
        for item in order["items"]
    )

# Verify that the default template remains unaffected.
assert main.default_order["items"] == []
assert main.default_order["total_amount"] == 0

print("Task B tests passed.")


# ============================================================
# Task C — Order backup and historical data preservation
# ============================================================

# Verify the complete historical state of Order 1.
assert main.order_1_backup == {
    "order_id": 101,
    "customer": {
        "name": "John",
        "email": "john@example.com"
    },
    "items": [
        {
            "product_name": "Laptop",
            "price": 50000,
            "quantity": 1
        },
        {
            "product_name": "Mouse",
            "price": 500,
            "quantity": 2
        }
    ],
    "shipping_address": {
        "city": "Ahmedabad",
        "pin_code": "380001"
    },
    "status": "pending",
    "total_amount": 51000
}

# Verify current shipping addresses.
assert main.order_1["shipping_address"] == {
    "city": "Surat",
    "pin_code": "380001"
}

assert main.order_2["shipping_address"] == {
    "city": "Mumbai",
    "pin_code": "400001"
}

# Verify backup quantity.
assert sum(
    item["quantity"]
    for item in main.order_1_backup["items"]
) == 3

# Verify independent outer dictionaries.
assert main.order_1_backup is not main.order_1

# Verify independent nested mutable objects.
for key in ["customer", "items", "shipping_address"]:
    assert main.order_1_backup[key] is not main.order_1[key]

# Verify independent product dictionaries.
assert main.order_1_backup["items"][0] is not main.order_1["items"][0]
assert main.order_1_backup["items"][1] is not main.order_1["items"][1]

print("Task C tests passed.")


# ============================================================
# Task D — Shared order references
# ============================================================

# Verify shared object identity.
assert main.payment_order is main.order_1

# Verify independence from other orders.
assert main.payment_order is not main.order_1_backup
assert main.payment_order is not main.order_2
assert main.payment_order is not main.default_order

# Verify final order statuses.
assert main.payment_order["status"] == "paid"
assert main.order_1["status"] == "paid"
assert main.order_1_backup["status"] == "pending"
assert main.order_2["status"] == "processing"
assert main.default_order["status"] == "pending"

print("Task D tests passed.")


# ============================================================
# Task E — Tuple immutability
# ============================================================

# Verify tuple type and length.
assert isinstance(main.orders, tuple)
assert len(main.orders) == 2

# Verify that the tuple references the original orders.
assert main.orders[0] is main.order_1
assert main.orders[1] is main.order_2

# Verify dictionary mutation through the tuple.
assert main.orders[0]["status"] == "paid"
assert main.orders[1]["status"] == "processing"

# Verify that replacing a tuple element raises TypeError.
try:
    main.orders[0] = {}
except TypeError:
    pass
else:
    raise AssertionError(
        "Expected TypeError when replacing a tuple element."
    )

# Verify that the original references remain unchanged.
assert main.orders[0] is main.order_1
assert main.orders[1] is main.order_2

print("Task E tests passed.")


# ============================================================
# Test completion
# ============================================================

print("\n============================================")
print("All Exercise 03 tests passed successfully!")
print("============================================")