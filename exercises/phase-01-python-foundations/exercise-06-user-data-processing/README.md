# Exercise 06 — User Data Processing and Validation

## Exercise details

- Phase: 01 — Python Foundations
- Lesson: 03 — Python Language Fundamentals
- Exercise: 06
- Difficulty: Intermediate
- Type: Independent practical coding
- Estimated duration: 45–60 minutes
- Dependencies: None

Use [main.py](main.py) to write your implementation. It contains the input dataset.

## Objective

Simulate a backend application that receives user records from an external system. Some fields have the wrong format.

Normalize, validate, group, and summarize the incoming records. Choose efficient data structures and keep the original input unchanged.

## Concepts being practiced

- Integers
- Booleans and truthiness
- Logical operators
- Short-circuit evaluation
- Type conversion
- Strings and string methods
- None
- Lists
- Sets
- Dictionaries
- Hash-based membership checking
- Conditions and loops
- List and dictionary comprehensions
- Mutability and object references
- Data structure selection
- Time and space complexity

This exercise intentionally does not cover every topic from Lesson 03. Additional exercises will cover the remaining topics.

## Input dataset

```python
users = [
    {
        "id": 101,
        "name": "  John Doe  ",
        "email": "  JOHN@GMAIL.COM ",
        "age": "25",
        "is_active": True
    },
    {
        "id": 102,
        "name": "Alex Smith",
        "email": "alex@gmail.com",
        "age": 30,
        "is_active": False
    },
    {
        "id": 103,
        "name": "   ",
        "email": "david@gmail.com",
        "age": 22,
        "is_active": True
    },
    {
        "id": 104,
        "name": "Michael",
        "email": None,
        "age": 28,
        "is_active": True
    },
    {
        "id": 105,
        "name": "Sarah",
        "email": "sarah@gmail.com",
        "age": "17",
        "is_active": True
    },
    {
        "id": 106,
        "name": "John",
        "email": "john@gmail.com",
        "age": 27,
        "is_active": True
    },
    {
        "id": 107,
        "name": "Emma",
        "email": "  EMMA@GMAIL.COM  ",
        "age": "24",
        "is_active": True
    },
    {
        "id": 108,
        "name": "Robert",
        "email": "robertgmail.com",
        "age": 35,
        "is_active": True
    },
    {
        "id": 109,
        "name": "William",
        "email": "william@gmail.com",
        "age": None,
        "is_active": True
    },
    {
        "id": 110,
        "name": "Sophia",
        "email": "sophia@gmail.com",
        "age": 65,
        "is_active": False
    }
]
```

## Application flow

Incoming user records → Normalize data → Validate data → Check duplicate emails → Categorize accepted and rejected users → Extract active and inactive users → Create user lookup → Generate summary.

```mermaid
flowchart TD
    input["Incoming user records"] --> normalize["Normalize data"]
    normalize --> validate["Validate data"]
    validate --> duplicates["Check duplicate emails"]
    duplicates --> categorize["Group accepted and rejected users"]
    categorize --> activity["Extract active and inactive user IDs"]
    activity --> lookup["Create user lookup"]
    lookup --> summary["Generate summary"]
```

## Functional requirements

### Task 1 — Normalize user data

For every incoming user:

- Preserve the original ID.
- Remove leading and trailing whitespace from valid string names.
- Remove leading and trailing whitespace from valid string emails and convert them to lowercase.
- Convert valid integer strings into integers.
- Preserve the original active status.
- Handle invalid field types without crashing.
- Do not modify the original input list or its dictionaries.

Example normalized record:

```python
{
    "id": 101,
    "name": "John Doe",
    "email": "john@gmail.com",
    "age": 25,
    "is_active": True
}
```

### Task 2 — Validate user data

Apply validation rules in the following priority order:

| Priority | Validation rule | Rejection reason |
|---|---|---|
| 1 | Name must be a non-empty string after normalization | Invalid name |
| 2 | Email must be a non-empty string after normalization | Missing email |
| 3 | Email must contain exactly one @, non-empty text on both sides and no whitespace | Invalid email |
| 4 | Age must be an integer or a valid integer string | Invalid age |
| 5 | Age must be between 18 and 65, inclusive | Age out of range |
| 6 | Active status must be a boolean | Invalid active status |
| 7 | Email must not belong to an already accepted user | Duplicate email |

Additional rules:

- If a record fails multiple validations, record only the first rejection reason.
- Assume every record contains all required keys.
- Assume IDs are valid, unique integers.
- Reject boolean and floating-point age values.
- String ages may contain decimal digits with optional surrounding whitespace.
- For this exercise, restrict string ages to ASCII decimal digits.
- Inactive users are valid if they satisfy all other validation rules.
- Email validation is intentionally simplified and is not production-grade.
- Lowercasing the entire email address is an exercise-specific normalization policy.

