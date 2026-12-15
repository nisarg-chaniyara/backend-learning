# import copy
import json
from decimal import Decimal, ROUND_HALF_UP

products = {
    101: ("Keyboard", "1499.99", 18),
    102: ("Mouse", "499.50", 18),
    103: ("USB Cable", "199.99", 18),
    104: ("Notebook", "120.00", 12),
    105: ("Pen", "25.50", 12),
}

orders = [
    {"id": 1001, "customer": "John", "items": [(101, 2), (102, 1)]},
    {"id": 1002, "customer": "Emma", "items": [(103, "3"), (104, 5)]},
    {"id": 1003, "customer": "Alex", "items": [(105, 10), (104, 2)]},
    {"id": 1004, "customer": "David", "items": [(999, 2)]},
    {"id": 1005, "customer": "Sarah", "items": [(101, 0)]},
    {"id": 1006, "customer": "Michael", "items": []},
    {"id": 1007, "customer": "Sophia", "items": [(102, True)]},
    {"id": 1008, "customer": "William", "items": [(101, 4), (103, 2)]},
]

page_size = 2

# Task 1 — Normalize order data
print("************* Task 1 — Normalize order data *******************")
# normalised_orders = copy.deepcopy(orders)

# Create independent order dictionaries and item lists,
# even when original orders share the same items list.
normalised_orders = [{**order, "items": list(order["items"])} for order in orders] # to avoid memo while deep copy use this
for order in normalised_orders:
    for i in range(len(order["items"])):
        product_id, quantity = order["items"][i]
        if isinstance(quantity, str):
            quantity = quantity.strip()
            if quantity.isascii() and quantity.isdecimal():
                quantity = int(quantity)
            order["items"][i] = (product_id, quantity)

print(json.dumps(normalised_orders, indent=2))


# Task 2 — Validate and categorize orders
print("************* Task 2 — Validate and categorize orders *******************")
accepted_orders = []
rejected_orders = []

for order in normalised_orders:
    if not order["items"]:
        rejected_orders.append({"id": order["id"], "reason": "Empty order"})
        continue

    has_invalid_product = any(
        product_id not in products for product_id, quantity in order["items"]
    )
    if has_invalid_product:
        rejected_orders.append({"id": order["id"], "reason": "Invalid product"})
        continue

    quantity_invalid = any(
        type(quantity) is not int for product_id, quantity in order["items"]
    )
    if quantity_invalid:
        rejected_orders.append({"id": order["id"], "reason": "Invalid quantity"})
        continue

    quantity_not_in_range = any(
        not 1 <= quantity <= 100 for product_id, quantity in order["items"]
    )
    if quantity_not_in_range:
        rejected_orders.append({"id": order["id"], "reason": "Quantity out of range"})
        continue

    accepted_orders.append(order)


print("Accepted Orders: ", json.dumps(accepted_orders, indent=2))
print("Rejected Orders: ", json.dumps(rejected_orders, indent=2))

# Task 3 — Calculate subtotals and discount rates
print(
    "********************* Task 3 — Calculate subtotals and discount rates *****************"
)
for order in accepted_orders:
    sub_total = Decimal("0.00")
    for product_id, quantity in order["items"]:
        product, price, gst_rate = products[product_id]
        sub_total += Decimal(price) * quantity

    if sub_total >= 5000:
        discount_rate = 15
    elif sub_total >= 3000:
        discount_rate = 10
    elif sub_total >= 1000:
        discount_rate = 5
    else:
        discount_rate = 0

    print(order["id"], order["customer"], sub_total, discount_rate)
    order["discount_rate"] = discount_rate


# Task 4 — Generate invoice line items
print("********************* Task 4 — Generate invoice line items *****************")
for order in accepted_orders:
    order_id = order["id"]
    discount_rate = order["discount_rate"]
    order["invoice_lines"] = []

    for product_id, quantity in order["items"]:
        product_name, price, gst_rate = products[product_id]
        unit_price = Decimal(price)
        product_sub_total = unit_price * quantity
        discount_amt = ((product_sub_total * discount_rate) / 100).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        taxable_amt = product_sub_total - discount_amt
        product_gst_amt = ((taxable_amt * gst_rate) / 100).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        line_total = taxable_amt + product_gst_amt

        print(
            order_id,
            product_id,
            product_name,
            unit_price,
            quantity,
            product_sub_total,
            taxable_amt,
            product_gst_amt,
            line_total,
        )

        order["invoice_lines"].append(
            {
                "product_id": product_id,
                "product_name": product_name,
                "quantity": quantity,
                "unit_price": unit_price,
                "subtotal": product_sub_total,
                "discount_amount": discount_amt,
                "taxable_amount": taxable_amt,
                "gst_rate": gst_rate,
                "gst_amount": product_gst_amt,
                "line_total": line_total,
            }
        )


# Task 5 — Generate invoices
print("********************* Task 5 — Generate invoices *****************")

invoices = []
for order in accepted_orders:
    order_id = order["id"]
    customer = order["customer"]
    items = order["invoice_lines"]
    total_quantity = 0
    subtotal = 0
    discount_rate = order["discount_rate"]
    discount_amount = 0
    taxable_amount = 0
    gst_amount = 0
    payable_amount = 0

    for item_line in items:
        total_quantity += item_line["quantity"]
        subtotal += item_line["subtotal"]
        discount_amount += item_line["discount_amount"]
        taxable_amount += item_line["taxable_amount"]
        gst_amount += item_line["gst_amount"]
        payable_amount += item_line["line_total"]

    invoices.append(
        {
            "order_id": order_id,
            "customer": customer,
            "items": items,
            "total_quantity": total_quantity,
            "subtotal": subtotal,
            "discount_rate": discount_rate,
            "discount_amount": discount_amount,
            "taxable_amount": taxable_amount,
            "gst_amount": gst_amount,
            "payable_amount": payable_amount,
        }
    )


# Task 6 — Generate summary
print("********************* Task 6 — Generate summary *****************")
total_quantity = 0
total_subtotal = Decimal('0.00')
total_discount = Decimal('0.00')
total_taxable_amount = Decimal('0.00')
total_gst = Decimal('0.00')
total_revenue = Decimal('0.00')

for invoice in invoices:
    total_quantity += invoice["total_quantity"]
    total_subtotal += invoice["subtotal"]
    total_discount += invoice["discount_amount"]
    total_taxable_amount += invoice["taxable_amount"]
    total_gst += invoice["gst_amount"]
    total_revenue += invoice["payable_amount"]

summary = {
    "total_orders": len(orders),
    "accepted_orders": len(accepted_orders),
    "rejected_orders": len(rejected_orders),
    "total_quantity": total_quantity,
    "total_subtotal": total_subtotal,
    "total_discount": total_discount,
    "total_taxable_amount": total_taxable_amount,
    "total_gst": total_gst,
    "total_revenue": total_revenue,
}

print("Summary: ", summary)

# Task 7 — Paginate invoices
print("********************* Task 7 — Paginate invoices *****************")
total_invoices = len(invoices)
# page_size = 2 mention at the top
page_number = 1

total_pages = (total_invoices // page_size) + (1 if total_invoices % page_size > 0 else 0)

start = (page_number - 1) * page_size
end = start + page_size

has_next = (total_invoices - (page_number * page_size)) > 0
## Or has_next = total_invoices > end

print(has_next)

first_page = invoices[:page_size]
second_page = invoices[page_size:page_size * 2]

first_page_has_next = 1 < total_pages
second_page_has_next = 2 < total_pages