### Scenario A - Same Values, Different Objects.

print("===== Scenario A =====")

# Create two independent lists
list1 = [10, 20, 30]
list2 = [10, 20, 30]

# Compare values
print("Value Equality (==):", list1 == list2)

# Compare object identity
print("Object Identity (is):", list1 is list2)

# Compare object IDs
print("ID of list1:", id(list1))
print("ID of list2:", id(list2))

# Check whether IDs are equal
print("Are IDs equal?:", id(list1) == id(list2))


### Scenario B — Two names referencing the same object

print("\n===== Scenario B =====")

list_a = [10, 20, 30]
list_b = list_a

# Compare values
print("Value Equality (==):", list_a == list_b)

# Compare object identity
print("Object Identity (is):", list_a is list_b)

# Compare object IDs
print("ID of list_a:", id(list_a))
print("ID of list_b:", id(list_b))

# Check whether IDs are equal
print("Are IDs equal?:", id(list_a) == id(list_b))



### Scenario C — Small integer caching

print("\n===== Scenario C =====")

a = 5
b = 5

# Compare values
print("Value Equality (==):", a == b)

# Compare object identity
print("Object Identity (is):", a is b)

# Check whether IDs are equal
print("Are IDs equal?:", id(a) == id(b))
# CPython caches and reuses integer objects from -5 to 256.
# Therefore, a and b reference the same integer object.
# This is a CPython implementation detail, not a Python language guarantee.


### Scenario D — Larger integer objects

print("\n===== Scenario D =====")

x = int('1000')
y = int('1000')
# Converting a string to a larger integer creates a separate
# integer object in each of these calls in CPython.
# Both objects have equal values but different identities.

# Compare values
print("Value Equality (==):", x == y)

# Compare object identity
print("Object Identity (is):", x is y)

# Check whether IDs are equal
print("Are IDs equal?:", id(x) == id(y))


### Scenario E — Practical backend scenario
# Imagine you receive two independent API requests containing identical user information.

# The data in each request is:
# {
#     "user_id": 101,
#     "name": "John",
#     "role": "customer"
# }

# Represent these requests using two independent Python dictionaries.
# Then create a third variable that references the first request dictionary without copying it.

# Your program must demonstrate the following comparisons:
# Comparison	            Value equality	Identity
# Request 1 vs Request 2	True	        False
# Request 1 vs Request 3	True	        True
# Request 2 vs Request 3	True	        False

# Add a comment explaining why two API requests containing identical information do not necessarily represent the same Python object.

print("\n===== Scenario E =====")

request_1 = {
    "user_id": 101,
    "name": "John",
    "role": "customer"
}
request_2 = {
    "user_id": 101,
    "name": "John",
    "role": "customer"
}

request_3 = request_1  # This references the same object as request_1

# Independent API request dictionaries can contain identical data
# while being separate objects.
# Assigning request_1 to request_3 creates another reference,
# not a new dictionary.

# Compare values and identities
print("Request 1 vs Request 2 - Value Equality (==):", request_1 == request_2)
print("Request 1 vs Request 2 - Object Identity (is):", request_1 is request_2)
print("Request 1 vs Request 3 - Value Equality (==):", request_1 == request_3)
print("Request 1 vs Request 3 - Object Identity (is):", request_1 is request_3)
print("Request 2 vs Request 3 - Value Equality (==):", request_2 == request_3)
print("Request 2 vs Request 3 - Object Identity (is):", request_2 is request_3)


# Scenario F — Independent empty lists

print("\n===== Scenario F =====")

empty_list_a = []
empty_list_b = []

print("Value Equality:", empty_list_a == empty_list_b)
print("Object Identity:", empty_list_a is empty_list_b)

# Equal contents but different list objects.


# Scenario G — Independent empty dictionaries

print("\n===== Scenario G =====")

empty_dict_a = {}
empty_dict_b = {}

print("Value Equality:", empty_dict_a == empty_dict_b)
print("Object Identity:", empty_dict_a is empty_dict_b)

# Equal contents but different dictionary objects.


# Scenario H — Integer and boolean

print("\n===== Scenario H =====")

integer_value = 1
boolean_value = True

print("Value Equality:", integer_value == boolean_value)
print("Object Identity:", integer_value is boolean_value)
print("Integer Type:", type(integer_value))
print("Boolean Type:", type(boolean_value))

# bool is a subclass of int.
# True behaves like 1 in numeric comparisons,
# but they are different objects with different types.


# Scenario I — Integer and float

print("\n===== Scenario I =====")

integer_number = 10
float_number = 10.0

print("Value Equality:", integer_number == float_number)
print("Object Identity:", integer_number is float_number)
print("Integer Type:", type(integer_number))
print("Float Type:", type(float_number))

# Python supports equality comparisons between numeric types.
# Equal numeric values do not imply identical objects.


# Scenario J — None singleton

print("\n===== Scenario J =====")

none_a = None
none_b = None

print("Value Equality:", none_a == none_b)
print("Object Identity:", none_a is none_b)

# None is a singleton object.
# Both variables reference the same None object.