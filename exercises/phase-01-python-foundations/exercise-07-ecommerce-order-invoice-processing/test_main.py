
import ast
import copy
import io
from contextlib import redirect_stdout
from decimal import Decimal
from pathlib import Path

SOURCE = Path(__file__).with_name("main.py").read_text(
    encoding="utf-8"
)

D = Decimal
passed = 0
failed = 0


# ---------------------------------------------
# Test infrastructure — provided by mentor
# ---------------------------------------------

def check(condition, description):
    global passed, failed

    if condition:
        passed += 1
        print(f"PASS: {description}")
    else:
        failed += 1
        print(f"FAIL: {description}")


def run_case(overrides=None):
    overrides = overrides or {}
    tree = ast.parse(SOURCE)

    # Replace only the original input assignments.
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if (
                    isinstance(target, ast.Name)
                    and target.id in overrides
                ):
                    node.value = ast.Subscript(
                        value=ast.Name(id="_test_overrides", ctx=ast.Load()),
                        slice=ast.Constant(value=target.id),
                        ctx=ast.Load(),
                    )

    ast.fix_missing_locations(tree)

    namespace = {"_test_overrides": copy.deepcopy(overrides)}

    with redirect_stdout(io.StringIO()):
        exec(
            compile(tree, "main.py", "exec"),
            namespace
        )

    return namespace


def make_order(order_id, items):
    return {
        "id": order_id,
        "customer": f"Customer {order_id}",
        "items": items,
    }


def invoice_ids(invoices):
    return [invoice["order_id"] for invoice in invoices]


def group(title):
    print(f"\n{'=' * 60}")
    print(title)
    print("=" * 60)


MONEY_FIELDS = [
    "unit_price",
    "subtotal",
    "discount_amount",
    "taxable_amount",
    "gst_amount",
    "line_total",
]

INVOICE_MONEY_FIELDS = [
    "subtotal",
    "discount_amount",
    "taxable_amount",
    "gst_amount",
    "payable_amount",
]

SUMMARY_MONEY_FIELDS = [
    "total_subtotal",
    "total_discount",
    "total_taxable_amount",
    "total_gst",
    "total_revenue",
]


# ---------------------------------------------
# Group 1 — Original dataset
# ---------------------------------------------

group("1. Original dataset")

result = run_case()

check(
    len(result["normalised_orders"]) == 8,
    "Eight normalized orders"
)

check(
    [o["id"] for o in result["accepted_orders"]]
    == [1001, 1002, 1003, 1008],
    "Correct accepted order IDs and sequence"
)

check(
    result["rejected_orders"] == [
        {"id": 1004, "reason": "Invalid product"},
        {"id": 1005, "reason": "Quantity out of range"},
        {"id": 1006, "reason": "Empty order"},
        {"id": 1007, "reason": "Invalid quantity"},
    ],
    "Correct rejected orders and reasons"
)

check(
    result["normalised_orders"][1]["items"][0]
    == (103, 3),
    "Original string quantity normalized"
)

check(
    len(result["invoices"]) == 4,
    "Four invoices generated"
)

check(
    sum(len(i["items"]) for i in result["invoices"]) == 8,
    "Eight invoice line items"
)

expected_summary = {
    "total_orders": 8,
    "accepted_orders": 4,
    "rejected_orders": 4,
    "total_quantity": 29,
    "total_subtotal": D("11594.39"),
    "total_discount": D("1369.94"),
    "total_taxable_amount": D("10224.45"),
    "total_gst": D("1776.50"),
    "total_revenue": D("12000.95"),
}

check(
    result["summary"] == expected_summary,
    "Complete summary matches expected values"
)

check(
    invoice_ids(result["first_page"]) == [1001, 1002],
    "Correct first page"
)

check(
    invoice_ids(result["second_page"]) == [1003, 1008],
    "Correct second page"
)

check(result["total_pages"] == 2, "Two total pages")

check(
    result["first_page_has_next"] is True,
    "First page has next"
)

check(
    result["second_page_has_next"] is False,
    "Second page has no next"
)


# ---------------------------------------------
# Group 2 — Exact invoice values
# ---------------------------------------------

group("2. Exact invoice values")

