import main

# Scenario A — Independent lists
assert main.list1 == main.list2
assert main.list1 is not main.list2
assert id(main.list1) != id(main.list2)

# Scenario B — Shared references
assert main.list_a == main.list_b
assert main.list_a is main.list_b
assert id(main.list_a) == id(main.list_b)

# Scenario C — Small integer caching (CPython-specific)
assert main.a == main.b
assert main.a is main.b

# Scenario D — Larger integers (CPython-specific)
assert main.x == main.y
assert main.x is not main.y

# Scenario E — API requests
assert main.request_1 == main.request_2
assert main.request_1 is not main.request_2

assert main.request_1 == main.request_3
assert main.request_1 is main.request_3

assert main.request_2 == main.request_3
assert main.request_2 is not main.request_3

# Scenario F — Empty lists
assert main.empty_list_a == main.empty_list_b
assert main.empty_list_a is not main.empty_list_b

# Scenario G — Empty dictionaries
assert main.empty_dict_a == main.empty_dict_b
assert main.empty_dict_a is not main.empty_dict_b

# Scenario H — Integer and boolean
assert main.integer_value == main.boolean_value
assert main.integer_value is not main.boolean_value

# Scenario I — Integer and float
assert main.integer_number == main.float_number
assert main.integer_number is not main.float_number

# Scenario J — None
assert main.none_a == main.none_b
assert main.none_a is main.none_b

print("\nAll 26 assertions passed successfully!")