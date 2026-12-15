# Lesson 3 interview preparation — Python Language Fundamentals

The learner completed all ten questions with the ChatGPT mentor and passed at **94.5/100 (94.5%)**. No further interview assessment is required. Topic titles summarize the documented questions. The supplied code and datasets are preserved here or linked at their canonical location. The verbatim question wording, learner answers and follow-up transcripts were unavailable except for the supplied code and outcome evidence. The interview answers below explain the corrections for revision.

| Question | Score | Preserved feedback |
| --- | ---: | --- |
| 1. Mutability and hashability | 8/10 | Mentor feedback covers mutability, the equality and hash contract, and backend uses. |
| 2. Assignment, shallow copying and deep copying | 9/10 | Separate outer dictionaries were described as the same object. |
| 3. Backend data structure selection | 9.5/10 | Mentor feedback covers dict insertion order, duplicate values, and deque removal. |
| 4. Financial calculations and Decimal | 9.5/10 | Mentor feedback covers precision and scale, decimal limits, and integer minor units. |
| 5. Truthiness and default values | 10/10 | Full credit. |
| 6. Strict type checking and validation | 9.5/10 | Predicted that `isinstance(25.0, int)` would return True. |
| 7. Dictionary keys and hash collisions | 9.5/10 | Did not distinguish deleted slots during lookup and insertion. |
| 8. Performance optimization and SQL JOIN | 9.5/10 | Omitted dictionary construction from the pathological worst case. |
| 9. String normalization and duplicate detection | 10/10 | Full credit for the supplied email solution. |
| 10. Secure backend API data processing | 10/10 | Full credit for the supplied allowlisted update. |
| **Total** | **94.5/100** | **Passed** |

The follow-up feedback for Questions 1, 3, and 4 records the mentor's revision points. Exact point allocations for those questions are unavailable.

## 1. Mutability and hashability

**Interview answer.** Mutability answers whether an object can change. Hashability answers whether an object can be used in a hash table with a stable hash and consistent equality. Equal hashable objects must hash equally. A tuple with a list inside is immutable at the slot level and unhashable because the list cannot be hashed. An ordinary mutable user-defined object with default identity equality and hashing can be hashable.