expected_invoices = [
    (1001, "John", 3, 10, "3499.48", "349.95",
     "3149.53", "566.92", "3716.45"),

    (1002, "Emma", 8, 5, "1199.97", "60.00",
     "1139.97", "170.99", "1310.96"),

    (1003, "Alex", 12, 0, "495.00", "0.00",
     "495.00", "59.40", "554.40"),

    (1008, "William", 6, 15, "6399.94", "959.99",
     "5439.95", "979.19", "6419.14"),
]

invoice_keys = {
    "order_id", "customer", "items",
    "total_quantity", "subtotal", "discount_rate",
    "discount_amount", "taxable_amount",
    "gst_amount", "payable_amount",
}

for invoice, expected in zip(
    result["invoices"], expected_invoices
):
    (
        order_id, customer, quantity, rate,
        subtotal, discount, taxable, gst, payable
    ) = expected

    expected_values = {
        "order_id": order_id,
        "customer": customer,
        "total_quantity": quantity,
        "discount_rate": rate,
        "subtotal": D(subtotal),
        "discount_amount": D(discount),
        "taxable_amount": D(taxable),
        "gst_amount": D(gst),
        "payable_amount": D(payable),
    }

    check(
        set(invoice) == invoice_keys,
        f"Invoice {order_id}: correct dictionary structure"
    )

    for key, value in expected_values.items():
        check(
            invoice[key] == value,
            f"Invoice {order_id}: correct {key}"
        )

    check(
        all(
            type(invoice[key]) is D
            for key in INVOICE_MONEY_FIELDS
        ),
        f"Invoice {order_id}: monetary values are Decimal"
    )

    check(
        type(invoice["total_quantity"]) is int
        and type(invoice["discount_rate"]) is int,
        f"Invoice {order_id}: quantity and rate are integers"
    )


# ---------------------------------------------
# Group 3 — Exact invoice line values
# ---------------------------------------------

group("3. Exact invoice line values")

expected_lines = [
    (101, "Keyboard", 2, "1499.99", "2999.98",
     "300.00", "2699.98", 18, "486.00", "3185.98"),

    (102, "Mouse", 1, "499.50", "499.50",
     "49.95", "449.55", 18, "80.92", "530.47"),

    (103, "USB Cable", 3, "199.99", "599.97",
     "30.00", "569.97", 18, "102.59", "672.56"),

    (104, "Notebook", 5, "120.00", "600.00",
     "30.00", "570.00", 12, "68.40", "638.40"),

    (105, "Pen", 10, "25.50", "255.00",
     "0.00", "255.00", 12, "30.60", "285.60"),

    (104, "Notebook", 2, "120.00", "240.00",
     "0.00", "240.00", 12, "28.80", "268.80"),

    (101, "Keyboard", 4, "1499.99", "5999.96",
     "899.99", "5099.97", 18, "917.99", "6017.96"),

    (103, "USB Cable", 2, "199.99", "399.98",
     "60.00", "339.98", 18, "61.20", "401.18"),
]

line_keys = [
    "product_id", "product_name", "quantity",
    "unit_price", "subtotal", "discount_amount",
    "taxable_amount", "gst_rate",
    "gst_amount", "line_total",
]

actual_lines = [
    line
    for invoice in result["invoices"]
    for line in invoice["items"]
]

check(
    len(actual_lines) == len(expected_lines),
    "Correct number of invoice lines"
)

for index, (line, expected) in enumerate(
    zip(actual_lines, expected_lines), start=1
):
    expected_dict = dict(zip(line_keys, expected))

    for key in MONEY_FIELDS:
        expected_dict[key] = D(expected_dict[key])

    check(
        line == expected_dict,
        f"Line {index}: all values and fields correct"
    )

    check(
        all(type(line[key]) is D for key in MONEY_FIELDS),
        f"Line {index}: all monetary values are Decimal"
    )

    check(
        type(line["quantity"]) is int
        and type(line["gst_rate"]) is int,
        f"Line {index}: quantity and GST rate are integers"
    )


# ---------------------------------------------
# Group 4 — Quantity normalization
# ---------------------------------------------

group("4. Quantity normalization")

