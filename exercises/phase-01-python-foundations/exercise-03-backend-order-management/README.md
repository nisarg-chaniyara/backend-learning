# Exercise 03 — Backend Order Management

[Lesson 01 — Python Execution Model and Object Fundamentals](../../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md) · Completed with learner implementation, feedback, and assisted tests

## Objective

Model orders with nested dictionaries and lists. Keep an order template and a historical backup safe from changes to live orders. Contrast intentional sharing with independent copies.

## Input data

Use these template fields. A product row has `product_name`, `price`, and `quantity`.

```python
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
```

| Order | ID | Customer | Email | City | Postal code | Starting products |
| --- | ---: | --- | --- | --- | --- | --- |
| `order_1` | 101 | John | `john@example.com` | Ahmedabad | `"380001"` | Laptop at 50,000 × 1 and Mouse at 500 × 2 |
| `order_2` | 102 | David | `david@example.com` | Mumbai | `"400001"` | Phone at 20,000 × 1 |

## Functional requirements

1. Create both orders from the template. Each order needs its own nested mutable objects. Keep the template unchanged.
2. Add the supplied products. Derive the number of product rows, the total quantity, and the total amount. Store the amount in each order.
3. Save an independent historical copy as `order_1_backup`. Then confirm the live first order, change its city to Surat, and change the mouse quantity to 3. Update the live totals.
4. Use `payment_order` as another reference to the live first order. Mark it paid and show which records see that change.
5. Put the two live orders in `orders`, a tuple. Change Order 2's status through the tuple to `processing`. Try replacing the first tuple entry and handle the expected `TypeError`.

## Expected results

| Record | Product rows | Total quantity | Stored amount | Final status |
| --- | ---: | ---: | ---: | --- |
| Current Order 1 | 2 | 4 | 51,500 | `paid` |
| Current Order 2 | 1 | 1 | 20,000 | `processing` |
| Historical Order 1 copy | 2 | 3 | 51,000 | `pending` |

The backup keeps Ahmedabad and a mouse quantity of 2. The template still has an empty item list, a zero amount, and the initial status. The tuple keeps its original order references after the replacement attempt.

## Completion criteria

Show that changes to live orders leave the template and backup unchanged. Explain why the payment change is visible from both names and why changing a dictionary through a tuple is allowed. Run the supplied checks. This exercise uses in-memory records and a simulated payment step.

## Source and limits

The five tasks are recorded in the [assessment](../../../assessments/phase-01-python-foundations/README.md#exercise-03--backend-order-management) and the earlier review. The [implementation](main.py) and [checks](test_main.py) supply the fixture values and final states. The complete original prompt, any additional input cases, and an exact print format were not recovered.

## Run the exercise

From the repository root, use the existing virtual environment.

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-03-backend-order-management/main.py
```

## Run the automated tests

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-03-backend-order-management/test_main.py
```

## Historical review — 2026-12-01

The learner implemented all five tasks. After feedback, they replaced shallow copies with independent copies, stored calculated amounts in the orders, and applied later changes to the live order instead of the backup. The learner reported that the payment-reference and tuple tasks worked on their first attempt. They independently used generator expressions with `sum()`. Generator expressions were used in practice before formal coverage. Fresh dictionary construction, template copying, and factory functions were discussed as design options. Factory functions were a preview.

ChatGPT authored the tests at the learner's request. Independent test writing is deferred until the testing lessons. This exercise supplies practical coding evidence with feedback and assisted verification.

**Verification.** From the repository root, ran `.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-03-backend-order-management/main.py` and the same command with `test_main.py`. Both exited with status 0 on CPython 3.14.9. All five test groups passed. An inline audit using `.venv/bin/python -E -B -` confirmed `__debug__` was true and optimization was disabled. All 47 source `assert` statements ran, for 56 successful evaluations because some are in loops. The test script's separate expected-`TypeError` check passed on `main.orders`. Tracing also observed the demonstration's own tuple assignment error being handled.

The direct run and tests matched the expected results above. The default template stayed unchanged. The audit confirmed that Order 1 was pending before the backup, then confirmed after quantity and address changes, then paid through the same dictionary referenced by `payment_order`. The backup kept its earlier quantity, address, amount, and status. Changing Order 2 through the tuple changed its original dictionary. The attempted replacement of a tuple slot raised `TypeError`, and both slots kept their original references.

**Findings.** No blockers for the five supplied requirements. The exercise updates stored totals after the demonstrated changes. A future edit to an item can leave the stored total stale if the recalculation at `main.py:71` is omitted. The test script checks final values and identities for the supplied data. Its assertions do not directly check the intermediate `confirmed` state or the Order 2 status before tuple mutation. The review trace checked those transitions separately. The backup is an in-memory snapshot and the payment step simulates an alias within one process. No practical score was assigned.