### Task 3 — Efficient duplicate detection

- Detect duplicates using normalized email addresses.
- Accept the first valid user with a particular email.
- Reject subsequent valid users with the same email.
- Rejected users must not reserve their email addresses.
- Preserve the original processing order.
- Use an efficient data structure for membership checking.
- Do not repeatedly scan the accepted users list.

### Task 4 — Categorize users

Create the following collections:

```python
accepted_users = []
rejected_users = []
```

Accepted users must contain their complete normalized data.

Rejected users must contain their original ID and first rejection reason.

Example:

```python
{
    "id": 103,
    "reason": "Invalid name"
}
```

### Task 5 — Extract active and inactive users

Create:

- active_user_ids
- inactive_user_ids

Use list comprehensions.

Include only accepted users and preserve their processing order.

### Task 6 — Create an efficient user lookup

Create a dictionary named users_by_id using a dictionary comprehension.

Each key must be a user ID, and each value must reference the corresponding normalized accepted user dictionary.

Do not create unnecessary copies of accepted user dictionaries.

Example usage:

```python
print(users_by_id.get(101))
print(users_by_id.get(999))
```

Expected output:

```text
{'id': 101, 'name': 'John Doe', 'email': 'john@gmail.com', 'age': 25, 'is_active': True}
None
```

### Task 7 — Generate a summary report

Create a dictionary named summary containing:

- total_users
- accepted_users
- rejected_users
- active_users
- inactive_users
- duplicate_users

Calculate every value dynamically.

The duplicate_users count must represent records rejected specifically with the reason "Duplicate email".

Do not hardcode counts.

Print the accepted users, rejected users, active user IDs, inactive user IDs, user lookup examples and summary.

The exact formatting of printed output is not important, provided the values and collection structures are correct.

## Expected results

### Accepted users

```python
[
    {
        "id": 101,
        "name": "John Doe",
        "email": "john@gmail.com",
        "age": 25,
        "is_active": True
    },
    {
        "id": 102,
        "name": "Alex Smith",
        "email": "alex@gmail.com",
        "age": 30,
        "is_active": False
    },
    {
        "id": 107,
        "name": "Emma",
        "email": "emma@gmail.com",
        "age": 24,
        "is_active": True
    },
    {
        "id": 110,
        "name": "Sophia",
        "email": "sophia@gmail.com",
        "age": 65,
        "is_active": False
    }
]
```

### Rejected users

```python
[
    {"id": 103, "reason": "Invalid name"},
    {"id": 104, "reason": "Missing email"},
    {"id": 105, "reason": "Age out of range"},
    {"id": 106, "reason": "Duplicate email"},
    {"id": 108, "reason": "Invalid email"},
    {"id": 109, "reason": "Invalid age"}
]
```

### Active and inactive users

```python
active_user_ids = [101, 107]

inactive_user_ids = [102, 110]
```

### Summary

```python
{
    "total_users": 10,
    "accepted_users": 4,
    "rejected_users": 6,
    "active_users": 2,
    "inactive_users": 2,
    "duplicate_users": 1
}
```

## Edge cases

The learner's implementation must handle the following cases without crashing.

| Test case | Expected behavior |
|---|---|
| Empty input list | All summary counts are zero |
| Name is None | Invalid name |
| Name contains only spaces | Invalid name |
| Name is an integer | Invalid name |
| Age is "abc" | Invalid age |
| Age is an empty string | Invalid age |
| Age is True | Invalid age |
| Age is 25.5 | Invalid age |
| Age is " 25 " | Accept if other fields are valid |
| Age is 18 | Accept if other fields are valid |
| Age is 65 | Accept if other fields are valid |
| Age is 66 | Age out of range |
| Age is 0 | Age out of range |
| Age is None | Invalid age |
| Email is None | Missing email |
| Email contains only spaces | Missing email |
| Email is an integer | Missing email |
| Email is "@gmail.com" | Invalid email |
| Email is "john@" | Invalid email |
| Email is "john@@gmail.com" | Invalid email |
| Email contains internal whitespace | Invalid email |
| Duplicate email with different capitalization | Duplicate email |
| Active status is False | Accept as inactive |
| Active status is "True" | Invalid active status |
| Active status is 1 | Invalid active status |
| Invalid user followed by valid user with the same email | Accept the valid user |
| Multiple invalid fields | Record only the first rejection reason |
| Original input inspected after processing | Original input remains unchanged |
| Accepted user accessed through users_by_id | Same dictionary object as in accepted_users |

These edge cases will be used for tests after you finish the implementation.

## Technical constraints

