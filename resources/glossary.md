# Glossary

Terms introduced in Phase 1, Lesson 1. Add new entries when the relevant lesson introduces them.

### Alias

A second name or route to the same object. After `b = a`, both names can reach the same list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Binding

An association between a name and an object. `items = []` binds `items` to a list. Rebinding changes the association. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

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

### Deep copy

A recursive copy that follows object-specific rules. `deepcopy(record)` can give an ordinary nested list its own copy. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#shallow-and-deep-copies)

### Dynamic typing

Types belong to runtime objects and a name can be rebound to objects of different types. `value = 10` can be followed by `value = "10"`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

### Equality

Whether objects compare as equal under the relevant type’s rules. Two distinct lists of the same strings can compare equal with `==`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#equality-and-identity)

### Identity

Which specific object a reference reaches. `a is b` checks whether both expressions reach the same object. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#equality-and-identity)

### Immutable object

An object whose value cannot change after creation. Concatenation produces a string value without altering the original string. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Interpreter

The software that executes a program. In CPython, interpreter machinery evaluates bytecode. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Memo

The collection of objects already handled during a deep copy. It can make two references to one original list point to one copied list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#a-deep-copy-can-isolate-nested-data)

### Mutable object

An object that can change in place. `items.append("tea")` changes an existing list. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

### Mutation

A change to an existing object. When two names refer to one list, appending through either name changes the list reached by both. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#mutation-reassignment-and-shared-references)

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

### Shallow copy

A fresh outer container with references to the original elements or values. `record.copy()` can leave `record["items"]` shared. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#shallow-and-deep-copies)

### Source code

The program text a developer writes. `print("hello")` is Python source code. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#from-source-code-to-execution)

### Strong typing

An informal description of a language whose operations generally enforce type compatibility. Adding a string and integer with `+` raises `TypeError`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)

### Type

The kind of an object, which determines its supported behavior. `type([])` gives `list`. [Lesson 1](../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#objects-names-and-typing)
