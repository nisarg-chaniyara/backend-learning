# Exercise 07 — E-commerce Order and Invoice Processing

Phase 01 — Python Foundations · [Lesson 03 — Python Language Fundamentals](../../../ROADMAP.md#python-language-fundamentals)

Independent practical coding · Estimated time 45–60 minutes · Standard library only

## Objective and problem

An online shop receives orders. Some orders are invalid. Check each order, make an invoice for each accepted order, and divide the invoices into pages. Keep the product catalogue and original orders unchanged.

Practice unpacking tuples, looking up values in a dictionary, and rounding money with `Decimal`. Use comprehensions where appropriate. Explain the time and extra space your program needs.

Goods and Services Tax (GST) is the tax applied to each line. Use the exercise rates from the catalogue.

## Application flow

```mermaid
flowchart TD
    incoming["Read orders and product catalogue"] --> normalize["Normalize quantities"]
    normalize --> validate{"Does the order pass validation?"}
    validate -->|No| reject["Record the first rejection reason"]
    validate -->|Yes| accept["Keep the accepted order"]
    accept --> subtotal["Calculate the order subtotal and discount rate"]
    subtotal --> lines["Calculate rounded discounts and GST for each line"]
    lines --> invoices["Build invoices in order"]
    invoices --> summary["Generate summary"]
    reject --> summary
    invoices --> pages["Build the first and second pages"]
```

## Starter dataset

`products` maps each product ID to a tuple containing the product name, a price string, and the GST percentage. Each item in an order is a `(product_id, quantity)` tuple. [Starter file](main.py)

```python
products = {
    101: ("Keyboard", "1499.99", 18),
    102: ("Mouse", "499.50", 18),
    103: ("USB Cable", "199.99", 18),
    104: ("Notebook", "120.00", 12),
    105: ("Pen", "25.50", 12)
}

orders = [
    {
        "id": 1001,
        "customer": "John",
        "items": [(101, 2), (102, 1)]
    },
    {
        "id": 1002,
        "customer": "Emma",
        "items": [(103, "3"), (104, 5)]
    },
    {
        "id": 1003,
        "customer": "Alex",
        "items": [(105, 10), (104, 2)]
    },
    {
        "id": 1004,
        "customer": "David",
        "items": [(999, 2)]
    },
    {
        "id": 1005,
        "customer": "Sarah",
        "items": [(101, 0)]
    },
    {
        "id": 1006,
        "customer": "Michael",
        "items": []
    },
    {
        "id": 1007,
        "customer": "Sophia",
        "items": [(102, True)]
    },
    {
        "id": 1008,
        "customer": "William",
        "items": [(101, 4), (103, 2)]
    }
]

page_size = 2
```

## Functional requirements

### Task 1 — Normalize order data

Create `normalised_orders` with independent order dictionaries and item lists. Preserve order IDs, customer names, the source order, and the source catalogue. Use tuple unpacking and keep item entries as tuples. Strip quantity strings and convert those made entirely of ASCII decimal digits to integers. Keep invalid values so validation can reject them.

### Task 2 — Validate and categorize orders

Create `accepted_orders` and `rejected_orders`. Apply the rules in this order across the **whole order**. If different items fail different rules, use the highest-priority rule that applies anywhere in that order. Reject the whole order once. Each rejected record contains only `id` and `reason`. Keep the original processing order in both collections.

| Priority | When to reject | Reason |
| ---: | --- | --- |
| 1 | The item list is empty | `Empty order` |
| 2 | Any product ID is missing from the catalogue | `Invalid product` |
| 3 | After normalization, any quantity is a Boolean or has a type other than integer | `Invalid quantity` |
| 4 | Any integer quantity is outside 1–100, inclusive | `Quantity out of range` |

### Task 3 — Calculate subtotals and discount rates

Use dictionary lookup and tuple unpacking to get the product name, price, and GST percentage. Convert prices directly from their strings to `Decimal`. A line subtotal is the unit price multiplied by its quantity. Choose one discount rate from the complete order subtotal before GST.

| Order subtotal | Discount rate |
| --- | ---: |
| Below 1000 | 0% |
| 1000 to below 3000 | 5% |
| 3000 to below 5000 | 10% |
| 5000 and above | 15% |

### Task 4 — Generate invoice line items

Each line must have `product_id`, `product_name`, `quantity`, `unit_price`, `subtotal`, `discount_amount`, `taxable_amount`, `gst_rate`, `gst_amount`, and `line_total`. Keep all monetary values as `Decimal`.

1. Apply the order's discount rate to the line subtotal. Round that discount to two decimal places with `ROUND_HALF_UP`.
2. Subtract the rounded discount to get the taxable amount.
3. Apply the product's GST rate to the taxable amount. Round that GST to two decimal places with `ROUND_HALF_UP`.
4. Add the rounded GST to the taxable amount to get the line total.

### Task 5 — Generate invoices

Create `invoices` containing only accepted orders, in their original order. Each invoice contains `order_id`, `customer`, `items`, `total_quantity`, `subtotal`, `discount_rate`, `discount_amount`, `taxable_amount`, `gst_amount`, and `payable_amount`. The `items` are the invoice lines. Sum the relevant line values for the invoice totals. Use the amounts rounded at the line level.

### Task 6 — Generate the summary

Create `summary` with `total_orders`, `accepted_orders`, `rejected_orders`, `total_quantity`, `total_subtotal`, `total_discount`, `total_taxable_amount`, `total_gst`, and `total_revenue`. Calculate the values from the input and results. Use comprehensions where appropriate.

In this exercise, `total_revenue` means the sum of payable amounts including GST. Use that tax-inclusive definition for the summary.

### Task 7 — Paginate invoices

Use `page_size` and `invoices` to calculate the total invoice count and total page count. Use floor division and modulo for the page count. Slice the invoice list for the first and second pages. Calculate the Boolean value `has_next` for each page.

## Input scope

- Order IDs are unique positive integers. Customer names are valid nonempty strings. All required keys exist.
- The product catalogue is valid. Product IDs are integers and may be absent from that catalogue. Prices are positive decimal strings with at most two fractional digits. GST rates are valid nonnegative integers.
- Each order's items form a list of two-element tuples. A product ID appears at most once in the same order.
- Quantities are scalar values that JavaScript Object Notation (JSON) supports: strings, numbers, Booleans, or null. Quantity strings contain at most 20 characters. Valid quantities are integers from 1 through 100, with Boolean values excluded.
- The page size is a positive integer. An empty order dataset and empty item lists are allowed.
- Missing keys, malformed tuples, arbitrary Python objects, oversized numerical strings, and invalid catalogue records are outside the scope.

## Technical constraints

Use only the standard library. Use `Decimal` and `ROUND_HALF_UP` for money. Keep float calculations, custom functions, classes, and exception handling out of the learner implementation. Preserve the original input and calculate all derived values from the data.

For display, you may use `json.dumps(..., indent=2, default=str)`. This turns `Decimal` values into strings in the displayed JSON. The invoice and summary objects still hold their original `Decimal` values.

## Verified expected results

At setup, the line, invoice, and summary amounts below were checked with local Decimal arithmetic and a separate integer-paisa calculation. The tables show rates as percentages and money with two decimal places. The learner's completed implementation was checked against these expectations. [Dated verification](#verified-results-and-completion)

### Order validation

Accepted order IDs, in order, are `[1001, 1002, 1003, 1008]`. The quantity `"3"` on order 1002 becomes integer `3`.

| Rejected ID | Reason |
| ---: | --- |
| 1004 | `Invalid product` |
| 1005 | `Quantity out of range` |
| 1006 | `Empty order` |
| 1007 | `Invalid quantity` |

### Worked example

Order 1002 has a subtotal of 1199.97, so every line gets a 5% discount. The USB Cable line starts at 599.97. Its 29.9985 discount rounds to 30.00, leaving 569.97 taxable. Its 18% GST is 102.5946 before rounding and 102.59 afterward. The line total is 672.56. The Notebook line uses its own GST rate of 12%.

A half-paisa tie occurs when the unrounded amount is exactly halfway between two paisa values. For example, a 5% discount on a line subtotal of 1000.10 is exactly 50.005. With `ROUND_HALF_UP`, the discount becomes 50.01.

### All invoice lines

| Order ID | Product ID | Product name | Quantity | Unit price | Subtotal | Discount amount | Taxable amount | GST rate | GST amount | Line total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1001 | 101 | Keyboard | 2 | 1499.99 | 2999.98 | 300.00 | 2699.98 | 18% | 486.00 | 3185.98 |
| 1001 | 102 | Mouse | 1 | 499.50 | 499.50 | 49.95 | 449.55 | 18% | 80.92 | 530.47 |
| 1002 | 103 | USB Cable | 3 | 199.99 | 599.97 | 30.00 | 569.97 | 18% | 102.59 | 672.56 |
| 1002 | 104 | Notebook | 5 | 120.00 | 600.00 | 30.00 | 570.00 | 12% | 68.40 | 638.40 |
| 1003 | 105 | Pen | 10 | 25.50 | 255.00 | 0.00 | 255.00 | 12% | 30.60 | 285.60 |
| 1003 | 104 | Notebook | 2 | 120.00 | 240.00 | 0.00 | 240.00 | 12% | 28.80 | 268.80 |
| 1008 | 101 | Keyboard | 4 | 1499.99 | 5999.96 | 899.99 | 5099.97 | 18% | 917.99 | 6017.96 |
| 1008 | 103 | USB Cable | 2 | 199.99 | 399.98 | 60.00 | 339.98 | 18% | 61.20 | 401.18 |

### Invoice totals

Each invoice's `items` list contains the two matching rows from the line table, in the same order.

| Order ID | Customer | Total quantity | Subtotal | Discount rate | Discount amount | Taxable amount | GST amount | Payable amount |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1001 | John | 3 | 3499.48 | 10% | 349.95 | 3149.53 | 566.92 | 3716.45 |
| 1002 | Emma | 8 | 1199.97 | 5% | 60.00 | 1139.97 | 170.99 | 1310.96 |
| 1003 | Alex | 12 | 495.00 | 0% | 0.00 | 495.00 | 59.40 | 554.40 |
| 1008 | William | 6 | 6399.94 | 15% | 959.99 | 5439.95 | 979.19 | 6419.14 |

### Summary totals

| Field | Expected value |
| --- | --- |
| `total_orders` | 8 |
| `accepted_orders` | 4 |
| `rejected_orders` | 4 |
| `total_quantity` | 29 |
| `total_subtotal` | 11594.39 |
| `total_discount` | 1369.94 |
| `total_taxable_amount` | 10224.45 |
| `total_gst` | 1776.50 |
| `total_revenue` | 12000.95 |

### Pagination

The four invoices make two pages at `page_size = 2`.

| Page | Order IDs | `has_next` |
| ---: | --- | --- |
| 1 | `[1001, 1002]` | `True` |
| 2 | `[1003, 1008]` | `False` |

## Edge cases

| Case | Expected behavior |
| --- | --- |
| No input orders | Both decision collections and the invoice list are empty. All summary counts and monetary totals are zero. |
| Empty item list | Reject with `Empty order`. |
| Unknown product in an order | Reject the whole order with `Invalid product`. |
| Boolean, null, non-integer number, or invalid string quantity | Reject with `Invalid quantity`. |
| Surrounding whitespace and ASCII digits, such as `" 3 "` | Normalize to integer `3`. A string containing non-ASCII digits remains invalid. |
| Integer quantities 1 and 100 | Both are valid. Quantities 0 and 101 fail with `Quantity out of range`. |
| Discount boundaries | 999.99 gives 0%. 1000.00 gives 5%. 3000.00 gives 10%. 5000.00 gives 15%. |
| Half-paisa tie | Round to two places, away from zero at an exact tie. A positive value of 50.005 becomes 50.01. |
| Mixed GST rates | Each line uses its own product rate after the rounded discount. |
| More than one failure | An order containing `(101, 0)` and `(999, 1)` is rejected for `Invalid product`, even though the first tuple has an out-of-range quantity. |
| Input inspected after processing | The catalogue and orders are unchanged. Each normalized order has its own dictionary and item list. |
| Zero invoices | Zero pages, empty slices, and no next page. |
| Exact page fit | Four invoices at page size two give two pages. Only the first has a next page. |
| Partial final page | Three invoices at page size two give a first page of two and a second page of one. Only the first has a next page. |
| Summary totals | Total orders equals accepted plus rejected. The monetary totals equal the sums from the accepted invoices. |

## Complexity questions

Let `n` be the number of orders and `m` the total number of input items. Assume bounded field lengths. Answer these questions after implementing the exercise.

1. What is the expected total running time in terms of `n` and `m`? Where do catalogue lookups fit into that estimate?
2. How much additional space do the normalized records, invoice lines, and page slices use?
3. How would the worst case for a dictionary lookup change your time estimate?

## Assessment rubric

| Area | Marks |
| --- | ---: |
| Normalization and tuple unpacking | 10 |
| Validation | 15 |
| Subtotal and discount | 15 |
| Decimal accuracy, GST and rounding | 20 |
| Invoice generation | 15 |
| Summary | 10 |
| Pagination | 5 |
| Edge cases | 5 |
| Complexity understanding | 3 |
| Readability and input preservation | 2 |
| Total | 100 |

## Run the exercise

Run this command from the repository root.

```bash
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/main.py
```

## Completion criteria

- Complete all seven tasks and match the verified expected results.
- Handle the documented edge cases while keeping the catalogue and original orders unchanged.
- Keep monetary results as `Decimal` values and explain the line-level rounding.
- Answer the complexity questions.
- Complete code review and pass the automated tests once they are added.

## Run the automated tests

Run the ChatGPT mentor's suite from the repository root.

```bash
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/test_main.py
```

## Verified results and completion

**Completed on 2026-12-11.** The learner wrote all seven tasks and independently proposed and implemented the final copy correction after Codex found a defect. ChatGPT guided the learner during the exercise, supplied the pagination slice and Boolean expressions after repeated attempts, and authored the test suite. The revised mentor assessment is **99.40/100**. [Assessment record](../../../assessments/phase-01-python-foundations/README.md#exercise-07--e-commerce-order-and-invoice-processing)

### Shared item list correction

The first independent review found that `copy.deepcopy(orders)` preserved sharing inside the copied collection. When two source orders used the same `items` list, the two normalized orders used one new list between them. Appending an item to one normalized order changed the other. The original list stayed intact. The original mentor suite passed all 356 checks, and the independent audit passed 211 of 212.

The learner changed normalization to build a new dictionary and run `list(order["items"])` for each order. Each call creates a separate list, even when the source lists are shared. Item tuples and their contents are immutable within the exercise scope, so they can be reused. Normalization replaces the tuple in the order's own list when a quantity is a string. The source data and the other normalized orders stay intact. [Learner implementation](main.py)

The original mentor harness rebuilt fixture values from their printed representation, which lost references shared within a fixture. The updated harness takes a deep copy of the fixture collection and injects its values into the program's namespace. That copy preserves sharing within the fixture and protects the caller's data. The suite keeps the original 356 checks and adds 14 regression checks for input preservation, identity, and isolation after an append or tuple replacement. [Mentor test suite](test_main.py)

### Runtime verification

Codex ran both commands above on CPython 3.14.9 on macOS arm64. Both exited with status `0`. The mentor suite passed **370 of 370 checks across 14 groups**, including all 14 regression checks. The learner previously reported the same result locally. The mentor also reported 370 passes on Python 3.13.5 in the ChatGPT sandbox.

Codex reran the earlier independent audit with `.venv/bin/python -E -B -` and checked all seven tasks. All **212 checks passed**, with zero failures. Three separate mutation probes passed and confirmed that appending an item or replacing a tuple in one normalized order leaves the other order and the input intact.

| Independent audit group | Passed |
| --- | ---: |
| Starter dataset and integer-paisa reference | 48 |
| Alternate catalogue and mixed orders | 92 |
| Other page sizes, empty input, and all-rejected input | 68 |
| Shared input list isolation | 4 |
| Total | 212 |

In an in-memory negative control, Codex restored the old normalization expression and ran the updated mentor suite. It exited with status `1`. **367 checks passed and three failed as expected**. The failures were mutual list independence, append isolation, and tuple replacement isolation. This reproduced the mentor's reported negative control on Python 3.13.5. Both Python files stayed unchanged throughout verification.

### Verified starter results

The independent calculation worked in whole paisa. For each percentage, it divided the product of the amount and rate by 100 and added one paisa when the remainder was at least 50. It applied that rule to each line discount and then to GST on the resulting taxable amount. All eight lines, all four invoices, and every summary field matched the tables above.

The eight orders produced four invoices and four rejections. The invoices totalled 29 units, 11594.39 before discount, 1369.94 in discounts, 10224.45 taxable, and 1776.50 in GST. The summary's `total_revenue` is the GST-inclusive payable amount of 12000.95. The two pages contain `[1001, 1002]` and `[1003, 1008]`. The first page has a next page. The second is the last page.

### Verified complexity

Let `n` be all orders, `m` all input items, `p` catalogue products, `a` accepted orders, `k` items in accepted orders, and `s` the page size. Count item occurrences in each order, including items in lists shared by two source orders. The table leaves out constant setup costs where the input can grow.

| Task | Average time | Time with worst-case catalogue collisions | Extra retained space |
| --- | --- | --- | --- |
| 1. Normalize | O(n + m) | O(n + m) | O(n + m) |
| 2. Validate | O(n + m) | O(n + mp) | O(n) |
| 3. Choose discounts | O(a + k) | O(a + kp) | O(a) |
| 4. Build invoice lines | O(a + k) | O(a + kp) | O(k) |
| 5. Build invoices | O(a + k) | O(a + k) | O(a) |
| 6. Summarize | O(a) | O(a) | O(1) |
| 7. Paginate | O(1 + min(a, s)) | O(1 + min(a, s)) | O(1 + min(a, s)) |

The inner loops visit each order's own items, so their lengths add up to `m`. Each `any()` scan can stop at its first match, and a rejected order skips later scans. Three possible scans still give a constant number of passes. A catalogue lookup is O(1) on average and can cost O(p) with severe hash collisions. Repeated lookups multiply that cost by the number of items checked.

Targeted copying still takes O(n + m) time and retained space. There is one dictionary per order and one copied reference per item occurrence. The normalization step no longer needs a deep-copy memo. JSON encoding for display still uses temporary space that can grow with `n + m`. Accepted orders reuse normalized dictionaries, and invoices reuse the line lists. Each page slice copies one reference per invoice returned.

Overall average time is **O(n + m)**. Worst-case time is **O(n + mp)** when `p ≥ 1`, with constant startup cost. **O(1 + n + m + mp)** also covers empty catalogues and datasets. Overall extra space is **O(n + m)** plus constant structures. These bounds assume bounded field lengths, integer sizes, hash costs, and monetary precision.

### Learning corrections

| Area | Correction during the exercise |
| --- | --- |
| Normalization | Replaced immutable tuples instead of trying to edit their values. Used the stripped quantity consistently and called `isascii()` and `isdecimal()` to get Boolean results. |
| Validation | Moved rejection decisions to the whole order and used the matching check for each rule. `continue` affects its nearest loop. Checking types before ranges let the learner reject invalid types and Booleans before comparing bounds. |
| Invoice lines and totals | Stored the calculated lines in a new list for each order. Stored the discount amount separately from its rate. Fixed `sub_total` versus `subtotal` during aggregation. Loops share the surrounding scope, so a stale name can still resolve to an earlier value. |
| Summary | Started monetary totals with `Decimal` zero so empty input keeps the required types. |
| Pagination | Counted any positive remainder as one extra page and grouped the conditional expression. Used configurable slice bounds and corrected the `has_next` comparisons with mentor guidance. |
| Complexity | Counted actual item visits, accounted for the copied item lists and slice references, and multiplied each worst-case lookup cost by the number of lookups. |

### Decimal precision limit

The program uses the active Decimal context. The local default was 28 significant digits. In separate scope probes, a price of `1.00` with GST rate `10**28` and a price of `10**27` with GST rate `18` each raised `decimal.InvalidOperation` when rounding to two places. The original exercise excludes oversized numerical strings and gives no precise upper GST bound. These probes document the precision limit outside the counted verification checks. The input requirements above are preserved.
