# Glossary

Terms introduced in Phase 1, Lesson 1. Add new entries when the relevant lesson introduces them.

### Abstract syntax tree

An abstract syntax tree (AST) represents the structure of source code as nodes. For example, an addition node has a left and right operand. CPython uses the AST during compilation. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Alias

A second name or route to the same object. After `b = a`, both names can reach the same list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Assertion

A check that an expected condition holds. With assertions enabled, `assert count > 0` raises `AssertionError` when the condition is false. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#basic-assertions)

### Augmented assignment

An operation combined with assignment, such as `items += extra`. With a built-in list, this extends the same list and assigns the resulting reference to the target. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#list-augmentation-and-concatenation)

### Binding

An association between a name and an object. `items = []` binds `items` to a list. Rebinding changes the association. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

### Boolean

A truth value, `True` or `False`. In Python, `bool` is a subclass of `int`, and `True == 1` is true. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#numeric-equality-across-types)

### Bytecode

Instructions used by CPython’s interpreter. `dis.get_instructions(program)` exposes a code object's instructions. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Code object

A compiled representation of Python code with bytecode and execution information. `compile("x = 1", "<example>", "exec")` returns a code object. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Compilation

Translation from source text into a form used for execution. CPython compiles Python source into code objects. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Container

An object that holds references to other objects. A dictionary can hold a reference to a nested list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#shallow-and-deep-copies)

### CPython

The Python implementation used in this repository, named for its implementation in C. It compiles source into code objects and evaluates their bytecode. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Cross-request state contamination

A change made for one request appears in another request because both reach shared state. For example, adding an item to a shared list can leak it into a later order. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#backend-application-and-trade-offs)

### Deep copy

A recursive copy that follows object-specific rules. `deepcopy(record)` can give an ordinary nested list its own copy. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#shallow-and-deep-copies)

### Dictionary entry

An association between a key and a value in one dictionary. Replacing the value for a key changes that dictionary's entry. A different dictionary that still holds the earlier value keeps its reference. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#replace-an-entry-or-change-the-shared-object)

### Dynamic typing

Types belong to runtime objects and a name can be rebound to objects of different types. `value = 10` can be followed by `value = "10"`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

### Equality

Whether objects compare as equal under the relevant type’s rules. Two distinct lists of the same strings can compare equal with `==`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#equality-and-identity)

### Expected-exception check

A test that an operation raises a specific exception. With `try`, `except`, and `else`, the matching handler accepts the expected error and the `else` branch fails the test if the operation succeeds. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#testing-expected-exceptions)

### Factory function

A function that creates and returns a new object. An order factory can give each new order its own items list. This topic was previewed in Exercise 03. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#fresh-records-and-stored-totals)

### Generator expression

An expression that supplies values one at a time when requested. In `sum(value for value in counts)`, the generator expression supplies each count to `sum()`. Exercise 03 used this before formal coverage. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#fresh-records-and-stored-totals)

### id()

The built-in function that returns an integer identifying an object for its lifetime. IDs can be reused and have no shared meaning across Python processes. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#object-ids-across-runs)

### Identity

Which specific object a reference reaches. `a is b` checks whether both expressions reach the same object. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#equality-and-identity)

### Immutable object

An object whose value cannot change after creation. Concatenation produces a string value without altering the original string. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Import

An operation that loads a module if needed and makes it or selected names available to the importing code. Loading a source module normally runs its top-level statements. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#what-runs-during-an-import)

### Integer constant reuse

An implementation choice to share an integer constant in compiled code. CPython can use the same object for repeated large integer literals compiled together. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#integer-reuse-in-cpython)

### Interpreter

The software that executes a program. In CPython, interpreter machinery evaluates bytecode. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Memo

A dictionary used during one deep copy to remember copies of objects already handled. Reusing those copies is called memoization. Two references to one original list can then point to one copied list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#a-deep-copy-can-isolate-nested-data)

### Module

A unit of Python code, often stored in a single file. A module can expose data and functions to code that imports it. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#what-runs-during-an-import)

### Mutable object

An object that can change in place. `items.append("tea")` changes an existing list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Mutation

A change to an existing object. When two names refer to one list, appending through either name changes the list reached by both. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Native machine instructions

Instructions encoded for a processor to run directly. In the normal interpreter path, the processor runs CPython's native instructions while CPython evaluates Python bytecode. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Numeric equality

Equality based on numeric values across compatible types. For example, `4 == 4.0` is true. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#numeric-equality-across-types)

### Object

A Python entity with identity, type, and value. A string, integer, and list are all objects. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

### Object graph

Objects connected by references. An order dictionary can point to a list that points to item dictionaries. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#shallow-and-deep-copies)

### Python virtual machine

A common name for Python bytecode execution machinery in an implementation such as CPython. It evaluates instructions from a code object. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Reassignment

Assigning to an already bound name. `preview = []` can rebind `preview` while leaving the previous list intact. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Reference

A way to reach a particular object. The value stored under `"items"` in a dictionary can refer to a list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

### Runtime conversion

Converting a value while the program is running. For example, `int("5000")` turns text into an integer value. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#integer-reuse-in-cpython)

### Shallow copy

A fresh outer container with references to the original elements or values. `record.copy()` can leave `record["items"]` shared. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#shallow-and-deep-copies)

### Singleton

An object provided as a single instance. Names bound to `None` in an interpreter all refer to its one `None` object. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#equality-and-identity)

### Small-integer cache

A collection of reusable objects for a range of integer values. CPython uses it for values from `-5` through `256` in the version used here. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#integer-reuse-in-cpython)

### Source code

The program text a developer writes. `print("hello")` is Python source code. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Strong typing

An informal description of a language whose operations generally enforce type compatibility. Adding a string and integer with `+` raises `TypeError`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

### Top-level code

Statements in a module outside functions and classes. These run when Python first loads a normal source module in a process. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#what-runs-during-an-import)

### Type

The kind of an object, which determines its supported behavior. `type([])` gives `list`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)