- Use only Python concepts studied so far.
- Do not use external libraries or frameworks.
- Do not use custom functions.
- Do not use classes.
- Do not use exception handling.
- Do not modify the original input records.
- Do not hardcode output values or user IDs in the processing logic.
- Use efficient duplicate detection.
- Preserve accepted and rejected user order.
- Use comprehensions wherever explicitly required.
- Keep the implementation readable and beginner-friendly.

## Complexity questions

Leave these questions unanswered in README.md.

After implementing the solution, the learner must explain:

1. What is the time complexity of processing all users?
2. What is the time complexity of duplicate detection per user?
3. What is the time complexity of creating the user lookup dictionary?
4. What is the total expected time complexity?
5. What is the total additional space complexity?
6. Why was each data structure selected?

Assume n incoming records and bounded field lengths for the primary complexity calculation.

## Evaluation criteria

| Evaluation area | Marks |
|---|---:|
| Data normalization | 15 |
| Data validation | 20 |
| Duplicate detection | 15 |
| Accepted and rejected user processing | 10 |
| Comprehensions and user lookup | 10 |
| Summary generation | 10 |
| Edge cases | 10 |
| Time and space complexity | 5 |
| Readability and original data preservation | 5 |
| Total | 100 |

## Run the exercise

Run this command from the repository root.

```bash
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-06-user-data-processing/main.py
```

## Completion criteria

- Complete all seven functional tasks.
- Match the expected output.
- Handle the documented edge cases.
- Keep the original input list and its dictionaries unchanged.
- Answer all six complexity questions.
- Complete code review with ChatGPT.
- Pass the automated tests once they are created.

Automated tests will be added after you complete the implementation and code review.

## Scope clarification and known limitations

The mentor approved these scope limits after implementation and independent review. They clarify the scope used to assess the exercise. The original requirements above are preserved.

- Incoming field lengths are bounded. ASCII decimal age strings are assumed to be within Python's supported integer conversion length. The review reproduced a `ValueError` at `int()` with an age string above the interpreter's limit. That case is outside this exercise's scope. Defensive handling of oversized inputs will be revisited during exception handling and backend request validation.
- Incoming records contain JSON-compatible values. Incorrect JSON-compatible field types still receive the rejection reason required by the original validation rules. Bytes, arbitrary Python objects, and custom serialization are outside this exercise's scope. The review reproduced a `TypeError` when the diagnostic JSON output tried to show a bytes email before validation.
- The README gives user 101's age as `"25"`. The implementation uses `" 25 "`. Both normalize to integer `25` and produce the same final results. The script's version also demonstrates whitespace removal.

## Run the automated tests

Run this command from the repository root with the existing virtual environment.

```bash
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-06-user-data-processing/test_main.py
```

ChatGPT wrote the test suite because formal test writing, functions, and exception handling have not yet been taught. The learner wrote and revised the implementation. The tests use the Python syntax tree (AST) to replace the input dataset in memory. This lets them run the same script with different records. This is a temporary learning technique. The harness depends on the script's top-level dataset assignment and is unsuitable as production architecture.

## Verified results and completion

**Status: Completed within the mentor-approved scope.** ChatGPT assigned a revised score of **99.1/100** after review and corrections. [Assessment breakdown](../../../assessments/phase-01-python-foundations/README.md#exercise-06--user-data-processing-and-validation)

Codex ran both scripts on CPython 3.14.9 with `.venv/bin/python -E -B`. Both exited successfully. A runtime trace independently counted **12 test groups, 111 checks passed, and 0 failed**. Separate probes passed all **29 original edge cases** and four extra checks for incorrect JSON-compatible field types. The probe counts are separate from the suite total.

The run produced four accepted users and six rejected users. Active IDs were `[101, 107]` and inactive IDs were `[102, 110]`. The summary counted one duplicate. The input list and its dictionaries stayed unchanged. An accepted user's dictionary is the same object when accessed through the normalized list, the accepted list, or `users_by_id`.

## Review corrections and learning points

- Normalize each field on its own. Strip an age string before checking for ASCII decimal digits. Treat a non-string or empty email as `Missing email`. Use `any()` with `isspace()` to detect whitespace inside an email. Reject boolean ages even though Python's `bool` type is related to `int`.
- Add an email to a set with `add()`, after the record passes validation. This lets a later valid record reuse an email from an earlier rejected record. Keep the first rejection reason and preserve processing order.
- Use comprehensions for the ID lists and the lookup dictionary. Count duplicate rejections with `sum()` and a generator expression, which supplies values one at a time without making a list of duplicates.
- A new container can hold references to existing objects. Creating the accepted list or lookup dictionary still takes extra space for those references, even when the normalized dictionaries are reused.
- With bounded fields, a fixed number of passes keeps expected time at `O(n)` and additional space at `O(n)`. Set and dictionary membership take constant time on average. A worst-case lookup can scan many entries when hashes collide. The lists, set, and lookup all grow with the number of records.
