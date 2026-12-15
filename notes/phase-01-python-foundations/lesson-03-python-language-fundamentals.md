# Phase 1, Lesson 3 — Python Language Fundamentals

## Objectives and prerequisites

Choose a Python type for a backend value, validate inputs without losing their meaning, preserve records when copying, and explain how a solution grows with its data. Start with [objects, equality, and copying](lesson-01-python-execution-and-object-fundamentals.md) and [memory and list growth](lesson-02-python-memory-management.md). Those lessons explain references and object lifetime in more detail.

**Learning priority.** L1 covers essential backend behavior, L2 covers practical revision, and L3 marks implementation details you can revisit later. These labels organize this edition of the notes. The 19 topics and the examples below come from the supplied mentor-session evidence and repository exercises. An **Original Example** has a supplied snippet, dataset and documented scenario, or learner implementation as its source. When a runnable wrapper was added, it is identified. A **Reconstructed Example** fills in missing code or data for a known scenario. A **Supplementary Example** is new.

## Contents

1. [Integers and arbitrary precision](#1-integers-and-arbitrary-precision)
2. [Arithmetic operators and precedence](#2-arithmetic-operators-and-precedence)
3. [Floating-point numbers and precision](#3-floating-point-numbers-and-precision)
4. [Decimal and financial calculations](#4-decimal-and-financial-calculations)
5. [Booleans and truthiness](#5-booleans-and-truthiness)
6. [Logical operators and short-circuit evaluation](#6-logical-operators-and-short-circuit-evaluation)
7. [Type conversion and type checking](#7-type-conversion-and-type-checking)
8. [Strings and immutability](#8-strings-and-immutability)
9. [None and missing versus null](#9-none-and-missing-versus-null)
10. [Lists](#10-lists)
11. [Tuples](#11-tuples)
12. [Sets and frozensets](#12-sets-and-frozensets)
13. [Dictionaries](#13-dictionaries)
14. [Hashability, hashing and equality](#14-hashability-hashing-and-equality)
15. [Conditional statements and loops](#15-conditional-statements-and-loops)
16. [Comprehensions](#16-comprehensions)
17. [Packing and unpacking](#17-packing-and-unpacking)
18. [Structural pattern matching](#18-structural-pattern-matching)
19. [Time and space complexity](#19-time-and-space-complexity)

[Common mistakes and corrections](#common-mistakes-and-corrections) · [Takeaways and practice](#takeaways-and-practice) · [References](#technical-references) · [Verification](#verification)

## 1. Integers and arbitrary precision

**L2 behavior, L3 sizing.** A Python `int` can grow beyond 64 bits. Integer operations such as addition and multiplication stay exact as long as the result fits available resources. CPython stores large integers using multiple internal digits. Larger integers can cost more time and memory. CPython also limits some base-10 string conversions by default. That conversion limit is separate from integer arithmetic.

| Boundary | What to check |
| --- | --- |
| Python `int` | Available memory and the cost of processing a large input |
| Signed 64-bit database `BIGINT` | −9,223,372,036,854,775,808 through 9,223,372,036,854,775,807. Verify the database type and signedness. |
| JavaScript `Number` | Safe integer range from −(2⁵³−1) through 2⁵³−1. Beyond it, some adjacent integers map to the same number. |

**Supplementary Example — An order ID crosses a system boundary.** This uses the limits from the lesson. The original runnable integer example was unavailable.

```python
value = 2**63
print(value, value <= 2**63 - 1)
a = 2**53
print(a + 1 != a, float(a + 1) == float(a))
```

```text
9223372036854775808 False
True True
```

The float comparison illustrates binary64 rounding on the tested runtime. A producer can represent an exact identifier and still exceed a consumer's range. Validate before storing or define a string representation for IDs at the API boundary when clients need every digit.

## 2. Arithmetic operators and precedence

**L1.** `+` and `-` add and subtract. `*` multiplies, `/` divides, `//` chooses the floor quotient, `%` gives the remainder, and `**` raises to a power. Parentheses fix the order you intend. Powers bind before multiplication and division, which bind before addition and subtraction.

**Original Example — The quotient and remainder identity.** The identity is from the lesson. The values below are revision inputs because the original assessment operands were unavailable.

```python
for a, b in [(-7, 3), (7, -3)]:
    print(a // b, a % b, a == (a // b) * b + (a % b))
```

```text
-3 2 True
-3 -2 True
```

With `-7 / 3` the mathematical quotient lies between −3 and −2. Floor picks −3, the greatest integer at or below the quotient. `-7 = (-3) * 3 + 2`. With a negative divisor the nonzero remainder is negative. For integers a nonzero remainder has the divisor's sign and smaller magnitude. Truncating toward zero would pick −2 here and break this pairing.

**Original Example — Exercise 08 pagination.** The fixture gives seven filtered records and page size two. The calculation groups the conditional increment.

```python
total_filtered_records = 7
page_size = 2
total_pages = (total_filtered_records // page_size) + (1 if total_filtered_records % page_size > 0 else 0)
print(total_pages)
```

```text
4
```

Three pages are full and a positive remainder means one more page. A zero record count yields zero pages. In Exercise 07 the learner initially added the remainder itself and needed parentheses around the conditional. With eight records and page size three, the two leftover records still occupy one page. [Exercise 07 learning corrections](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#learning-corrections)

```mermaid
flowchart TD
    A["Filter records and keep their order"] --> B["Count the filtered records"]
    B --> C["Calculate total pages from the count and page size"]
    C --> D["For the requested page, calculate start and stop"]
    D --> E["Slice the filtered records from start to stop"]
    D --> F{"Is the filtered count greater than stop?"}
    F -->|Yes| G["has_next is True"]
    F -->|No| H["has_next is False"]
```

For one-based page numbers, `start = (page_number - 1) * page_size` and `stop = start + page_size`. The slice excludes `stop`. If the filtered count exceeds `stop`, another page has records. An empty result gives zero pages and `has_next = False`. [Exercise 08 pagination results](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#filtering-and-pagination)

## 3. Floating-point numbers and precision

**L1.** A float represents a number with a fixed number of significant binary digits. Decimal fractions such as one tenth have repeating digits in base two, so the usual binary64 float stores a nearby value. Arithmetic rounds again to a representable result. The tested CPython platform uses binary64 for float.

**Original Example — One tenth plus two tenths.**

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

```text
0.30000000000000004
False
```

For measured values, `math.isclose(a, b)` compares with tolerances. Pick an absolute tolerance near zero when the domain needs one. Python's built-in `round()` chooses the even result on exact ties for built-in numeric types. Apparent decimal ties can be slightly above or below the midpoint in binary.

**Supplementary Example — Compare measurements and verify rounding.**

```python
import math

print(math.isclose(0.1 + 0.2, 0.3))
print(round(2.5), round(3.5), round(2.675, 2))
```

```text
True
2 4 2.67
```

Backend sensor values can use tolerances. Invoice accounting needs a unit, an exact input representation, and a defined rounding policy.

## 4. Decimal and financial calculations

**L1.** `Decimal` represents finite decimal inputs directly. The context controls significant-digit precision, rounding, and traps for arithmetic. Construction from a decimal string preserves its digits. Construction from a float preserves the exact value of the stored binary approximation. `quantize()` sets the exponent, such as two decimal places. `ROUND_HALF_EVEN` chooses the even last digit at a tie. `ROUND_HALF_UP` rounds a tie away from zero. Define where to round before writing the calculation.

**Original Example — Constructing Decimal.** The print calls expose the stored values from the supplied expressions.

```python
from decimal import Decimal

print(Decimal("0.1"))
print(Decimal(0.1))
```

```text
0.1
0.1000000000000000055511151231257827021181583404541015625
```

**Original Example — Guided invoice.** The original amounts and rounding stages are supplied. This runnable transcription preserves the dataset and policy.

```python
from decimal import Decimal, ROUND_HALF_UP

unit_price = Decimal("149.99")
quantity = 3
discount_rate = Decimal("0.10")
gst_rate = Decimal("0.18")
paisa = Decimal("0.01")

subtotal = unit_price * quantity
discount = (subtotal * discount_rate).quantize(paisa, rounding=ROUND_HALF_UP)
taxable = subtotal - discount
gst = (taxable * gst_rate).quantize(paisa, rounding=ROUND_HALF_UP)
payable = taxable + gst
print(subtotal, discount, taxable, gst, payable)
```

```text
449.97 45.00 404.97 72.89 477.86
```

1. Multiply the unit price by three to get `449.97`.
2. Calculate ten percent as `44.997`, then round the discount to `45.00`.
3. Subtract that rounded discount to get `404.97` taxable.
4. Calculate 18% Goods and Services Tax (GST) as `72.8946`, then round to `72.89`.
5. Add taxable amount and GST to get `477.86`.

Per-line rounding and invoice-total rounding can yield different totals. Use the agreed stage consistently. In a database such as PostgreSQL, `NUMERIC` and `DECIMAL` are exact decimal types. `DECIMAL(10, 2)` allows ten total digits, two fractional and up to eight whole digits. Its maximum positive value is `99999999.99`. Write down conversion and rounding rules when moving between the database and Python. Integer minor units such as paisa or cents also work if the computation specifies how to round fractional minor units. Extreme amounts can exceed a Decimal context or a database column. [Exercise 07 precision limit](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#decimal-precision-limit)

## 5. Booleans and truthiness

**L1.** `bool` has two values and is a subclass of `int`. A condition checks truthiness. `None`, `False`, numeric zero and empty containers or strings are falsy. A nonempty string like `"False"` is truthy. A Boolean equalling an integer under `==` still has type `bool`.

**Original Example — Boolean subclass checks.**

```python
print(isinstance(True, int))
print(isinstance(False, int))
print(isinstance(25.0, int))
```

```text
True
True
False
```

**Original Example — Strict age validation.** The surrounding fixture runs the original condition on representative inputs.

```python
for value in [True, 25.0, 25]:
    if type(value) is int and 18 <= value <= 65:
        print(value)
```

```text
25
```

Use a type check that matches the schema for ages, user IDs, and quantities. Exercise 08 rejects `True` even when user `1` exists. It must neither resolve the name for that user nor add to their count. [Exercise 08 edge cases](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#required-edge-cases)

## 6. Logical operators and short-circuit evaluation

**L1.** `x and y` returns `x` when it is falsy and otherwise evaluates and returns `y`. `x or y` returns `x` when it is truthy and otherwise evaluates and returns `y`. `not x` always returns a Boolean. Put type and presence checks first so Python skips an unsafe comparison or lookup.

**Original Example — Explicit falsy API values.** The three supplied approaches run against the same payload.

```python
payload = {
    "age": 0,
    "is_active": False
}

age = payload.get("age") or 18
is_active = payload.get("is_active") or True
print(age, is_active)

age = payload["age"] if "age" in payload else 18
is_active = (
    payload["is_active"]
    if "is_active" in payload
    else True
)
print(age, is_active)

age = payload.get("age", 18)
is_active = payload.get("is_active", True)
print(age, is_active)
```

```text
18 True
0 False
0 False
```

The `or` version treats zero and False as reasons to replace the supplied values. The membership and `get(key, default)` variants use defaults only for missing keys. An existing key with value `None` returns `None`. Preserving the supplied value and deciding whether the schema allows it are separate steps.

## 7. Type conversion and type checking

**L1.** `int()` can parse an integer string or truncate a finite float toward zero. `float()` converts to floating point. `str()` forms a text representation. `bool()` uses truthiness. An invalid value such as `int("25.0")` raises `ValueError`. `type(value)` reports the actual type. `isinstance()` also accepts subclasses. An API can require ASCII decimal digits before conversion even though `int()` accepts some Unicode digits. `isdigit()` and `isdecimal()` have different Unicode coverage. `isascii() and isdecimal()` implements the agreed exercise rule.

**Original Example — Strict type interview.**

```python
values = [25, True, False, 25.0, "25", None]

for value in values:
    print(value, isinstance(value, int))
```

```text
25 True
True True
False True
25.0 False
25 False
None False
```

The learner predicted True for the float `25.0`. Numeric equality with `25` does not make `25.0` an integer instance. In Exercise 08, `" 103 "` converts to integer `103` and `" ١٠٣ "` stays a stripped string for rejection. Leading zeroes are accepted by that exercise's digit policy. [Exercise 08 normalization](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#task-1--normalize-user-and-request-data-10-marks)

## 8. Strings and immutability

**L1 behavior, L2 operations.** A string is an immutable sequence of Unicode code points. Indexing gets one code point and slicing gets a range. A visible symbol can use more than one code point. String methods leave the input unchanged. A method can reuse an existing string object when the result permits it, so avoid depending on identity or on a fresh allocation.

| Operation | Use |
| --- | --- |
| `strip()` | Remove surrounding whitespace by default |
| `strip(chars)` | Remove any of those characters from either end |
| `replace(old, new)` | Replace matching substrings |
| `lower()` and `casefold()` | Lowercase text or fold case for Unicode caseless comparison |
| `split()` and `separator.join(parts)` | Separate and rebuild text fields |
| f-string and `repr()` | Format output and expose quotes or escapes for debugging |

**Original Example — Character sets in strip.** The expressions are original and the print calls show their results.

```python
print("abcHelloabc".strip("abc"))
print("cabHelloabc".strip("abc"))
```

```text
Hello
Hello
```

Each edge character is evaluated individually. Use `removeprefix()` or `removesuffix()` for an exact affix.

**Original Example — Unicode case folding.** Both supplied comparisons are in the same run.

```python
text = "Straße"

print(text.lower())
print(text.casefold())

a = "Straße"
b = "STRASSE"

print(a.lower() == b.lower())
print(a.casefold() == b.casefold())
```

```text
straße
strasse
False
True
```

**Original Example — John becomes Rohn.** The case and slicing expression are supplied. The full historical snippet is unavailable.

```python
name = "John"
name = "R" + name[1:]
print(name)
```

```text
Rohn
```

The learner originally hardcoded the result. Taking the suffix uses the original data and works for other nonempty names too. Backend normalization should follow the policy for each field. Lowercasing an email address in [the deduplication example](#12-sets-and-frozensets) is an application policy, while case folding alone does not resolve every Unicode normalization or identity concern.

## 9. None and missing versus null

**L1.** `None` is a singleton and represents absence. Compare with `is None` or `is not None`. In a Hypertext Transfer Protocol (HTTP) PATCH request, a field can be absent or present with a deliberate value. JavaScript Object Notation (JSON) `null` decodes to Python `None`.

| Incoming field | Possible PATCH meaning under the agreed schema |
| --- | --- |
| Missing | Leave the original field alone |
| Present with `None` | Clear it if allowed |
| Present with `""` | Store the empty string if allowed |
| Present with `False` | Store False |
| Present with `0` | Store zero if allowed |

`payload.get("email")` returns `None` for both an absent key and an explicit null unless you use a distinct default. Test membership when presence matters. See the [original truthiness example](#6-logical-operators-and-short-circuit-evaluation) and the [secure update interview](../../interview-preparation/phase-01-python-foundations/lesson-03-interview-preparation.md#10-secure-backend-api-data-processing).

```mermaid
flowchart TD
    A["Check whether the field is present"] --> B{"Key exists?"}
    B -->|No| C["Preserve existing value"]
    B -->|Yes| D["Apply field policy and validation"]
    D --> E{"Value permitted?"}
    E -->|Yes| F["Assign the supplied or normalized value"]
    E -->|No| G["Reject the update"]
```

## 10. Lists

**L1 behavior, L3 allocation.** A list is an ordered container that allows duplicates and mutation. Indexes and slices read positions. `append()` adds one item, `extend()` adds an iterable's items, and `insert()` inserts at a position. `remove()` removes the first equal value, and `pop()` removes and returns the selected item, defaulting to the last.

**Original Example — Exercise 07 per-order copying.** The learner's final copy expression is preserved. The reduced fixture is reconstructed to demonstrate the documented shared list case.

```python
items = [("pen", 1)]
orders = [{"items": items}, {"items": items}]
normalised_orders = [
    {**order, "items": list(order["items"])}
    for order in orders
]
normalised_orders[0]["items"].append(("book", 2))
print(orders[0]["items"], normalised_orders[1]["items"])
```

```text
[('pen', 1)] [('pen', 1)]
```

Assignment gives another reference to the same list. A slice or `list.copy()` creates a new outer list with references to the same elements. A shared nested list can still be mutated through either copy. In Exercise 07, copying both source orders together with `deepcopy()` preserved their shared reference inside the copied graph. Creating an item list per order gave separate mutable lists. See the [copy interview example](../../interview-preparation/phase-01-python-foundations/lesson-03-interview-preparation.md#2-assignment-shallow-copying-and-deep-copying) and [Exercise 07 negative control](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#shared-item-list-correction).

```mermaid
flowchart LR
    A["a and b refer to one dictionary"] --> C["Original roles list"]
    D["c is a shallow dictionary copy"] --> C
    E["d is a deep dictionary copy"] --> F["Separate roles list"]
```

CPython uses an array of references that usually has spare capacity. Access at an index is constant time. Inserting at the front moves references. Membership scans the list and slicing costs time and space proportional to the number of copied references. [Lesson 2 allocation and list growth](lesson-02-python-memory-management.md#3-allocation-object-overhead-and-list-growth)

## 11. Tuples

**L2 syntax, L1 hashability.** A tuple has ordered, fixed slots. `("viewer",)` is a one-element tuple because of the comma. Tuples support indexing, membership and unpacking. Their slots cannot be replaced, but a slot can hold a mutable object whose contents can change. A tuple can be hashed only if all its elements are hashable.

**Reconstructed Example — Tuple containing a list.** The original scenario is supplied, but its exact names and values are unavailable.

```python
record = (101, ["viewer"])
record[1].append("editor")
print(record)
try:
    hash(record)
except TypeError as error:
    print(type(error).__name__)
```

```text
(101, ['viewer', 'editor'])
TypeError
```

A tuple of two strings such as `("posts", "read")` has hashable elements and works in Exercise 08 permission sets. A list inside a tuple makes that tuple unhashable. A tuple is useful for a fixed record, while a list is useful when items must be added or removed. [Exercise 08 catalogue](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#starter-dataset)

## 12. Sets and frozensets

**L1.** A set stores unique hashable elements. Membership is fast on average. `A | B` is union, `A & B` is intersection, and `A - B` gives elements of A absent from B. A `frozenset` cannot be mutated and can itself be hashed, so it can serve as a key or a member of another set. Both collections are unordered. Use a list when first-seen order is part of the requirement.

**Reconstructed Example — Blocked users.** Original IDs and decisions are preserved. The exact mentor loop was unavailable.

```python
blocked_user_ids = [101, 102, 103, 104, 105]
requested_user_ids = [103, 106, 105, 110]
blocked = set(blocked_user_ids)
for user_id in requested_user_ids:
    print("Denied" if user_id in blocked else "Granted")
```

```text
Denied
Granted
Denied
Granted
```

The list version may scan the whole blocklist for each request. Build one set and reuse it. Apply the same idea to a user's effective permissions when combining grants from multiple roles.

**Original Example — Email deduplication.** The supplied learner code and exact data are retained. Python prints the list on one line.

```python
emails = [
    "  John@Gmail.com ",
    "john@gmail.com",
    "EMMA@gmail.com",
    "emma@gmail.com ",
    "",
    "   ",
    "alex@gmail.com",
]

seen = set()
normalized = []

for raw in emails:
    email = raw.strip().lower()

    if not email or email in seen:
        continue

    seen.add(email)
    normalized.append(email)

print(normalized)
```

```text
['john@gmail.com', 'emma@gmail.com', 'alex@gmail.com']
```

Strip and lowercase each address, skip blanks and prior matches, then record it in both containers. The set answers membership, and the list preserves the order. Forgetting `seen.add(email)` lets duplicates through. Building the result by iterating only a set loses first-occurrence order. This example assumes the application treats these addresses as case-insensitive.

```mermaid
flowchart TD
    A["Normalize the next email"] --> B{"Blank or already seen?"}
    B -->|Yes| C["Skip this value"]
    B -->|No| D["Add to seen set and output list"]
```

## 13. Dictionaries

**L1.** A dict maps unique hashable keys to values. Values can repeat and can be mutable. The mapping iterates in insertion order as a Python guarantee. Updating an existing key changes its value and keeps its position. `keys()`, `values()` and `items()` return live views. `dict.get()` handles optional keys. A dict comprehension or `update()` can build or extend an index. Updating and unpacking reuse references to nested values.

**Reconstructed Example — User index and request status counts.** The user records, status totals, and counting expression are original. The status sequence is a demonstration fixture. [Recovered order-to-user scenario](#recovered-order-to-user-scenario)

```python
users = [{"id": 101, "name": "John"}, {"id": 102, "name": "Alex"}, {"id": 103, "name": "David"}]
users_by_id = {user["id"]: user for user in users}

statuses = ["Pending", "Completed", "Pending", "Cancelled", "Completed", "Pending"]
counts = {}
for status in statuses:
    counts[status] = counts.get(status, 0) + 1
print(users_by_id[102]["name"], users_by_id[102] is users[1])
print(counts)
```

```text
Alex True
{'Pending': 3, 'Completed': 2, 'Cancelled': 1}
```

Create an index once, then look up users by ID repeatedly. This stores additional references and gives the lookup its own key-based route. Editing the found record also edits the original dictionary if both share it. The count loop makes one pass over statuses. `get(status, 0)` supplies zero on the first occurrence.

## 14. Hashability, hashing and equality

**L1 contract, L3 probing.** Hashing turns a value into an integer used to search a hash table. A hashable object has a hash that stays stable throughout its lifetime. Equal hashable objects must give equal hashes. Unequal objects can collide. A tuple containing a list is unhashable. An ordinary user-defined instance can be mutable and still hashable with the default identity-based equality and hash. If equality depends on fields, changing those fields can invalidate a key design. Classes that override equality without a compatible hash are typically unhashable.

**Original Example — Equivalent numeric keys.**

```python
data = {
    1: "integer",
    True: "boolean",
    1.0: "float",
    "1": "string"
}

print(len(data))
print(data[True])
print(data["1"])
```

```text
2
float
string
```

The first three keys compare equal and hash equally. Each following write replaces the value for that key. The text `"1"` remains a separate key. When business logic distinguishes Boolean and integer values, validate their types before using them as keys.

**Original Example — CPython collision.** Print calls show the two hash values and the equality result.

```python
print(hash(-1), hash(-2))
print(-1 == -2)
```

```text
-2 -2
False
```

CPython reserves `-1` as an error sentinel internally and maps that integer's hash to `-2`. Hashes for `str` and `bytes` are normally randomized across interpreter processes. Integer hashes follow numeric hashing rules and are generally deterministic. A hash is unsuitable as a durable identifier.

In CPython's open-addressed table, a lookup probes alternative slots after collisions. A previously deleted slot can lie before an existing key, so lookup continues past it. An unused slot can end an unsuccessful lookup. Insertion can reuse a deleted slot when the table has established that an equivalent key is absent. Exact probing and deleted-slot reuse depend on the implementation and build, including free-threaded builds. The Python language guarantees the equality and hash contract and dict insertion order. It leaves internal storage up to the implementation.

```mermaid
flowchart TD
    A["Hash the key"] --> B["Inspect a table slot"]
    B --> C{"Slot state?"}
    C -->|Equivalent key| D["Return the value"]
    C -->|Never used| E["Key is absent"]
    C -->|Collision or deleted| F["Probe another slot"]
    F --> B
```

## 15. Conditional statements and loops

**L1.** `if`, `elif` and `else` express mutually exclusive branches. `for` processes an iterable. `while` repeats while a condition holds, so something must eventually change the condition or end the loop. `break` exits the nearest loop, and `continue` starts its next iteration. A loop variable in the current scope can still hold a prior value. Initialize per-record state inside the correct loop.

**Original Example — Exercise 08 validation priority.** The checks and expected denials come from the learner's authorization loop. The table traces documented requests.

| Request | First applicable validation failure |
| ---: | --- |
| 1018 | Invalid user ID for Boolean `True` |
| 1022 | Inactive user before checking unknown resource or action |
| 1023 | User not found before checking unknown resource or action |
| 1024 | Unknown resource before unknown action |

Exercise 06 classifies invalid users and continues without adding them to accepted records. Exercise 07 validates an entire order before recording one rejection. An early `continue` inside the item loop only moves to the next item. Exercise 08 appends a denial and continues the outer request loop. The [nested order lookup](#19-time-and-space-complexity) uses `break` to finish the inner search after the first match. The learner also corrected `sub_total` versus `subtotal` in Exercise 07. A stale name can still resolve in Python because a loop does not create a separate scope. [Exercise 06 validation](../../exercises/phase-01-python-foundations/exercise-06-user-data-processing/README.md#task-2--validate-user-data) · [Exercise 07 corrections](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#learning-corrections) · [Exercise 08 audit table](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#normalized-requests-authorization-and-audit-logs)

## 16. Comprehensions

**L1.** A comprehension builds a new collection. A list expression keeps order. A set expression keeps unique elements. A dict comprehension computes a key and a value for each accepted source item. The filter decides which items make it into the result. The leading expression decides what to store. Keep a loop when several side effects or rules make a comprehension hard to read.

**Original Example — Consolidated assessment comprehension.** The mentor recovered the learner's original expression. Both versions below use the same revision fixture. The original assessment input is unavailable.

```python
numbers = [1, 2, 3, 4, 5, 6]
incorrect = {
    number * 2: (number + 1) * 2
    for number in numbers
}
print(incorrect)
```

```text
{2: 4, 4: 6, 6: 8, 8: 10, 10: 12, 12: 14}
```

The incorrect expression visits odd and even numbers because it has no filter. It doubles the key with `number * 2` and calculates `(number + 1) * 2` as the value. The task calls for each original even number as the key and its square as the value.

```python
numbers = [1, 2, 3, 4, 5, 6]
squares = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}
print(squares)
```

```text
{2: 4, 4: 16, 6: 36}
```

The condition `number % 2 == 0` selects even numbers. The key stays the original number and `number ** 2` calculates its square. [Assessment record](../../assessments/phase-01-python-foundations/lesson-03-language-fundamentals-assessment.md#consolidated-theory-assessment)

**Supplementary Example — List and set views of the same input.**

```python
numbers = [2, 1, 2, 4]
print([number * number for number in numbers if number % 2 == 0])
print(sorted({number for number in numbers if number % 2 == 0}))
```

```text
[4, 4, 16]
[2, 4]
```

The traversal normally requires O(n) time under bounded expression and average hashing costs. The new collection needs space for the output entries. Sorting for display is a separate step. Exercise 08 uses a comprehension to filter audit records and builds page lists from that result.

## 17. Packing and unpacking

**L2 syntax, L1 payload boundaries.** Commas can pack values into a tuple. Sequence unpacking assigns values in order. A starred target collects remaining items into a list. In a dict literal, `{**first, **second}` creates a shallow mapping, and the last value wins for duplicate keys.

**Original Example — Starred unpacking.**

```python
first, *middle, last = [10, 20, 30, 40, 50]
print(first, middle, last)
```

```text
10 [20, 30, 40] 50
```

**Reconstructed Example — Merging status and amount.** The original endpoint values are known, but the exact input dictionaries and code are unavailable.

```python
order = {"status": "pending", "amount": 100}
update = {"status": "completed"}
print({**order, **update})
```

```text
{'status': 'completed', 'amount': 100}
```

The nested values are still referenced after a shallow merge. A broad merge with a request payload also lets incoming keys overwrite fields the client should not control. The original flawed code, the learner's allowlisted correction, the expected results, and the targeted-copy option are recorded together. [Secure API data processing](../../interview-preparation/phase-01-python-foundations/lesson-03-interview-preparation.md#10-secure-backend-api-data-processing)

## 18. Structural pattern matching

**L2.** `match` compares a subject with patterns from top to bottom and runs the first match whose guard succeeds. A literal checks a value. A sequence pattern describes positions and shape. A mapping pattern checks required keys and can accept extra keys. A bare name captures a value, `_` is a wildcard, and `if` after a case is a guard. Ordinary conditionals check Boolean expressions. Patterns can also unpack data as part of recognizing its shape.

**Supplementary Example — Recognize known backend event shapes.** The historical matching example and assessment question were unavailable.

```python
events = [{"type": "post", "id": 3}, ["retry", 2], "stop", {"type": "post", "id": True}]
for event in events:
    match event:
        case {"type": "post", "id": post_id} if type(post_id) is int and post_id > 0:
            print("post", post_id)
        case ["retry", attempts]:
            print("retry", attempts)
        case "stop":
            print("stop")
        case _:
            print("unrecognized")
```

```text
post 3
retry 2
stop
unrecognized
```

The guard holds the exercise's strict positive integer rule. A recognized structure still needs schema and authorization checks as appropriate. A sequence pattern can match an appropriate sequence of another type, such as a tuple. Python excludes strings, bytes, and bytearrays from sequence patterns.

## 19. Time and space complexity

**L1 analysis, L3 implementation details.** Big O describes an upper bound on growth as input size grows. Use the size of the relevant collection or collections. O(1) is constant, O(log n) grows by repeated shrinking, O(n) follows the input, O(n log n) is linearithmic, and O(n²) is quadratic. Average case needs a model for expected inputs or hash behavior. Worst case allows adverse inputs. Amortized cost spreads occasional costly operations across a sequence of operations.

Input space already exists. Auxiliary space is the extra working memory. State whether the result is included when quoting additional space. Printing each of U × O results can use constant working space when output is streamed and each printed item is bounded. Storing every pair adds O(U × O) space. A transformed list over n items adds O(n) output space. A running total normally uses one accumulator, assuming bounded numeric size.

**Original Example — Running transaction total.** The dataset and total are supplied. The loop is a runnable transcription of the running-total method.

```python
transactions = [500, 1500, 2000, 800]
total = 0
for amount in transactions:
    total += amount
print(total)
```

```text
4800
```

**Original Example — Binary search progression.** The source numbers, target and checked values are supplied. The loop renders the documented trace.

```python
numbers = [10, 20, 30, 40, 50, 60, 70, 80]
target = 70
low, high = 0, len(numbers) - 1
visited = []
while low <= high:
    mid = (low + high) // 2
    visited.append(numbers[mid])
    if numbers[mid] == target:
        break
    if numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print(" → ".join(str(value) for value in visited))
```

```text
40 → 60 → 70
```

The input must be sorted using the same ordering as the comparison. Start at the middle. Each comparison leaves at most half of the remaining positions. This table counts midpoint probes, not every Python comparison operator. The search itself can use O(1) working space with bounds. The displayed trace stores O(log n) extra values.

| Elements | Maximum midpoint probes |
| ---: | ---: |
| 10 | 4 |
| 100 | 7 |
| 1,000 | 10 |
| 10,000 | 14 |
| 1,000,000 | 20 |

```mermaid
flowchart LR
    A["Middle value 40"] -->|Target is larger| B["Middle value 60"]
    B -->|Target is larger| C["Middle value 70"]
    C -->|Target found| D["Stop"]
```

| Operation | Time under the stated assumptions | Extra space or qualification |
| --- | --- | --- |
| List indexing | O(1) | No new container |
| List or tuple membership | O(n) | May stop early |
| List append or end pop | Amortized O(1) | A resize can cost O(n) |
| List insert or pop at front | O(n) | Shifts references |
| List slice of k items or full copy | O(k) or O(n) | O(k) or O(n) new references |
| Set membership or dict lookup | Average O(1), worst O(n) | Assumes bounded hashing and equality costs |
| Search dict values | O(n) | Values are not indexed by value |
| Set union | Average O(a + b) | Up to O(a + b) output space |
| Set intersection | Average O(min(a, b)) for two sets in CPython | Output at most the smaller set |
| Set difference `A - B` | Average O(len(A)) for built-in sets in CPython | O(len(A)) output space upper bound |
| Sort n items | Best O(n) for suitably ordered input in CPython, worst O(n log n) | CPython can use O(n) temporary space |
| Binary search | O(log n) | O(1) working space iteratively without trace |

For built-in sets, CPython can scan `A` and check membership in `B`. When `B` is small enough relative to `A`, CPython can copy `A` and remove members found in `B`. The average O(len(A)) bound assumes ordinary hashing, bounded hash and equality costs, and set tables with capacity proportional to their live entries. Collisions and sparse tables left by deletions can increase the work. This bound describes CPython's implementation of `A - B`. Processing an arbitrary iterable with `A.difference(iterable)` can also require walking that input.

Sorting is stable. `list.sort()` mutates its list and returns `None`. `sorted()` builds a new list and can consume other iterables. CPython's adaptive Timsort-family implementation can process suitably ordered input in O(n) in the best case, such as one already ascending run. Its worst case is O(n log n). These bounds assume bounded comparison costs. For first-in, first-out (FIFO) queues, `collections.deque` offers approximately O(1) operations at either end. Repeated `list.pop(0)` shifts the remaining references.

### Recovered order-to-user scenario

**Original Example — User records and matching order.** The mentor supplied the original user lookup data.

```python
users = [
    {"id": 101, "name": "John"},
    {"id": 102, "name": "Alex"},
    {"id": 103, "name": "David"},
]
```

The original orders matched **John → David → Alex** in that order. The original order amounts are unavailable. The two-order fixture below is a separate runtime demonstration.

**Original Example — Nested order scan and user index.** The two original loop bodies are retained. The small fixture only verifies their common output. U denotes users and O denotes orders.

```python
users = [{"id": 101, "name": "John"}, {"id": 102, "name": "Alex"}]
orders = [{"user_id": 102, "amount": 100}, {"user_id": 999, "amount": 20}]

for order in orders:
    for user in users:
        if order["user_id"] == user["id"]:
            print(user["name"], order["amount"])
            break

users_by_id = {
    user["id"]: user
    for user in users
}

for order in orders:
    user = users_by_id.get(order["user_id"])

    if user is not None:
        print(user["name"], order["amount"])
```

```text
Alex 100
Alex 100
```

The scan stops on the first matched user. The indexed version builds the dictionary before the order loop and stores references to existing user dictionaries. For equivalence, assume unique user IDs. Rebuilding the dictionary inside the order loop loses the benefit.

| Approach | Time | Extra space |
| --- | --- | --- |
| Nested scan | O(U × O) worst case | O(1) |
| Index then lookup | O(U + O) average | O(U) |
| Index then lookup with pathological collisions | O(U² + U × O) worst case | O(U) |

For 100,000 users and 500,000 orders the scan can make up to 50 billion comparisons. The indexed approach performs about 600,000 conceptual insertions and lookups. These are theoretical counts. Timing and actual speed depend on input, hash behavior, memory and the rest of the system. Severe hash collisions can affect both index construction and queries. Treat field lengths, integer sizes and hash costs as bounded when using these simplified bounds.

```mermaid
flowchart LR
    A["100000 users"] --> B["Build user index once"]
    B --> C["Reuse index for each order"]
    D["500000 orders"] --> C
```

For large database-backed inputs, SQL (Structured Query Language) joins can match related rows before transfer. A database planner can choose a join strategy and use indexes based on predicates, data distribution, and costs. Filter, aggregate and paginate in the database when that avoids moving and retaining unnecessary rows. Ensure a deterministic sort for pagination. [Exercise 08 backend comparison](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#backend-lookup-trade-off)

## Common Mistakes and Corrections

These are evidenced learning corrections, grouped by their effect. The records preserve the error patterns where the exact first answer was unavailable.

| Mistake | Correction and why it matters |
| --- | --- |
| Predicting division toward zero and the wrong remainder | Trace the floor quotient and rebuild the dividend from the quotient and remainder. This keeps pagination and index arithmetic predictable. |
| Hardcoding `Rohn` | Transform the source suffix. New input names then still work. |
| Predicting that `25.0` is an integer instance or accepting a Boolean ID or quantity | Equality is a value comparison. Use the strict type expected by the schema before a range check or a dictionary lookup. |
| Treating all immutable objects as hashable or all mutable objects as unhashable | Use the hash and equality contract. A tuple can contain an unhashable list, while identity-based instances can be mutable and hashable. |
| Treating a frozenset as ordered or using a set as the ordered result | Use the set for membership and an output list for first-seen order. Add processed values to the set so duplicates are detected. |
| Treating assignment as copying, slicing as deep copying, or two separate outer dictionaries as identical | Trace which names and containers share which nested objects. Copy mutable parts at the boundary. |
| Dropping zero, False or None through a truthiness default | Check presence or use an explicit default for a missing key. Validate the supplied value separately. |
| Continuing the wrong loop or reusing a stale subtotal variable | Use the outer request or order loop for whole-record decisions. Initialize the correct accumulator for every record. |
| Mixing a comprehension's filter and stored value | Decide whether to keep the record first. Then calculate the key and value. |
| Repeated scans, rebuilding an index, or omitting the build worst case | Build one index and include its time and space in the comparison. Distinguish catalogue entries from all per-user stored entries. |
| Explaining CPython dict collisions as chaining or stopping at a deleted slot | Use the probing model. Lookup continues past a deleted slot. Insertion can reuse it only after checking for an existing equal key. |
| Adding a remainder directly or omitting slice costs | A positive remainder needs one extra page. Count the references copied into each page. |

The mass assignment example is a studied risk. The provided learner solution is an allowlisted correction. Earlier scores and verified exercise outcomes are recorded separately. [Theory assessment](../../assessments/phase-01-python-foundations/lesson-03-language-fundamentals-assessment.md) · [Interview preparation](../../interview-preparation/phase-01-python-foundations/lesson-03-interview-preparation.md)

## Takeaways and practice

Normalize at a defined boundary. Preserve meaningful explicit values. Keep request fields, business permissions and output records separate. Choose a data structure for the operation that repeats. Keep money exact at input and apply a declared rounding stage. Trace copied references before mutating them. For complexity, count both the work of building the index and the memory of the results.

| Completed exercise | Application |
| --- | --- |
| [06 — User Data Processing and Validation](../../exercises/phase-01-python-foundations/exercise-06-user-data-processing/README.md#verified-results-and-completion) | Registration input, email validation and duplicate detection, priority, index and summary |
| [07 — E-commerce Order and Invoice Processing](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#verified-results-and-completion) | Product pricing, exact invoices, discounts, GST, pagination and copying |
| [08 — Role-Based Permissions and API Event Processing](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#verified-results-and-completion) | Multiple roles, authorization, ordered audits, summary, filtering and pagination |

## Technical references

These are offline reference pointers. The 2026-12-15 documentation pass used the local interpreter. External pages and source were not fetched during this pass.

| Reference | Version and use |
| --- | --- |
| [Python standard types](https://docs.python.org/3.14/library/stdtypes.html) | Python 3.14. Numeric types, strings, collections, dict order and integer string conversions |
| [Python expressions](https://docs.python.org/3.14/reference/expressions.html) | Python 3.14. Arithmetic, precedence, Boolean operations, unpacking expressions and comprehensions |
| [Python data model](https://docs.python.org/3.14/reference/datamodel.html) | Python 3.14. Equality, identity and hash contracts |
| [Floating-point arithmetic](https://docs.python.org/3.14/tutorial/floatingpoint.html) · [math.isclose](https://docs.python.org/3.14/library/math.html#math.isclose) | Python 3.14. Representation and tolerance |
| [decimal](https://docs.python.org/3.14/library/decimal.html) · [copy](https://docs.python.org/3.14/library/copy.html) | Python 3.14. Decimal context, rounding and copying |
| [Compound statements](https://docs.python.org/3.14/reference/compound_stmts.html) · [PEP 634](https://peps.python.org/pep-0634/) | Python 3.14 reference and the Python 3.10 pattern-matching specification |
| [Sorting HOWTO](https://docs.python.org/3.14/howto/sorting.html) · [deque](https://docs.python.org/3.14/library/collections.html#collections.deque) | Python 3.14. Ordering and queue operations |
| [CPython dictobject.c](https://github.com/python/cpython/blob/v3.14.9/Objects/dictobject.c) · [CPython longobject.c](https://github.com/python/cpython/blob/v3.14.9/Objects/longobject.c) · [CPython listobject.c](https://github.com/python/cpython/blob/v3.14.9/Objects/listobject.c) · [CPython setobject.c](https://github.com/python/cpython/blob/v3.14.9/Objects/setobject.c) | CPython 3.14.9 source locations for probing, integer storage and hashing, list growth and sorting, and set difference |
| [PostgreSQL 18 numeric types](https://www.postgresql.org/docs/18/datatype-numeric.html) · [ECMAScript Number.MAX_SAFE_INTEGER](https://tc39.es/ecma262/#sec-number.max_safe_integer) | External specifications for database and JavaScript boundary checks |

## Verification

On 2026-12-15, an inline verifier using the existing `.venv/bin/python -E -B -` on CPython 3.14.9, macOS arm64, ran the Python blocks independently. All 29 theory outputs and 4 interview outputs matched exactly. All 18 extra assertions on behavior and score arithmetic passed. These are documentation checks. The mentor assessments and earlier exercise test runs are separate records. The [progress record](../../PROGRESS.md) tracks completion and mentor review.

Six Mermaid flowcharts passed local checks of nodes and edges. A Mermaid parser and renderer were unavailable.

For the mentor follow-up, six focused Python outputs matched and the recovered three-user fixture was checked separately with the same interpreter. The two added flowcharts passed local checks of node, edge, and branch structure. Mermaid rendering was unavailable.
