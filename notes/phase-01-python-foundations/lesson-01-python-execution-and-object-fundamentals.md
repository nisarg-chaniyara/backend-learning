# Phase 1, Lesson 1 — Python Execution Model and Object Fundamentals

## Objectives and prerequisites

By the end of this lesson you should be able to trace how CPython runs a short program, predict how names relate to objects, explain equality and identity, and choose a copy strategy for nested data. You need access to a Python interpreter. Each example can be run separately using the [workspace instructions](../../README.md#run-python-examples).

Imagine a backend that loads order data and prepares a preview. The preview changes an order item. If the preview shares that item with the original order, the original changes too. To explain how that can happen, start with how Python runs source code and how it represents data.

## From source code to execution

Source code is the text you write. CPython, the implementation used here, parses the source into an **abstract syntax tree (AST)**. The AST represents the structure of statements and expressions. For example, an addition node has parts for the two operands. CPython's compiler uses the AST to produce a **code object**, which contains **bytecode** and other information needed for execution.

```text
Python source text → parser → AST → compiler → code object containing bytecode
                                                        │
                                                        ▼
                                            CPython bytecode evaluator
                                                        │
                                                        ▼
                                               Program behavior

CPU → executes the interpreter's native machine instructions
```

The **Python Virtual Machine (PVM)** commonly refers to CPython's bytecode execution machinery. In the interpreter path shown here, it evaluates bytecode instructions such as loading a name or calling a function. The central processing unit (CPU) runs native machine instructions in the compiled interpreter and its supporting routines. CPython bytecode is input to that interpreter machinery. Bytecode formats may change between CPython versions. The Python language defines program behavior and allows implementations to choose different execution strategies.

### Compile, inspect, run

```python
import ast
import dis

source = 'print("Hello, backend!")'
tree = ast.parse(source)
program = compile(tree, "<lesson>", "exec")
print(type(tree).__name__)
print(type(program).__name__)
print(any(instruction.argval == "print" for instruction in dis.get_instructions(program)))
exec(program)
```

Output checked on CPython 3.14.9.

```text
Module
code
True
Hello, backend!
```

1. `ast.parse(source)` builds a module AST for the statement. The root node's type is `Module`.
2. `compile` builds a code object. The label `"<lesson>"` names the source for diagnostics, and `"exec"` allows statements.
3. The first two prints show the tree and code object types. The standard-library `dis` module lets the third print report whether a decoded instruction mentions the name `print`.
4. `exec(program)` evaluates the code object. The greeting appears at this step. Removing this line leaves only the inspection output.

In scripts you normally run the file directly. This example makes the stages visible. Use trusted source with `exec`. A backend receiving user input should parse it as data with an appropriate parser and validate it.

### What runs during an import

A **module** is a unit of Python code, often a single file. When Python loads a source module for the first time in a process, it runs the module's **top-level code**, the statements outside functions and classes. Assignments create module attributes that the importer can then use. Top-level calls, including `print()`, also run. An ordinary later import under the same module name typically reuses the loaded module.

In [Exercises 01 and 02](../../exercises/phase-01-python-foundations/README.md), `test_main.py` imports `main`. Running the test script in a fresh process loads `main.py`, runs its demonstrations, and then continues to the assertions. The module's final objects are available through names such as `main.items`. A directly run file has `__name__` set to `"__main__"`. An imported module has its import name. A script entry point guarded by `if __name__ == "__main__":` can keep demonstration output out of the normal import path. If tests rely on state created inside such a guard, give them a callable way to obtain it.

## Objects, names, and typing

An **object** is something Python can work with, such as a number, string, or list. Each object has a type, a value, and an identity. A **name** refers to an object. **Binding** means associating a name with an object. **Rebinding** means changing that association.

A string is text written in quotes, such as `"tea"`. A list is an ordered collection written with square brackets, such as `["tea", "milk"]`. A dictionary stores values under keys. For example, `{"items": ["tea"]}` puts a list under the key `"items"`, and `order["items"]` retrieves that list when `order` refers to the dictionary.

Think of a name as a label you can move between objects. Several labels can point to one object. The labels are a mental model of references. The diagram below shows relationships, without describing how CPython arranges them in memory.

**Dynamic typing** means objects have types while the program runs, and a name can be rebound to an object of another type. **Strong typing** is an informal description. In this lesson it means operations often require compatible types and raise an error for unsupported combinations. Dynamic typing concerns when types are determined and checked. The second idea concerns what operations allow. Python permits some mixed-type operations, such as adding whole numbers to floating-point numbers such as `0.5`.

```python
value = 10
print(type(value).__name__)
value = "10"
print(type(value).__name__)

try:
    print(value + 2)
except TypeError:
    print("TypeError: incompatible operands")

print(int(value) + 2)
print(10 + 0.5)
```

Output checked on CPython 3.14.9.

```text
int
str
TypeError: incompatible operands
12
10.5
```

1. The first assignment binds `value` to an integer. The next print shows its type, `int`.
2. The next assignment binds the same name to a string. Its type is `str`. The original integer keeps its type.
3. Adding a string to an integer raises `TypeError`. The `except` clause catches the error and prints a fixed message for this example.
4. `int(value)` explicitly converts the numeric string, so the integer addition produces `12`. The final line shows one legal mixed-type operation. If the string contained nonnumeric text, `int(value)` could raise `ValueError` instead.

## Mutation, reassignment, and shared references

**Mutation** changes an existing object. Lists and dictionaries are mutable. **Immutable** objects such as strings and integers cannot have their values changed in place. An operation can produce a new immutable value, and a name can then refer to that value. Assignment of an existing object to another name is enough for both names to share the object. Such names are often called **aliases**.

```python
items = ["tea"]
preview = items
preview.append("milk")
print(items)

preview = ["coffee"]
print(items)
print(preview)
```

Output checked on CPython 3.14.9.

```text
['tea', 'milk']
['tea', 'milk']
['coffee']
```

1. The first line creates one list. The next binds `preview` to that list.
2. `append` adds an element to the shared list, so looking up `items` shows the added element.
3. `preview = ["coffee"]` creates another list and rebinds `preview`. The two final prints now access different lists. If the append had happened after rebinding, it would affect only the new list.

```text
After preview.append("milk")       After preview = ["coffee"]

items ─────┐                       items ────────→ ["tea", "milk"]
            ├──→ ["tea", "milk"]
preview ───┘                       preview ──────→ ["coffee"]
```

```python
original = "tea"
label = original
label = label + "!"
print(original)
print(label)
```

Output checked on CPython 3.14.9.

```text
tea
tea!
```

1. The first two assignments let both names refer to the same string.
2. Concatenation produces the value `"tea!"` and the assignment rebinds `label`. The two prints show that the original string remains `"tea"`.

**Supplemental edge case.** A tuple is an immutable container. Once created, its slots retain their references. If one slot refers to a list, the list can still change. For example, `basket = (["tea"],)` followed by `basket[0].append("milk")` mutates the list while leaving the tuple's slot pointing to the same list.

### List augmentation and concatenation

**Augmented assignment** combines an operation with assignment, as in `items += extra`. With a built-in list on the left, `+=` extends the existing list in place and assigns the resulting reference back to the target. With two built-in lists, `+` creates a new outer list containing references to the same elements. Assigning that result to a name rebinds the name. Other types can give `+=` different behavior.

```python
labels = ["draft"]
alias = labels
labels += ["checked"]
print(labels is alias, alias)

labels = labels + ["published"]
print(labels is alias, labels, alias)
```

Output checked on CPython 3.14.9.

```text
True ['draft', 'checked']
False ['draft', 'checked', 'published'] ['draft', 'checked']
```

The first print sees the same list through both names after the in-place extension. The second print sees two lists. Only `labels` was rebound to the list created by `+`.

## Equality and identity

Equality asks whether objects compare as equal according to their types. Identity asks whether two references lead to the very same object. Use `==` for value comparison and `is` for identity, including the familiar absence check `value is None`.

```python
first = ["tea"]
second = ["tea"]
alias = first

print(first == second)
print(first is second)
print(first is alias)
print(None is None)
```

Output checked on CPython 3.14.9.

```text
True
False
True
True
```

1. The separate list literals create two lists containing equal strings. List equality checks the elements, so `==` gives `True`.
2. Those lists are distinct objects, so `first is second` gives `False`.
3. Assignment made `alias` refer to the object reached by `first`. Their identities match.
4. `None` is a **singleton**, meaning Python provides one `None` object in an interpreter. Names bound to `None` refer to that object. Use `value is None` to check for absence.

Use value comparisons for order statuses, counts, and strings. Some equal immutable values may share an object in an implementation. That reuse is a poor basis for an application condition. Types may also provide their own equality rules, so the meaning of `==` depends on the objects involved.

### Object IDs across runs

`id(obj)` returns an integer that stays the same for the lifetime of the object. While two objects are both alive in the same interpreter, distinct objects have distinct IDs. An ID can be reused after an object stops existing. CPython uses the object's memory address for this value. The Python language defines the lifetime guarantee and leaves the choice of ID to the implementation.

Run `print(id([]))` in two separate Python processes and compare the printed numbers. In Exercise 01 the IDs differed across the direct and import-based runs. Separate runs create their own objects, and the numbers can differ or coincide. Use a durable identifier such as an order ID when you need to identify the same business record across requests or processes.

### Integer reuse in CPython

An integer **literal** is a number written directly in the source. When CPython compiles a block, it can reuse equal literals from the same compiled code. CPython 3.14.9 also keeps a **small-integer cache**, a collection of reusable integer objects for values from `-5` through `256`. Two identical small literals in one block can show shared identity without revealing which mechanism accounts for that result.

`int(text)` converts numeric text to an integer **at runtime**, while the program is executing. It gives us a way to compare conversion with the reuse of source constants. Python guarantees the integer value for valid text. The identity results below were observed on CPython 3.14.9.

```python
literal_a = 5000
literal_b = 5000
parsed_a = int("5000")
parsed_b = int("5000")
print(literal_a is literal_b)
print(parsed_a == parsed_b, parsed_a is parsed_b)
print(int("7") is int("7"))
```

Output checked on CPython 3.14.9.

```text
True
True False
True
```

1. Within this compiled block the two literal assignments reuse the same constant.
2. The two conversions produce equal large integer values in distinct objects on this runtime. Using a conversion bypasses the compiler's reuse of the integer literal for that value.
3. Converting the text `"7"` twice returns the shared cached small integer here. Use `==` when code needs to compare integer values.

### Numeric equality across types

Python's built-in numeric types can compare equal when they represent the same number. The Boolean type `bool` is a subclass of `int`, so `True` and `False` compare equal to `1` and `0` respectively. A Boolean and an ordinary integer remain distinct objects. An integer and a float can also be equal, as with `4` and `4.0`. Float rounding can affect other comparisons.

```python
flag = True
count = 1
integer = 4
decimal = 4.0
print(flag == count, flag is count)
print(integer == decimal, integer is decimal)
```

Output checked on CPython 3.14.9.

```text
True False
True False
```

Each print first checks the numeric values and then checks whether both names reach one object. Both pairs compare equal by value. Each pair contains objects of distinct types. For backend input that specifically requires a Boolean, value comparison with `1` is insufficient. Validate the type as part of the input contract.

### Basic assertions

An **assertion** checks a condition expected to hold. With assertions enabled, `assert condition` continues if the condition is true and raises `AssertionError` if it is false. A short message after a comma can explain a failed check.

```python
first = ["draft"]
second = ["draft"]
assert first == second, "Draft labels should match"
assert first is not second, "The two lists should be independent"
print("Both checks passed")
```

Output checked on CPython 3.14.9.

```text
Both checks passed
```

The first check compares the lists' contents. The second confirms each name refers to its own list. If you change the second assignment to `second = first`, the equality check still passes and the identity check raises `AssertionError`. Python's `-O` optimization option can remove assertions, so use explicit validation for required backend input checks and run assertion-based exercises with optimization disabled.

### Testing expected exceptions

An **exception** is a signal that interrupts the current operation. To test for an expected exception, put the smallest relevant operation in `try`. Use `except` for the expected exception type and `else` to fail the check if the operation completed successfully. An unexpected exception type propagates to the caller. An explicit `raise AssertionError(...)` in the `else` branch still runs with optimization enabled. Separate `assert` statements require assertions to be enabled.

```python
labels = ["draft"]
container = (labels,)
try:
    container[0] += ["checked"]
except TypeError:
    print("Tuple assignment failed")
else:
    raise AssertionError("Expected TypeError")

assert container[0] is labels
print(labels)
```

Output checked on CPython 3.14.9.

```text
Tuple assignment failed
['draft', 'checked']
```

Python first looks up the list and extends it in place. It then tries to put the result back into the tuple slot. The slot cannot be assigned, even if the reference would be the same. The list was already changed when the error occurred.

```text
Before +=        container slot 0 ──→ list ["draft"]
                                         ↑
                                       labels

After TypeError  container slot 0 ──→ same list ["draft", "checked"]
                                         ↑
                                       labels
```

A direct replacement such as `container[0] = ["new"]` raises the same error. That statement has no earlier list extension, so the original list does not change.

In Exercise 02, assertions on `main.items` and `main.container` check the demonstration's final state. The expected-exception checks recreate the operations with fresh objects. They explain the language behavior but can still pass if the demonstration omits an intermediate operation and ends with the same values. To test the implementation directly, run its operation through a callable interface or check its observable output. [Exercise 02 review](../../exercises/phase-01-python-foundations/README.md#exercise-02-review--2026-12-01)

## Shallow and deep copies

A **container** holds references to other objects. A **shallow copy** creates a new outer container and puts the same element or value references in it. A **deep copy** attempts to copy the object graph recursively according to the types’ copy rules. An object graph is the collection of objects you can reach by following references.

Imagine two folders that contain directions to the same shared document. Adding a sheet to one folder changes only that folder. Editing the shared document affects anyone who follows those directions. Folders and directions model the outer containers and their references. They leave out details such as custom copying rules.

```text
original ────→ outer dictionary A ── "items" ──┐
                                               ├──→ shared list
shallow  ────→ outer dictionary B ── "items" ──┘

deep     ────→ outer dictionary C ── "items" ──────→ copied list
```

### A shallow copy keeps nested references

```python
original = {"items": ["tea"]}
preview = original.copy()
preview["label"] = "draft"
preview["items"].append("milk")

print(original)
print(preview)
print(original is preview)
print(original["items"] is preview["items"])
```

Output checked on CPython 3.14.9.

```text
{'items': ['tea', 'milk']}
{'items': ['tea', 'milk'], 'label': 'draft'}
False
True
```

1. The literal creates a dictionary and a nested list. The key `"items"` leads to that list.
2. `.copy()` returns another dictionary with the same reference under `"items"`. Adding `"label"` changes only the new outer dictionary.
3. `preview["items"].append("milk")` reaches and changes the shared list. Both printed dictionaries show the added item.
4. The identity checks confirm two distinct outer dictionaries and one shared nested list. Replacing the entire value at `preview["items"]` would instead change the entry in the preview dictionary.

### Replace an entry or change the shared object

A dictionary entry associates a key with a value. With a shallow copy, both outer dictionaries can point to the same nested dictionary. Writing `draft["settings"]["theme"]` changes an entry inside the dictionary both outer objects share. Writing `draft["settings"]` changes which dictionary the draft points to. That assignment mutates the draft's outer dictionary. The original's entry keeps its existing reference.

```python
original = {"settings": {"theme": "light"}}
draft = original.copy()
draft["settings"]["theme"] = "dark"
print(original["settings"]["theme"])

draft["settings"] = {"theme": "blue"}
print(original["settings"]["theme"])
print(draft["settings"]["theme"])
```

Output checked on CPython 3.14.9.

```text
dark
dark
blue
```

The first print reflects a change inside the shared dictionary. After the outer entry is replaced, the original still reaches the shared dictionary with `"dark"`. The draft reaches its own replacement with `"blue"`.

### A deep copy can isolate nested data

```python
from copy import deepcopy

original = {"items": ["tea"]}
preview = deepcopy(original)
preview["items"].append("milk")

print(original)
print(preview)
print(original["items"] is preview["items"])
```

Output checked on CPython 3.14.9.

```text
{'items': ['tea']}
{'items': ['tea', 'milk']}
False
```

1. Import `deepcopy` from the standard library. The dictionary and nested list are ordinary built-in containers.
2. Deep copying creates a separate dictionary and a separate nested list for this example.
3. The append now reaches the preview's list only. Printed values and the identity check show the separation.

### Which dictionary changes when you assign a string?

The following four assignments run in order. The shallow copy and deep copy are both created before any edit.

```python
import copy

default_order = {
    "status": "pending",
    "customer": {
        "name": "John"
    }
}

shallow_order = default_order.copy()
deep_order = copy.deepcopy(default_order)

print(default_order is shallow_order, default_order is deep_order,
      shallow_order is deep_order)
print(default_order["customer"] is shallow_order["customer"],
      default_order["customer"] is deep_order["customer"])
print(default_order["status"] is deep_order["status"],
      default_order["customer"]["name"] is deep_order["customer"]["name"])

shallow_order["status"] = "paid"
print(default_order["status"], shallow_order["status"], deep_order["status"])

shallow_order["customer"]["name"] = "David"
print(default_order["customer"]["name"], shallow_order["customer"]["name"],
      deep_order["customer"]["name"])

deep_order["status"] = "confirmed"
print(default_order["status"], shallow_order["status"], deep_order["status"])

deep_order["customer"]["name"] = "Alex"
print(default_order["customer"]["name"], shallow_order["customer"]["name"],
      deep_order["customer"]["name"])
```

Output checked on CPython 3.14.9.

```text
False False False
True False
True True
pending paid pending
David David John
pending paid confirmed
David David Alex
```

Before the four assignments, arrows from `customer` show which nested dictionary each outer dictionary reaches. The first three printed lines verify the outer identities, nested identities, and reuse of the initial immutable strings in this run.

```text
default_order ──→ outer A [status → "pending"] ──customer──┐
                                                          ├──→ customer X [name → "John"]
shallow_order ──→ outer B [status → "pending"] ──customer──┘
deep_order    ──→ outer C [status → "pending"] ──customer─────→ customer Y [name → "John"]
```

| Operation | Dictionary modified | Who observes the new value |
| --- | --- | --- |
| `shallow_order["status"] = "paid"` | Outer B | The shallow copy's status becomes `paid`. |
| `shallow_order["customer"]["name"] = "David"` | Shared customer X | The original and shallow copy both see `David`. |
| `deep_order["status"] = "confirmed"` | Outer C | The deep copy's status becomes `confirmed`. |
| `deep_order["customer"]["name"] = "Alex"` | Separate customer Y | The deep copy alone sees `Alex`. |

Afterward, the outer dictionaries still reach the same customer dictionaries as before. The values reached from particular entries have changed.

```text
default_order ──→ outer A [status → "pending"]   ──customer──┐
                                                            ├──→ customer X [name → "David"]
shallow_order ──→ outer B [status → "paid"]      ──customer──┘
deep_order    ──→ outer C [status → "confirmed"] ──customer─────→ customer Y [name → "Alex"]
```

Each assignment mutates the dictionary that owns the written entry. It replaces the entry's reference with a reference to a string and leaves the old string object unchanged. The independence of the outer dictionaries explains why replacing the shallow copy's status leaves the original status in place. The shared customer dictionary explains why changing its name is visible through both outer references.

| Copy operation | Outer dictionary | Ordinary nested mutable dictionaries and lists | Ordinary strings and integers |
| --- | --- | --- | --- |
| `dict.copy()` | New | Entries keep the original references. | Entries keep the original references. |
| `copy.deepcopy()` | New for this built-in type | Recursively copied. Sharing within the copied graph is preserved. | CPython's standard copy module can reuse these immutable objects. |

### Deep copy memoization

During one `deepcopy()` call, a **memo** dictionary tracks already-seen objects by identity and records their copied counterparts. For ordinary lists and dictionaries, copying records the new container before following its contents. A repeated reference to the original container then resolves to the same copied container. The original and copied mutable containers have distinct identities. A cycle, where a path leads back to a container already visited, closes inside the copy instead of recursing forever. Custom types can provide different copying behavior.

```python
from copy import deepcopy

shared = []
original = {"first": shared, "second": shared}
shared.append(original)
clone = deepcopy(original)

print(clone["first"] is clone["second"])
print(clone["first"] is shared)
print(clone["first"][0] is clone)
```

Output checked on CPython 3.14.9.

```text
True
False
True
```

1. Both keys refer to the same list. The list contains the original dictionary, forming a cycle.
2. The deep copy creates a separate dictionary and list. It uses the memo when it meets the list again and when it encounters the dictionary through the list.
3. The first comparison shows sharing inside the clone. The second shows separation from the original list. The third shows that the copied cycle leads back to the copied dictionary.

## Backend application and trade-offs

A service may reuse nested defaults to build each request's response. If it shallow-copies a dictionary and adds an item to a shared list, a later request can see data from the earlier request. This is **cross-request state contamination**. A shared customer record can leak customer data or attach the wrong customer information to an order. Shared items can produce incorrect orders, incorrect bills, and financial loss. Persisting those wrong values also violates data integrity. The problem can occur even when requests are handled in sequence. A two-request regression test with fictional inputs can reproduce it.

Here a service needs an independent `tags` list and shares an immutable string value.

```python
defaults = {"status": "draft", "tags": []}
first = {"status": defaults["status"], "tags": list(defaults["tags"])}
second = {"status": defaults["status"], "tags": list(defaults["tags"])}

first["tags"].append("review")
print(first["tags"])
print(second["tags"])
print(defaults["tags"])
```

Output checked on CPython 3.14.9.

```text
['review']
[]
[]
```

1. The default dictionary has a string and an empty list.
2. Each `list(...)` call builds a fresh outer list. With this list of string tags, no nested mutable data is required.
3. Only the first record's tags receive `"review"`. Printing the second record and defaults checks for state leaking across records.

| Approach | When it fits |
| --- | --- |
| Fresh object creation | Build each request's mutable fields when the shape is simple and known. |
| Factory function | Centralize fresh construction when multiple callers need the same defaults. This is a preview for a future lesson. |
| Shallow copy | Change only outer entries, or share nested values intentionally when they are safe to share. |
| Deep copy | Isolate ordinary nested mutable data or take an in-memory snapshot while preserving internal references. The cost grows with the amount of data copied. |

### Fresh records and stored totals

Exercise 03 creates independent mutable orders from a template with `deepcopy()`. Building each dictionary from scratch also works when each call creates its own mutable fields. A **factory function** is a function that returns a new object. As a preview, an order factory could centralize fresh construction, or it could copy a template internally. A historical copy records the values at a specific time. Exercise 03 keeps that copy in memory, so it disappears when the process exits.

The learner used a **generator expression** with `sum()`. It supplies values one at a time without building an intermediate list. For example, `sum(row["count"] for row in [{"count": 2}, {"count": 3}])` produces `5` by reading the two counts in order and adding them. The learner used this technique before its formal coverage. When a total is stored in a dictionary, changing an item does not automatically update the stored total. Recalculate it as part of the same update or derive it when reading the record.

## Common mistakes and quick revision

| If you assume… | What to observe and remember |
| --- | --- |
| Assignment makes another list. | Run the `items` example. Both names initially reach one list. Use an explicit copy if you need another container. |
| Rebinding changes the original list. | Watch the two prints after assigning `preview = ["coffee"]`. Rebinding changes what a name reaches. |
| An outer copy isolates nested lists. | Run the shallow-copy example and inspect the inner identity check. Copy mutable fields that need isolation. |
| Deep copy gives every path its own object. | Run the memo example. Shared paths can still converge in the result. |
| Equal values always have the same identity. | Run the two-list example. Use `==` for values and `is` when identity is required. |
| A variable name owns a fixed runtime type. | Run the typing example. Objects have types, and rebinding can change the type of the object reached by a name. |

For a 60-second revision, trace **source → AST → code object → bytecode evaluation**, draw arrows from names to objects, identify the container you change, and ask which other references reach it. Check [the glossary](../../resources/glossary.md) for terminology.

## Independent practice

See the [exercise plan and reviews](../../exercises/phase-01-python-foundations/README.md) and [assessment record](../../assessments/phase-01-python-foundations/README.md). Exercises 01 and 02 are complete in guided mode. For Exercise 03, the learner wrote the implementation and revised it after feedback. ChatGPT wrote the tests. Independent test writing is deferred to the testing lessons.

## Interview preparation

All eight topics were completed, as reported by the learner. The guide collects the questions, runnable examples, output predictions, and corrected misconceptions. [Lesson 1 interview preparation](../../interview-preparation/phase-01-python-foundations/lesson-01-interview-preparation.md)

## Learning status

Lesson 1 is complete. The [progress record](../../PROGRESS.md) tracks the conceptual assessment, guided and assisted exercises, and interview preparation. The [assessment record](../../assessments/phase-01-python-foundations/README.md) describes the scope and assistance received. Lesson 2 — Python Memory Management is next and has not started.

## Technical references

Suggested official Python 3.14 references. External link availability and contents remain unchecked.

- [Python Tutorial — An Informal Introduction to Python](https://docs.python.org/3.14/tutorial/introduction.html)
- [Python Language Reference — Data model](https://docs.python.org/3.14/reference/datamodel.html)
- [Python Language Reference — Execution model](https://docs.python.org/3.14/reference/executionmodel.html)
- [Python Language Reference — Comparisons](https://docs.python.org/3.14/reference/expressions.html#comparisons)
- [Python Standard Library — ast](https://docs.python.org/3.14/library/ast.html)
- [Python Standard Library — dis](https://docs.python.org/3.14/library/dis.html)
- [Python Standard Library — copy](https://docs.python.org/3.14/library/copy.html)
- [Python Built-in Functions — id](https://docs.python.org/3.14/library/functions.html#id)
- [Python Language Reference — The import system](https://docs.python.org/3.14/reference/import.html)
- [Python Language Reference — The assert statement](https://docs.python.org/3.14/reference/simple_stmts.html#the-assert-statement)

## Verification

On 2026-11-30, an inline standard-library verifier launched each original fenced example using `.venv/bin/python -I -B -` and passed its code on standard input. Each of the nine examples exited with status 0, produced empty standard error, and matched the displayed output exactly. A separate assertion confirmed that the tuple’s slot retained the same list as that list changed. Ten local checks passed, with zero failures or skips.

On 2026-12-01, the three new fenced examples for integer reuse, numeric equality, and assertions were checked with the same interpreter and flags. The [Exercise 01 review](../../exercises/phase-01-python-foundations/README.md#exercise-01-review--2026-12-01) records the separate verification of both exercise scripts, including object IDs across runs and module import behavior. These checks used CPython 3.14.9. Independent learner-authored tests and cross-version verification remain pending.

During the [Exercise 02 review](../../exercises/phase-01-python-foundations/README.md#exercise-02-review--2026-12-01), all 15 displayed snippets were rechecked on CPython 3.14.9 with `.venv/bin/python -I -B -`. This includes the new examples for list augmentation, expected exceptions with tuple assignment, and dictionary entry replacement.

On 2026-12-02, all 16 lesson snippets and all eight interview snippets matched their displayed output on CPython 3.14.9. An inline verifier ran each snippet in a separate `.venv/bin/python -I -B -` process. All exited with status 0 and empty standard error. No examples were skipped. Cross-version behavior was outside this check.