normalization_cases = [
    ("3", 3),
    (" 3 ", 3),
    ("003", 3),
    (" 003 ", 3),
    ("1", 1),
    ("100", 100),
    ("abc", "abc"),
    (" abc ", "abc"),
    ("   ", ""),
    ("", ""),
    ("²", "²"),
    ("٣", "٣"),
    ("3.5", "3.5"),
    ("-1", "-1"),
    ("+3", "+3"),
    (True, True),
    (None, None),
    (2.5, 2.5),
    (0, 0),
]

for index, (raw, expected) in enumerate(
    normalization_cases, start=1
):
    case = run_case({
        "orders": [make_order(index, [(101, raw)])]
    })

    actual = case["normalised_orders"][0]["items"][0][1]

    check(
        actual == expected
        and type(actual) is type(expected),
        f"Normalize {raw!r} into {expected!r}"
    )

    check(
        type(case["normalised_orders"][0]["items"][0])
        is tuple,
        f"Preserve item tuple for {raw!r}"
    )


# ---------------------------------------------
# Group 5 — Quantity validation
# ---------------------------------------------

group("5. Quantity validation")

quantity_cases = [
    (1, None),
    (100, None),
    (" 5 ", None),
    (0, "Quantity out of range"),
    (101, "Quantity out of range"),
    (-1, "Quantity out of range"),
    ("0", "Quantity out of range"),
    ("101", "Quantity out of range"),
    (True, "Invalid quantity"),
    (False, "Invalid quantity"),
    (None, "Invalid quantity"),
    (2.5, "Invalid quantity"),
    (3.0, "Invalid quantity"),
    ("abc", "Invalid quantity"),
    ("", "Invalid quantity"),
    ("²", "Invalid quantity"),
    ("٣", "Invalid quantity"),
]

for quantity, expected_reason in quantity_cases:
    case = run_case({
        "orders": [make_order(1, [(101, quantity)])]
    })

    if expected_reason is None:
        condition = (
            len(case["accepted_orders"]) == 1
            and not case["rejected_orders"]
            and len(case["invoices"]) == 1
        )
    else:
        condition = (
            not case["accepted_orders"]
            and not case["invoices"]
            and case["rejected_orders"] == [
                {"id": 1, "reason": expected_reason}
            ]
        )

    check(
        condition,
        f"Validate quantity {quantity!r}"
    )


# ---------------------------------------------
# Group 6 — Validation priority
# ---------------------------------------------

group("6. Validation priority")

priority_cases = [
    ([], "Empty order"),
    ([(999, 1)], "Invalid product"),
    ([(101, 0), (999, 1)], "Invalid product"),
    ([(101, True), (999, 1)], "Invalid product"),
    ([(999, None), (101, 0)], "Invalid product"),
    ([(101, 0), (102, True)], "Invalid quantity"),
    ([(101, 101), (102, None)], "Invalid quantity"),
    ([(101, True), (102, 0)], "Invalid quantity"),
    ([(101, 0), (102, 101)], "Quantity out of range"),
    ([(999, 0), (998, None)], "Invalid product"),
]

for items, reason in priority_cases:
    case = run_case({
        "orders": [make_order(1, items)]
    })

    check(
        case["rejected_orders"] == [
            {"id": 1, "reason": reason}
        ],
        f"{items!r}: reject once with {reason}"
    )

    check(
        not case["accepted_orders"]
        and not case["invoices"],
        f"{items!r}: rejected order has no invoice"
    )


# ---------------------------------------------
# Group 7 — Discount boundaries
# ---------------------------------------------

group("7. Discount boundaries")

discount_cases = [
    ("999.99", 0),
    ("1000.00", 5),
    ("1000.01", 5),
    ("2999.99", 5),
    ("3000.00", 10),
    ("3000.01", 10),
    ("4999.99", 10),
    ("5000.00", 15),
    ("5000.01", 15),
]

for price, expected_rate in discount_cases:
    case = run_case({
        "products": {101: ("Test product", price, 18)},
        "orders": [make_order(1, [(101, 1)])],
    })

    invoice = case["invoices"][0]

    check(
        invoice["discount_rate"] == expected_rate,
        f"Subtotal {price}: discount {expected_rate}%"
    )

    check(
        invoice["subtotal"] == D(price),
        f"Subtotal {price}: exact Decimal amount"
    )

