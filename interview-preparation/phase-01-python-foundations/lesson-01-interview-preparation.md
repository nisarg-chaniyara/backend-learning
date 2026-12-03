# Lesson 1 interview preparation

All eight topics were completed, as reported by the learner. Use these questions for revision and predict each example's output before reading the verified result. The [lesson notes](../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md) contain the longer explanations. The [assessment record](../../assessments/phase-01-python-foundations/README.md) captures completion evidence.

## 1. Python execution mechanism

**Interview questions.** What happens when CPython runs a Python file? What instructions does the CPU execute?

**Short answer.** CPython turns source into bytecode and evaluates that bytecode. The CPU runs the native machine instructions of the interpreter.

**Technical explanation.** The parser builds an abstract syntax tree (AST), a tree of the source's grammatical structure. The compiler uses it to build a code object containing bytecode and other execution information. The bytecode evaluator, often called the Python Virtual Machine, implements these operations in the interpreter. The standard CPython execution path is an implementation choice. Python can be implemented with other execution strategies.

**Predict the output.** Does parsing or compiling print 6? Which line actually runs the multiplication and calls print?

```python
import ast

tree = ast.parse('print(2 * amount)')
code = compile(tree, "<interview>", "exec")
print(type(tree).__name__, type(code).__name__)
exec(code, {"amount": 3})
```

Output checked on CPython 3.14.9.

```text
Module code
6
```

**Walkthrough.** `ast.parse()` gives a module syntax tree. `compile()` turns that tree into a code object. The first print inspects their types. `exec()` evaluates the code, looks up `amount` in the supplied namespace, and produces the second line.

**Common misconception.** Expecting the CPU to execute Python bytecode directly confuses interpreter instructions with machine instructions.

**Backend application.** A server can import a module that registers routes. Compilation prepares the code, and evaluating the module actually registers the routes.

**Can I rely on the same opcode names every Python version?** No. CPython bytecode is version-specific. Check disassembly with the runtime you are investigating.

## 2. Dynamic typing versus strong typing

**Interview questions.** What does dynamic typing mean? How can Python also be described as strongly typed?

**Short answer.** Objects have types at runtime, and one name can refer to objects of different types. Operations still enforce rules about which types they accept.

**Technical explanation.** Dynamic typing is about when type constraints are applied. Strong typing is an informal description of how type compatibility is enforced. Python permits some mixed-type operations, including integer plus float. Adding a string to an integer with `+` raises `TypeError`. An explicit conversion can supply the needed type.

**Predict the output.** What types are printed? Which calculation is accepted and which raises a caught error?

```python
value = 4
print(type(value).__name__)
value = "4"
print(type(value).__name__)
print(int(value) + 0.5)
try:
    print(value + 1)
except TypeError:
    print("TypeError")
```

Output checked on CPython 3.14.9.

```text
int
str
4.5
TypeError
```

**Walkthrough.** The first assignment binds the name to an integer. The second rebinds it to a string. `int(value)` gives an integer for the calculation. The last addition still uses the string and triggers the handler.

**Common misconception.** Saying a variable's type changed is imprecise. The name was rebound. Saying mixed types always fail is also incorrect.

**Backend application.** A request parser can deliver quantities as text. Validate and convert them at the boundary before doing arithmetic.

**Does annotating a name as `int` make Python reject a later assignment at runtime?** An annotation alone does not enforce this. A static checker or runtime validator can enforce its own rules.

## 3. Python object and reference model

**Interview questions.** What does assignment do? What is the difference between an alias and a copy?

**Short answer.** Assignment binds a name to an object. Two names can reach the same object, so a mutation through either name is visible through both.

**Technical explanation.** An object has an identity, type, and value. Names and container entries can reference objects. Rebinding a name changes the object reached through that name. It leaves other references in place.

**Predict the output.** Does appending change both lists? Which object does the name `view` reach after the final assignment?

```python
record = {"tags": ["new"]}
view = record
view["tags"].append("review")
view = {"tags": ["archived"]}
print(record["tags"], view["tags"])
```

Output checked on CPython 3.14.9.

```text
['new', 'review'] ['archived']
```

**Walkthrough.** Both names first reach one dictionary. The append mutates its nested list. The next assignment creates another dictionary and binds only `view` to it.

**Common misconception.** Assuming `view = record` copies the dictionary would predict that the first append is invisible through `record`.

