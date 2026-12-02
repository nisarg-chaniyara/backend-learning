### Scenario A — Mutation and reassignment
print("\n===== Scenario A =====")

original = [10, 20]
reference = original

reference.append(30)

print("Original list after mutation:", original)
print("Reference list after mutation:", reference)
print("Are original and reference the same object?:", original is reference)

reference = [100, 200]
reference.append(300)

print("Original list after reassignment:", original)
print("Reference list after reassignment:", reference)
print("Are original and reference the same object after reassignment?:", original is reference)


### Scenario B — Shallow copy and deep copy
print("\n===== Scenario B =====")

original_user = {
    "name": "John",
    "skills": ["Python", "Flutter"],
    "address": {
        "city": "Ahmedabad"
    }
}

import copy
shallow_user = original_user.copy()
deep_user = copy.deepcopy(original_user)

shallow_user["name"] = "David"
shallow_user["skills"].append("Django")
shallow_user["address"]["city"] = "Mumbai"

deep_user["skills"].append("FastAPI")
deep_user["address"]["city"] = "Pune"

print("Original user after shallow copy mutation:", original_user)
print("Shallow copy user after mutation:", shallow_user)
print("Deep copy user after mutation:", deep_user)

# Identity checks
print("Are original_user and shallow_user the same object?:", original_user is shallow_user)
print("Are original_user and deep_user the same object?:", original_user is deep_user)
print("Are shallow_user and deep_user the same object?:", shallow_user is deep_user)
print("Are original_user['skills'] and shallow_user['skills'] the same object?:", original_user["skills"] is shallow_user["skills"])
print("Are original_user['address'] and shallow_user['address'] the same object?:", original_user["address"] is shallow_user["address"])
print("Are original_user['skills'] and deep_user['skills'] the same object?:", original_user["skills"] is deep_user["skills"])
print("Are original_user['address'] and deep_user['address'] the same object?:", original_user["address"] is deep_user["address"])
print("Are shallow_user['skills'] and deep_user['skills'] the same object?:", shallow_user["skills"] is deep_user["skills"])
print("Are shallow_user['address'] and deep_user['address'] the same object?:", shallow_user["address"] is deep_user["address"])


### Scenario C — Augmented assignment
list_a = [10, 20]

list_b = list_a

# For built-in lists, augmented assignment (+=) extends
# the existing list in place. Both list_a and list_b
# reference the same list, so both reflect the change.
list_a += [30]

print("List A after augmented assignment:", list_a)
print("List B after augmented assignment:", list_b)
print("Are list_a and list_b the same object after augmented assignment?:", list_a is list_b)

# The + operator creates a new list, and assignment
# binds list_a to that new list. list_b continues
# referencing the original list.
list_a = list_a + [40]
print("List A after reassignment:", list_a)
print("List B after reassignment:", list_b)
print("Are list_a and list_b the same object after reassignment?:", list_a is list_b)


### Scenario D — Tuple immutability
print("\n===== Scenario D =====")

items = [10, 20]
container = (items,)

container[0].append(30)

try:
    container[0] = [100]
except TypeError as e:
    print("Error when trying to reassign a tuple element:", e)

# Augmented assignment first extends the existing list
# in place, then attempts to assign the result back to
# the tuple element.
# The assignment raises TypeError because tuples are
# immutable, but the list mutation is not rolled back.
try:
    container[0] += [40]
except TypeError as e:
    print("Error when trying to use augmented assignment on a tuple element:", e)

print("Items after mutation:", items)
print("Container after mutation:", container)
print("Are items and container[0] the same object?:", items is container[0])


### Scenario E - Deep copy memoization
print("\n===== Scenario E =====")

shared_skills = ["Python"]

original_developers = {
    "developer_1": shared_skills,
    "developer_2": shared_skills
}

# deepcopy() uses a memo dictionary to track objects
# that have already been copied.
# If multiple references point to the same original
# object, deepcopy() reuses its copied object.
# This preserves shared-reference relationships
# without sharing the original mutable object.
cloned_developers = copy.deepcopy(original_developers)
cloned_developers["developer_1"].append("Django")

print("Original developers after deep copy mutation:", original_developers)
print("Cloned developers after deep copy mutation:", cloned_developers)

# Compare the identities of the nested lists within and across both dictionaries.
print("Are original_developers['developer_1'] and original_developers['developer_2'] the same object?:", original_developers["developer_1"] is original_developers["developer_2"])
print("Are cloned_developers['developer_1'] and cloned_developers['developer_2'] the same object?:", cloned_developers["developer_1"] is cloned_developers["developer_2"])
print("Are original_developers['developer_1'] and cloned_developers['developer_1'] the same object?:", original_developers["developer_1"] is cloned_developers["developer_1"])
print("Are original_developers['developer_2'] and cloned_developers['developer_2'] the same object?:",  original_developers["developer_2"] is cloned_developers["developer_2"])