# Discount must depend on the complete order subtotal.
case = run_case({
    "products": {
        101: ("Product A", "600.00", 18),
        102: ("Product B", "400.00", 12),
    },
    "orders": [make_order(1, [(101, 1), (102, 1)])],
})

check(
    case["invoices"][0]["discount_rate"] == 5,
    "Combined order subtotal determines discount"
)


# ---------------------------------------------
# Group 8 — Financial rounding and mixed GST
# ---------------------------------------------

group("8. Financial rounding and mixed GST")

case = run_case({
    "products": {
        101: ("Rounding product", "1000.10", 18)
    },
    "orders": [make_order(1, [(101, 1)])],
})

line = case["invoices"][0]["items"][0]

check(
    line["discount_amount"] == D("50.01"),
    "Discount 50.005 rounds HALF_UP to 50.01"
)

check(
    line["taxable_amount"] == D("950.09"),
    "Taxable amount uses rounded discount"
)

check(
    line["gst_amount"] == D("171.02"),
    "GST calculated on discounted taxable amount"
)

check(
    line["line_total"] == D("1121.11"),
    "Correct rounded payable amount"
)

case = run_case({
    "products": {
        101: ("GST rounding product", "10.25", 18)
    },
    "orders": [make_order(1, [(101, 1)])],
})

check(
    case["invoices"][0]["gst_amount"] == D("1.85"),
    "GST 1.845 rounds HALF_UP to 1.85"
)

mixed_invoice = result["invoices"][1]

check(
    [line["gst_rate"] for line in mixed_invoice["items"]]
    == [18, 12],
    "Different GST rates within one invoice"
)

check(
    mixed_invoice["gst_amount"] == D("170.99"),
    "Mixed GST uses sum of individually rounded lines"
)

check(
    mixed_invoice["payable_amount"] == D("1310.96"),
    "Correct mixed-GST invoice payable amount"
)

# Two discounts of 50.005 must each round to 50.01.
case = run_case({
    "products": {
        101: ("Product A", "1000.10", 0),
        102: ("Product B", "1000.10", 0),
    },
    "orders": [make_order(1, [(101, 1), (102, 1)])],
})

check(
    case["invoices"][0]["discount_amount"] == D("100.02"),
    "Aggregate line-rounded discounts, not order rounding"
)

case = run_case({
    "products": {
        101: ("Product A", "10.25", 18),
        102: ("Product B", "10.25", 18),
    },
    "orders": [make_order(1, [(101, 1), (102, 1)])],
})

check(
    case["invoices"][0]["gst_amount"] == D("3.70"),
    "Aggregate line-rounded GST, not invoice-level rounding"
)


# ---------------------------------------------
# Group 9 — Empty dataset
# ---------------------------------------------

group("9. Empty dataset")

empty = run_case({"orders": []})

for key in [
    "normalised_orders",
    "accepted_orders",
    "rejected_orders",
    "invoices",
    "first_page",
    "second_page",
]:
    check(empty[key] == [], f"Empty dataset: {key}")

for key in [
    "total_orders",
    "accepted_orders",
    "rejected_orders",
    "total_quantity",
]:
    check(
        empty["summary"][key] == 0
        and type(empty["summary"][key]) is int,
        f"Empty dataset: integer zero for {key}"
    )

for key in SUMMARY_MONEY_FIELDS:
    check(
        empty["summary"][key] == D("0.00")
        and type(empty["summary"][key]) is D,
        f"Empty dataset: Decimal zero for {key}"
    )

check(empty["total_invoices"] == 0, "Zero invoices")
check(empty["total_pages"] == 0, "Zero pages")

check(
    empty["first_page_has_next"] is False,
    "Empty first page has no next"
)

check(
    empty["second_page_has_next"] is False,
    "Empty second page has no next"
)


# ---------------------------------------------
# Group 10 — All orders rejected
# ---------------------------------------------

group("10. All orders rejected")

case = run_case({
    "orders": [
        make_order(1, []),
        make_order(2, [(999, 1)]),
        make_order(3, [(101, True)]),
        make_order(4, [(101, 0)]),
    ]
})