**Backend application.** If a billing helper mutates an in-memory order passed to it, code holding that same order reference sees the mutation.

**Does passing an object to a function copy it?** No. The parameter is bound to the object supplied. Rebinding the parameter changes the local name, while mutating the object affects aliases.

## 4. Object identity and integer caching

**Interview questions.** How do `is` and `==` differ? Why might equal integers have the same identity?

**Short answer.** Use `is` to check for one shared object and `==` to compare numeric values. CPython can reuse immutable integer objects.

**Technical explanation.** Identity is stable for the life of an object. CPython can reuse small integers and can reuse constants within compiled code. These are distinct mechanisms. The following conversion example avoids relying on how source integer literals are pooled. Its exact identity results are observations for CPython 3.14.9.

**Predict the output.** Which pairs compare equal by value? Which pairs share an identity in the verified runtime?

```python
small_a, small_b = int("7"), int("7")
large_a, large_b = int("5000"), int("5000")
print(small_a == small_b, small_a is small_b)
print(large_a == large_b, large_a is large_b)
```

Output checked on CPython 3.14.9.

```text
True True
True False
```

**Walkthrough.** The two conversions of `7` return a shared cached integer in this runtime. The two conversions of `5000` produce equal integers in separate objects. The equality results are what an application can depend on.

**Common misconception.** A passing `is` comparison for one small integer does not make it a valid numeric comparison.

**Backend application.** Compare two order numbers or quantities with `==`. Use a durable order identifier when tracking orders across processes.

**When is `is` appropriate in everyday code?** Use it to check for the singleton `None` or when an API expressly requires the exact same object.

## 5. Mutable and immutable objects

**Interview questions.** What does it mean for an object to be mutable? Can a tuple contain data that changes?

**Short answer.** A mutable object can change in place. A tuple fixes its element references, and a mutable object reached through one of those references can still change.

**Technical explanation.** A list append changes the existing list. Strings have fixed contents. Concatenating strings yields a value that can be assigned to a name or container entry. With a tuple containing a list, modifying the list leaves the tuple slot pointing to the same object.

**Predict the output.** What does the tuple show after the append? Does assigning a new string to `label` alter `original`?

```python
tags = ["draft"]
bundle = (tags,)
tags.append("ready")
original = "open"
label = original
label = label + "!"
print(bundle)
print(original, label)
```

Output checked on CPython 3.14.9.

```text
(['draft', 'ready'],)
open open!
```

**Walkthrough.** `bundle` stores a reference to `tags`. The list changes through that reference. Both string names initially refer to `open`. Concatenation and reassignment make `label` reach `open!`.

**Common misconception.** Putting a mutable object in a tuple does not make that object immutable.

**Backend application.** A tuple can fix the order of message records while the dictionaries it contains still change if code mutates them.