**Mentor-supplied feedback.** Mutability alone does not determine hashability. Equal hashable objects must have equal hashes. Explain how those rules apply to caching, deduplication, and permission checking. Cache keys and permission pairs need stable keys. For deduplication, decide what makes records equal before choosing a key. [Tuple with nested list](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#11-tuples) · [Hash contract](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#14-hashability-hashing-and-equality)

## 2. Assignment shallow copying and deep copying

**Original Example — Interview copy trace.** The supplied code is intact. The trailing prints expose the final state.

```python
import copy

a = {"roles": ["admin", "editor"]}

b = a
c = a.copy()
d = copy.deepcopy(a)

c["roles"].append("viewer")
print(a is b, a is c, a["roles"] is c["roles"], a["roles"] is d["roles"])
print(a["roles"], d["roles"])
```

```text
True False True False
['admin', 'editor', 'viewer'] ['admin', 'editor']
```

**Interview answer.** `b = a` binds a second name to the same dictionary. `c` has its own dictionary but reuses the roles list, so adding viewer through `c` affects `a` and `b`. `d` has separate nested mutable data for this object graph. The learner lost one point for describing the separate outer dictionaries as the same object.

**Backend use.** A shallow copy suffices when edits replace top-level fields or all shared values will stay unchanged. Copy nested fields when you plan to mutate them. Deep copying costs time and memory and typically preserves sharing within a single copied graph. Exercise 07 needed one list per order. [Exercise 07 correction](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#shared-item-list-correction)

## 3. Backend data structure selection

**Interview answer.** Choose by the operations and guarantees the use case needs.

| Structure | Use | Why |
| --- | --- | --- |
| List | Ordered audit rows, indexed pages | Preserves duplicates, has constant-time indexing, supports slicing, scans for membership |
| Tuple | Permission pairs, fixed records | Ordered, fixed slots, conditionally hashable, scans for membership |
| Set | Blocklists or processed IDs | Unique hashable members and average constant-time membership |
| Dict | Find a normalized user by ID | Insertion order, one value per hashable key, average constant-time access |
| Deque | First-in, first-out work queue | Fast removal from the left. Indexed access near the middle is slower. |

**Mentor-supplied feedback.** Dictionary insertion order is a language guarantee from Python 3.7 onward. Keys are unique and values can be duplicated. For first-in, first-out (FIFO) work, a deque's `popleft()` generally avoids the reference shifts of `list.pop(0)`.

An index costs additional memory. It can reuse record references, which is useful when the records will be read. Keep a list alongside a set when the output needs first-seen order. Application example from the lesson uses blocked IDs to compare scans and set membership. [Blocked-user scenario](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#12-sets-and-frozensets) · [Operation costs](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#19-time-and-space-complexity)

## 4. Financial calculations and Decimal

**Interview answer.** Most decimal fractions are approximate in binary floating point. Construct Decimal from strings for exact decimal input. A Decimal created from a float carries over the stored binary approximation. Apply an explicit policy for quantizing, and agree whether to round at each line or on the total. Half-even picks the even last digit on a tie. Half-up rounds a tie away from zero. A Decimal context still has finite arithmetic precision and can raise for extreme calculations.

**Mentor-supplied feedback.** In `DECIMAL(10, 2)`, precision 10 is the total number of digits and scale 2 is the number of fractional digits. That leaves eight whole digits, for a maximum positive finite value of `99999999.99`. Python Decimal arithmetic is subject to its context precision and rounding rules. A database decimal column also has a finite range and scale, so assignment can require rounding or reject an out-of-range value. Integer minor units such as cents or paisa are another valid representation and still need a rounding policy for fractional minor units. Use the original `149.99 × 3` invoice to explain why the chosen rounding stage matters. [Guided invoice and Decimal construction](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#4-decimal-and-financial-calculations)

## 5. Truthiness and default values

**Interview answer.** `payload.get("age") or 18` changes zero to 18, and the analogous expression for `is_active` replaces False with True. Check key membership or use `payload.get("age", 18)` and `payload.get("is_active", True)`. These default only when the key is absent. An explicit `None` stays `None`. Then apply the schema.

**Backend use.** A profile patch can keep zero, False, or null according to the contract. Truthiness is useful when the contract really treats those values as absent. [Original payload and both corrections](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#6-logical-operators-and-short-circuit-evaluation)

## 6. Strict type checking and validation

**Interview answer.** In the supplied dataset `[25, True, False, 25.0, "25", None]`, `isinstance(value, int)` is True for the first three entries because bool inherits from int. The prediction for `25.0` was corrected to False. Equality with an integer does not change the float's type. For the age contract use `type(value) is int and 18 <= value <= 65`.

**Backend use.** Guard types before comparing bounds, checking an ID, or counting a request. Once `True` or `1.0` is used as a lookup key, it can compare equal to `1`. Convert only according to the accepted input policy. [Runnable type example](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#7-type-conversion-and-type-checking) · [Original age condition](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#5-booleans-and-truthiness)

## 7. Dictionary keys and hash collisions

**Interview answer.** `1`, `True` and `1.0` compare equal and share a hash. They represent one key in the example. The last numeric value assigned is `"float"`. `"1"` is separate. Hash collisions between unequal keys are possible. CPython probes another table slot and checks equality to decide if it has found the key.

**Follow-up preserved in the feedback.** What happens at a deleted slot? Lookup continues because the key may appear later in the probe sequence. Insertion may reuse a deleted slot after determining that an equivalent key is absent. The deduction was for failing to distinguish these cases. Probe details are CPython internals. [Original dictionary and collision examples](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#14-hashability-hashing-and-equality)

## 8. Performance optimization and SQL JOIN

**Interview answer.** With U users and O orders, repeated scanning takes O(U × O) worst-case time and O(1) working space for streamed output. Build a dict once to get O(U + O) average time and O(U) extra space. Include O(U²) for building an index with pathological collisions and O(U × O) for pathological lookups, giving O(U² + U × O). The learner omitted the build term initially.

With 100,000 users and 500,000 orders, up to 50 billion comparisons versus about 600,000 insertions and lookups are conceptual counts. The dict holds references to the user records. In a database-backed service, a SQL JOIN can move matching into the database. A planner may use indexes, a hash join, or another plan. Filter, aggregate and paginate there where it reduces transferred data and application memory. Deterministic order matters when paging. [Original nested and indexed loops](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#19-time-and-space-complexity)

## 9. String normalization and duplicate detection

**Interview answer.** `strip()` trims surrounding whitespace by default, `replace()` changes matching substrings in the result, and `lower()` produces lowercase text. `casefold()` supports caseless Unicode comparison, including the supplied Straße/STRASSE example. The input string is immutable. For case-insensitive email handling under the lesson's policy, strip and lowercase it, skip blanks and seen addresses, add each fresh address to the set, and append it to the list.

**Preserved learner answer.** The exact seven input emails, variables, loop and output are stored with the runnable example. The set provides membership and the list keeps first-occurrence order. Missing `seen.add()` or returning the set would miss part of the requirement. [Original learner implementation and dataset](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#12-sets-and-frozensets) · [Original Unicode comparisons](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#8-strings-and-immutability)

## 10. Secure backend API data processing

**Interview question evidence.** The supplied flawed implementation and learner answer appear below. The flaw is part of the interview exercise. The supplied learner solution addresses it for the documented input.

**Original Example — Reviewed merge and shared roles.**

```python
existing_user = {
    "id": 101,
    "name": "John",
    "email": "john@gmail.com",
    "is_active": True,
    "roles": ["viewer"]
}

payload = {
    "id": 999,
    "name": "  John Smith  ",
    "is_active": False,
    "email": None
}

updated_user = {**existing_user, **payload}

updated_user["roles"].append("editor")

print(updated_user)
print(existing_user)
```

```text
{'id': 999, 'name': '  John Smith  ', 'email': None, 'is_active': False, 'roles': ['viewer', 'editor']}
{'id': 101, 'name': 'John', 'email': 'john@gmail.com', 'is_active': True, 'roles': ['viewer', 'editor']}
```

The merge accepts every payload key and the later `id` wins. This is **mass assignment**, which gives a caller control of a field outside the intended update contract. The code also accepts an unnormalized name. The resulting dictionary and original dictionary both hold the same nested roles list, so the append mutates both. Allowlist permitted input fields and isolate any nested mutable data you will edit.

**Original Example — Learner's corrected update.**

```python
import copy

existing_user = {
    "id": 101,
    "name": "John",
    "email": "john@gmail.com",
    "is_active": True,
    "roles": ["viewer"],
}

payload = {
    "id": 999,
    "name": "  John Smith  ",
    "is_active": False,
    "email": None,
}

updated_user = copy.deepcopy(existing_user)

if "name" in payload:
    updated_user["name"] = payload["name"].strip()

if "email" in payload:
    updated_user["email"] = payload["email"]

if "is_active" in payload:
    updated_user["is_active"] = payload["is_active"]

updated_user["roles"].append("editor")

print(updated_user)
print(existing_user)
```

```text
{'id': 101, 'name': 'John Smith', 'email': None, 'is_active': False, 'roles': ['viewer', 'editor']}
{'id': 101, 'name': 'John', 'email': 'john@gmail.com', 'is_active': True, 'roles': ['viewer']}
```

The learner's solution allows only `name`, `email` and `is_active` from the payload. It applies name normalization and preserves explicit None and False. The ID stays 101. The deep copy separates the nested roles for this input. This assumes the permitted values have already passed type and domain validation, including whether null is allowed. The role append represents a separately permitted server-side decision in this example. In a production API, enforce authorization for the caller, target user and field or role change separately. Copying protects references and field allowlisting defines which fields can enter this update.

```mermaid
flowchart TD
    P["Incoming update payload"] --> A["Allowlist fields the endpoint accepts"]
    A --> V{"Are the supplied values valid?"}
    V -->|No| R["Reject the update"]
    V -->|Yes| C{"May this caller change these fields on this record?"}
    C -->|No| R
    C -->|Yes| I["Copy the record and isolate mutable data to be changed"]
    I --> U["Apply permitted changes to the isolated record"]
```

**Original Example — Targeted-copy option.** The supplied expression is unchanged. The small outer dictionary makes the example runnable.

```python
existing_user = {"id": 101, "roles": ["viewer"]}
updated_user = {
    **existing_user,
    "roles": existing_user["roles"].copy()
}
updated_user["roles"].append("editor")
print(existing_user["roles"], updated_user["roles"])
```

```text
['viewer'] ['viewer', 'editor']
```

Targeted copying is sufficient when the roles list contains immutable strings and all other shared mutable fields will stay untouched. A deeper graph with several nested mutations may need explicit copies at more than one level or a deep copy. The mentor verified the learner's final solution by code inspection. The local documentation verification is a separate run, not an interview reassessment.

## Related records

[Lesson 3 notes](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md) · [Theory and practical assessment](../../assessments/phase-01-python-foundations/lesson-03-language-fundamentals-assessment.md)