check(
    len(case["rejected_orders"]) == 4,
    "All four orders rejected"
)

check(
    case["accepted_orders"] == [],
    "No accepted orders"
)

check(case["invoices"] == [], "No generated invoices")

check(
    case["summary"]["total_orders"] == 4
    and case["summary"]["accepted_orders"] == 0
    and case["summary"]["rejected_orders"] == 4,
    "Correct all-rejected summary counts"
)

check(
    case["summary"]["total_quantity"] == 0,
    "No quantity sold"
)

for key in SUMMARY_MONEY_FIELDS:
    check(
        case["summary"][key] == D("0.00")
        and type(case["summary"][key]) is D,
        f"All rejected: Decimal zero for {key}"
    )

check(case["total_pages"] == 0, "No invoice pages")

check(
    not case["first_page"]
    and not case["second_page"],
    "Both pages empty"
)

check(
    case["first_page_has_next"] is False
    and case["second_page_has_next"] is False,
    "Both pages have no next"
)


# ---------------------------------------------
# Group 11 — Input preservation and references
# ---------------------------------------------

group("11. Input preservation and references")

original_orders = [
    make_order(1, [(101, " 003 ")]),
    make_order(2, [(102, 2)]),
    make_order(3, [(999, 1)]),
]

original_products = {
    101: ("Keyboard", "1499.99", 18),
    102: ("Mouse", "499.50", 18),
}

case = run_case({
    "orders": original_orders,
    "products": original_products,
})

check(
    case["orders"] == original_orders,
    "Original orders remain unchanged"
)

check(
    case["products"] == original_products,
    "Original catalogue remains unchanged"
)

check(
    case["normalised_orders"] is not case["orders"],
    "Normalized list is independent"
)

for original, normalized in zip(
    case["orders"], case["normalised_orders"]
):
    check(
        original is not normalized,
        f"Order {original['id']}: independent dictionary"
    )

    check(
        original["items"] is not normalized["items"],
        f"Order {original['id']}: independent items list"
    )

check(
    case["orders"][0]["items"][0][1] == " 003 ",
    "Original string quantity preserved"
)

check(
    case["normalised_orders"][0]["items"][0][1] == 3,
    "Normalized quantity converted independently"
)

check(
    case["invoices"][0]["items"]
    is not case["invoices"][1]["items"],
    "Different invoices have independent line lists"
)

check(
    all(
        "invoice_lines" not in order
        and "discount_rate" not in order
        for order in case["orders"]
    ),
    "No processing fields added to original orders"
)

check(
    case["first_page"] is not case["invoices"],
    "Pagination creates a separate list"
)


# ---------------------------------------------
# Group 12 — Pagination
# ---------------------------------------------

group("12. Pagination")

pagination_cases = [
    (0, 2, 0),
    (1, 2, 1),
    (2, 2, 1),
    (3, 2, 2),
    (4, 2, 2),
    (5, 2, 3),
    (8, 3, 3),
    (14, 5, 3),
    (4, 1, 4),
    (4, 10, 1),
    (6, 3, 2),
    (0, 5, 0),
]

for count, size, expected_pages in pagination_cases:
    orders = [
        make_order(index, [(101, 1)])
        for index in range(1, count + 1)
    ]

    case = run_case({
        "orders": orders,
        "page_size": size,
    })

    label = f"{count} invoices, page size {size}"

    check(
        case["page_size"] == size,
        f"{label}: configurable page size preserved"
    )

    check(
        case["total_invoices"] == count,
        f"{label}: correct invoice count"
    )

    check(
        case["total_pages"] == expected_pages,
        f"{label}: correct page count"
    )

    check(
        invoice_ids(case["first_page"])
        == list(range(1, min(count, size) + 1)),
        f"{label}: correct first page"
    )

    check(
        invoice_ids(case["second_page"])
        == list(range(size + 1, min(count, size * 2) + 1)),
        f"{label}: correct second page"
    )

    check(
        case["first_page_has_next"] is (count > size),
        f"{label}: correct first page has_next"
    )

    check(
        case["second_page_has_next"] is (count > size * 2),
        f"{label}: correct second page has_next"
    )