**Why can `bundle[0] += ["done"]` change the list and raise an error?** Python extends the list first. Writing the result back to the tuple slot raises `TypeError`. Both references still reach the list, which now contains the new item. [Before-and-after diagram](../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#testing-expected-exceptions)

## 6. Shallow copy versus deep copy

**Interview questions.** What does each copy operation isolate? Does a deep copy recreate every value?

**Short answer.** A shallow copy creates a new outer container and shares nested references. For ordinary lists and dictionaries, a deep copy also isolates nested mutable containers and may reuse immutable values.

**Technical explanation.** Replacing an entry in an independent outer dictionary changes only that dictionary. Following a shared reference and writing to its nested dictionary changes that shared object. Deep copy applies the types' copying rules and can safely reuse ordinary strings and integers.

**Predict the output.** Which object shows the updated zone? Why does the original keep its state even though its nested zone changes?

```python
from copy import deepcopy

base = {"state": "new", "delivery": {"zone": "A"}}
preview = base.copy()
snapshot = deepcopy(base)
preview["state"] = "queued"
preview["delivery"]["zone"] = "B"
print(base["state"], base["delivery"]["zone"])
print(snapshot["state"], snapshot["delivery"]["zone"])
```

Output checked on CPython 3.14.9.

```text
new B
new A
```

**Walkthrough.** The shallow copy gets its own state entry and keeps the shared delivery dictionary. The deep copy was taken before the edits and has its own delivery dictionary. Only the shallow copy's state changes, while the delivery edit is visible through both shallow and original paths.

**Common misconception.** The statement that deep copy creates a different object at every path is too strong. Immutable values may be reused, and repeated references can still converge in the clone.

**Backend application.** Use a deep copy for a historical snapshot of ordinary nested order data, or construct an explicit snapshot containing only the fields the history needs.

**When is a shallow copy enough?** When only the outer entries change or when the nested values are safe to share.

## 7. Deep copy memoization

**Interview questions.** How does a deep copy handle repeated references and cycles?

**Short answer.** During one copy operation, a memo maps already-seen originals to their results. This preserves sharing inside the copied graph and lets copying close cycles.

**Technical explanation.** For ordinary lists and dictionaries, deep copy registers a new container before descending into its children. If another path reaches an already seen original, the memo supplies that container. The result can preserve relationships while using separate mutable objects.

**Predict the output.** Which two paths share a list after copying? Where does the cycle in the copy point?

```python
from copy import deepcopy

items = []
original = {"primary": items, "secondary": items}
items.append(original)
clone = deepcopy(original)
print(clone["primary"] is clone["secondary"])
print(clone["primary"] is items)
print(clone["primary"][0] is clone)
```

Output checked on CPython 3.14.9.

```text
True
False
True
```

**Walkthrough.** Two dictionary keys reach one list. The list points back to the original dictionary. Deep copy makes a new dictionary and list, reuses the new list for the second key, and uses the memo to make the list point back to the copied dictionary.

**Common misconception.** Preserving aliases concerns paths inside the clone. It does not require sharing the original mutable containers.

**Backend application.** If two components intentionally reference the same list in an in-memory model, a snapshot can preserve that relationship without letting snapshot edits affect the live model.

**Will two ordinary calls to `deepcopy(original)` share the same copied list?** With the default memo, the calls are independent. Each makes its own copy of the ordinary list.

## 8. Shared mutable state in backend applications

**Interview questions.** How can one request affect another through a shared default? How would you prevent it?

**Short answer.** A shared mutable field can carry customer-specific changes into a later request. Create request-owned mutable objects and test two requests in sequence.

**Technical explanation.** Two outer dictionaries can be independent and still point to a common nested list. A sequential second request can observe changes even when there is no concurrency. Use fresh construction, a factory, or an appropriate copy strategy for the fields each request owns.

**Predict the output.** Does the second request start empty? What does the independently created third record contain?

```python
template = {"items": []}
first = template.copy()
first["items"].append("cable")
second = template.copy()
third = {"items": []}
print(second["items"])
print(third["items"])
```

Output checked on CPython 3.14.9.

```text
['cable']
[]
```

**Walkthrough.** The first outer copy shares the template's list. Appending changes that shared list. The second outer copy reaches the same contaminated list. The third dictionary creates a fresh list.

**Common misconception.** Assuming that request isolation follows from two distinct outer dictionaries misses the shared nested references.

**Backend application.** A leaked order item can expose customer data and lead to wrong totals or charges. Use a test that creates two requests and checks the second after mutating the first.

**Would a lock fix this example?** A lock can control simultaneous access. A later request would still read the old data if both requests use the same mutable object. Fix ownership or reset deliberately shared state according to its contract.

## Corrections from interview preparation

These points were clarified during preparation. Independent reassessment of these corrections is unrecorded.

| Initial misconception | Corrected understanding |
| --- | --- |
| The CPU directly executes Python bytecode. | CPython's interpreter evaluates the bytecode. The CPU executes native machine instructions. |
| Types belong to names. | Types belong to objects. Reassigning a name can make it refer to an object of a different type. |
| Different types always fail when used together. | Compatibility depends on the operation and types involved. An integer and a float can participate in the same arithmetic operation. |
| Integer identity compares numeric values. | `==` compares numeric values. `is` checks whether both references reach the same object. |
| Deep copy duplicates every immutable value. | Ordinary strings and integers can be reused. |
| Deep copy memoization shares original and copied mutable objects. | Memoization preserves shared paths inside the copied structure. The copied ordinary mutable containers have distinct identities from the originals. |
| Assigning an immutable value inside a shared dictionary cannot affect other references. | The assignment updates the dictionary entry. Every reference to that dictionary can observe the new entry while the previous immutable object stays unchanged. |

All eight code examples matched their displayed output on CPython 3.14.9 on 2026-12-02. See the [lesson verification record](../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#verification).
