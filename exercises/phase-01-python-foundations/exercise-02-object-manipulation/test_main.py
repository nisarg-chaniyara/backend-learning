
import main


# ============================================================
# Scenario A — Mutation and reassignment
# ============================================================

# Verify final states from main.py.
assert main.original == [10, 20, 30]
assert main.reference == [100, 200, 300]
assert main.original is not main.reference

# Independently verify intermediate mutation behaviour.
original = [10, 20]
reference = original

reference.append(30)

assert original == [10, 20, 30]
assert reference == [10, 20, 30]
assert original is reference


# ============================================================
# Scenario B — Shallow copy and deep copy
# ============================================================

# Verify final dictionary values.
assert main.original_user == {
    "name": "John",
    "skills": ["Python", "Flutter", "Django"],
    "address": {
        "city": "Mumbai"
    }
}

assert main.shallow_user == {
    "name": "David",
    "skills": ["Python", "Flutter", "Django"],
    "address": {
        "city": "Mumbai"
    }
}

assert main.deep_user == {
    "name": "John",
    "skills": ["Python", "Flutter", "FastAPI"],
    "address": {
        "city": "Pune"
    }
}

# Verify outer dictionary identities.
assert main.original_user is not main.shallow_user
assert main.original_user is not main.deep_user
assert main.shallow_user is not main.deep_user

# Verify shared nested objects in the shallow copy.
assert main.original_user["skills"] is main.shallow_user["skills"]
assert main.original_user["address"] is main.shallow_user["address"]

# Verify independent nested objects in the deep copy.
assert main.original_user["skills"] is not main.deep_user["skills"]
assert main.original_user["address"] is not main.deep_user["address"]

assert main.shallow_user["skills"] is not main.deep_user["skills"]
assert main.shallow_user["address"] is not main.deep_user["address"]


# ============================================================
# Scenario C — Augmented assignment
# ============================================================

# Verify final states from main.py.
assert main.list_a == [10, 20, 30, 40]
assert main.list_b == [10, 20, 30]
assert main.list_a is not main.list_b

# Independently verify intermediate augmented assignment.
list_a = [10, 20]
list_b = list_a

list_a += [30]

assert list_a == [10, 20, 30]
assert list_b == [10, 20, 30]
assert list_a is list_b


# ============================================================
# Scenario D — Tuple immutability
# ============================================================

# Verify final states from main.py.
assert main.items == [10, 20, 30, 40]
assert main.container == ([10, 20, 30, 40],)
assert main.items is main.container[0]

# Independently verify tuple immutability.
items = [10, 20]
container = (items,)

container[0].append(30)

assert items == [10, 20, 30]
assert container[0] is items

# Verify that replacing a tuple element raises TypeError.
try:
    container[0] = [100]
except TypeError:
    pass
else:
    raise AssertionError("Expected TypeError for tuple assignment")

# Verify that the failed assignment did not modify the list.
assert items == [10, 20, 30]

# Verify that augmented assignment raises TypeError.
try:
    container[0] += [40]
except TypeError:
    pass
else:
    raise AssertionError(
        "Expected TypeError for tuple augmented assignment"
    )

# Verify that the list mutation was not rolled back.
assert items == [10, 20, 30, 40]
assert container == ([10, 20, 30, 40],)
assert container[0] is items


# ============================================================
# Scenario E — Deep copy memoization
# ============================================================

# Verify the original shared list.
assert main.shared_skills == ["Python"]

# Verify the original dictionary.
assert main.original_developers == {
    "developer_1": ["Python"],
    "developer_2": ["Python"]
}

# Verify the cloned dictionary.
assert main.cloned_developers == {
    "developer_1": ["Python", "Django"],
    "developer_2": ["Python", "Django"]
}

# Verify independent outer dictionaries.
assert main.original_developers is not main.cloned_developers

# Verify the original shared-reference relationship.
assert (
    main.original_developers["developer_1"]
    is main.original_developers["developer_2"]
)

# Verify that deepcopy preserved the shared-reference relationship.
assert (
    main.cloned_developers["developer_1"]
    is main.cloned_developers["developer_2"]
)

# Verify independence between original and cloned lists.
assert (
    main.original_developers["developer_1"]
    is not main.cloned_developers["developer_1"]
)

assert (
    main.original_developers["developer_2"]
    is not main.cloned_developers["developer_2"]
)

assert main.original_developers["developer_1"] is main.shared_skills


# ============================================================
# Test completion
# ============================================================

print("\n========================================")
print("All Exercise 02 assertions passed successfully!")
print("========================================")