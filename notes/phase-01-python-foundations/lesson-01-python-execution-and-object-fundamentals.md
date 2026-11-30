# Phase 1, Lesson 1 — Python Execution Model and Object Fundamentals

## Objectives and prerequisites

By the end of this lesson you should be able to trace how CPython runs a short program, predict how names relate to objects, explain equality and identity, and choose a copy strategy for nested data. You need access to a Python interpreter. Each example can be run separately using the [workspace instructions](../../README.md#run-python-examples).

Imagine a backend that loads order data and prepares a preview. The preview changes an order item. If the preview shares that item with the original order, the original changes too. To explain how that can happen, start with how Python runs source code and how it represents data.

## From source code to execution

Source code is the text you write. A Python implementation is a program that provides the behavior of the Python language. CPython, the implementation used here, processes source before executing it. It compiles source into a **code object**, which contains **bytecode** (instructions for the interpreter) and other information needed for execution. During execution the interpreter evaluates those instructions. The term **Python virtual machine** commonly refers to this bytecode execution machinery. It is part of CPython and runs inside the normal process on your computer.

```text
Python source text → CPython parses and compiles it → code object containing bytecode
                                                                  │
                                                                  ▼
                                            interpreter evaluates the instructions
                                                                  │
                                                                  ▼
                                                   program behavior (e.g. output)
```

**Supplemental engineering detail.** Parsing checks the form of the code and builds a representation of it. Compilation translates that representation into bytecode. CPython bytecode details can change between versions. A different Python implementation may use a different execution strategy. Bytecode here is intended for CPython’s interpreter. Your CPU runs the machine instructions of the interpreter process.

### Compile, inspect, run

```python
import dis

source = 'print("Hello, backend!")'
program = compile(source, "<lesson>", "exec")
print(type(program).__name__)
print(any(instruction.argval == "print" for instruction in dis.get_instructions(program)))
exec(program)
```

Output checked on CPython 3.14.9.

```text
code
True
Hello, backend!
```

1. `import dis` loads the standard-library tool for inspecting CPython bytecode.
2. `source` refers to a string containing a Python statement. `compile` builds a code object. The label `"<lesson>"` names the source for diagnostics, and `"exec"` allows statements.
3. The first `print` shows the compiled object's type name. The second asks whether any decoded instruction mentions the name `print`.
4. `exec(program)` executes the compiled statement. Only then does the greeting appear. Removing this line leaves only the inspection output.

In scripts you normally run the file directly. This example makes the stages visible. Use trusted source with `exec`. A backend receiving user input should parse it as data with an appropriate parser and validate it.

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
4. `None` is a single special object commonly used for absence. Identity is the right test for that object.

Use value comparisons for order statuses, counts, and strings. Some equal immutable values may share an object in an implementation. That reuse is a poor basis for an application condition. Types may also provide their own equality rules, so the meaning of `==` depends on the objects involved.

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

**Supplemental edge case.** A deep copy can preserve sharing *within* the copied result. During one copy operation, a **memo** remembers objects already copied. If two paths lead to the same original list, they can lead to the same copied list. Some objects are reused, some customize copying, and some cannot be meaningfully copied. Treat copying as a design choice for known data, especially when resource handles or custom objects are involved.

```python
from copy import deepcopy

shared = []
original = {"first": shared, "second": shared}
clone = deepcopy(original)

print(clone["first"] is clone["second"])
print(clone["first"] is shared)
```

Output checked on CPython 3.14.9.

```text
True
False
```

1. Both keys refer to the same empty list in the original.
2. Deep copying makes a new list for this data and reuses that copy when it sees the second reference.
3. The first comparison shows sharing within the clone. The second shows separation from the original list.

## Backend application and trade-offs

A service may reuse nested default settings to build each request's response. If the service shallow-copies a dictionary and adds an item to a shared list, a later request could see data from the earlier request. That can expose request-specific values. Use fresh request data, immutable defaults where practical, or copy only the mutable fields that need to change. Test two requests in sequence using fictional inputs to check for leaked state.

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

Copying selected fields makes ownership explicit. A shallow copy works when edits are limited to outer entries or nested values are safe to share. Deep copying can cost more time and memory as the amount of copied data grows. For a known schema, compare full copies with rebuilding only what changes. Test the actual ownership and behavior your application promises.

## Common mistakes and quick revision

| If you assume… | What to observe and remember |
| --- | --- |
| Assignment makes another list. | Run the `items` example. Both names initially reach one list. Use an explicit copy if you need another container. |
| Rebinding changes the original list. | Watch the two prints after assigning `preview = ["coffee"]`. Rebinding changes what a name reaches. |
| An outer copy isolates nested lists. | Run the shallow-copy example and inspect the inner identity check. Copy mutable fields that need isolation. |
| Deep copy gives every path its own object. | Run the memo example. Shared paths can still converge in the result. |
| Equal values always have the same identity. | Run the two-list example. Use `==` for values and `is` when identity is required. |
| A variable name owns a fixed runtime type. | Run the typing example. Objects have types, and rebinding can change the type of the object reached by a name. |

For a 60-second revision, trace **source → code object → execution**, draw arrows from names to objects, identify the container you change, and ask which other references reach it. Check [the glossary](../../resources/glossary.md) for terminology.

## Independent practice

See the [practice requirements](../../exercises/phase-01-python-foundations/README.md) and [practical assessment](../../assessments/phase-01-python-foundations/README.md). Independent implementation, learner-authored automated tests, and practical assessment are pending.

## Interview preparation

### What happens when CPython runs source code?

**Simple answer.** CPython compiles the source to instructions and evaluates them.

**Technical answer.** Source is parsed and compiled to a code object containing bytecode. The interpreter evaluates those instructions. In the lesson, the greeting starts when `exec(program)` runs. A common misconception is that seeing source and running it are one step. **Follow-up.** Does the Python language require every implementation to emit CPython bytecode? This matters when reading runtime diagnostics and comparing implementations.

### What can go wrong if two request records share a list?

**Simple answer.** A change for one request can show up in the other record.

**Technical answer.** Both records may hold references to one list even when the outer dictionaries are different objects. Adding an element mutates the shared list. An outer copy alone leaves that reference intact. **Follow-up.** What regression test would catch this and when would a field-specific copy be sufficient? This matters when constructing responses from reused defaults.

### When would you use `is`?

**Simple answer.** Use it when you want to know whether two names or expressions refer to the same object.

**Technical answer.** Identity is independent of type-defined equality. Two lists with the same content can compare equal and have distinct identities. A common mistake is using `is` for string contents. **Follow-up.** Why is `x is None` appropriate? This matters when distinguishing missing values from ordinary data.

## Learning status

The [progress record](../../PROGRESS.md) tracks the historically studied concepts and completed introductory conceptual assessment. The bytecode inspection walkthrough, typing and tuple edge cases, copy memo example, and request isolation example are supplemental teaching material. This note does not establish that the learner has studied or mastered those additions. Lesson 2 remains scheduled after the outstanding Lesson 1 work.

## Technical references

Suggested official Python 3.14 references. External link availability and contents were not checked during initialization.

- [Python Tutorial — An Informal Introduction to Python](https://docs.python.org/3.14/tutorial/introduction.html)
- [Python Language Reference — Data model](https://docs.python.org/3.14/reference/datamodel.html)
- [Python Language Reference — Execution model](https://docs.python.org/3.14/reference/executionmodel.html)
- [Python Language Reference — Comparisons](https://docs.python.org/3.14/reference/expressions.html#comparisons)
- [Python Standard Library — dis](https://docs.python.org/3.14/library/dis.html)
- [Python Standard Library — copy](https://docs.python.org/3.14/library/copy.html)

## Verification

On 2026-11-30, an inline standard-library verifier launched each fenced example using `.venv/bin/python -I -B -` and passed its code on standard input. Each of the nine examples exited with status 0, produced empty standard error, and matched the displayed output exactly. A separate assertion confirmed that the tuple’s slot retained the same list as that list changed. Ten local checks passed, with zero failures or skips. The checks observed behavior on CPython 3.14.9. Learner tests and cross-version verification remain pending.