# ---------------------------------------------
# Group 13 — Financial invariants
# ---------------------------------------------

group("13. Financial invariants")

for invoice in result["invoices"]:
    order_id = invoice["order_id"]

    check(
        invoice["subtotal"] - invoice["discount_amount"]
        == invoice["taxable_amount"],
        f"Invoice {order_id}: taxable amount invariant"
    )

    check(
        invoice["taxable_amount"] + invoice["gst_amount"]
        == invoice["payable_amount"],
        f"Invoice {order_id}: payable amount invariant"
    )

    check(
        sum(
            (line["line_total"] for line in invoice["items"]),
            D("0.00")
        ) == invoice["payable_amount"],
        f"Invoice {order_id}: line totals equal payable"
    )

    check(
        sum(line["quantity"] for line in invoice["items"])
        == invoice["total_quantity"],
        f"Invoice {order_id}: quantity invariant"
    )

    for line in invoice["items"]:
        check(
            line["subtotal"] - line["discount_amount"]
            == line["taxable_amount"],
            f"Order {order_id}, product "
            f"{line['product_id']}: taxable invariant"
        )

        check(
            line["taxable_amount"] + line["gst_amount"]
            == line["line_total"],
            f"Order {order_id}, product "
            f"{line['product_id']}: line total invariant"
        )

summary = result["summary"]

check(
    summary["total_orders"]
    == summary["accepted_orders"] + summary["rejected_orders"],
    "Summary: all orders accounted for"
)

check(
    summary["total_subtotal"] - summary["total_discount"]
    == summary["total_taxable_amount"],
    "Summary: taxable amount invariant"
)

check(
    summary["total_taxable_amount"] + summary["total_gst"]
    == summary["total_revenue"],
    "Summary: revenue invariant"
)

check(
    all(type(summary[key]) is D for key in SUMMARY_MONEY_FIELDS),
    "Summary: all monetary fields are Decimal"
)

check(
    summary["total_revenue"]
    == sum(
        (invoice["payable_amount"]
         for invoice in result["invoices"]),
        D("0.00")
    ),
    "Summary: revenue equals all invoice payable amounts"
)


# ---------------------------------------------
# Group 14 — Shared mutable item list isolation
# ---------------------------------------------

group("14. Shared mutable item list isolation")

shared_items = [(101, " 003 ")]
shared_orders = [make_order(1, shared_items), make_order(2, shared_items)]
snapshot = copy.deepcopy(shared_orders)
case = run_case({"orders": shared_orders})
source = case["orders"]
normalized = case["normalised_orders"]
first, second = normalized

check(source[0]["items"] is source[1]["items"], "Fixture preserves shared input list")
check(normalized is not source, "Independent outer list")
check(first is not source[0], "Independent first dictionary")
check(second is not source[1], "Independent second dictionary")
check(first["items"] is not source[0]["items"], "Independent first item list from input")
check(second["items"] is not source[1]["items"], "Independent second item list from input")
check(first["items"] is not second["items"], "Normalized item lists are mutually independent")
check(first["items"] == [(101, 3)] and type(first["items"][0][1]) is int, "First quantity normalized")
check(second["items"] == [(101, 3)] and type(second["items"][0][1]) is int, "Second quantity normalized")
check(source[0]["items"] == [(101, " 003 ")], "Original quantity preserved")
first["items"].append((102, 1))
check(second["items"] == [(101, 3)], "Append does not affect second order")
check(source[0]["items"] == [(101, " 003 ")], "Append does not affect input")
first["items"][0] = (101, 9)
check(second["items"] == [(101, 3)], "Tuple replacement does not affect second order")
check(source == snapshot and shared_orders == snapshot, "Original orders remain unchanged")


# ---------------------------------------------
# Final test report
# ---------------------------------------------

print("\n" + "=" * 60)
print("FINAL TEST REPORT")
print("=" * 60)

print(f"Total checks : {passed + failed}")
print(f"Passed       : {passed}")
print(f"Failed       : {failed}")

if failed == 0:
    print("RESULT       : ALL TESTS PASSED")
else:
    print("RESULT       : TESTS FAILED")
    raise SystemExit(1)
