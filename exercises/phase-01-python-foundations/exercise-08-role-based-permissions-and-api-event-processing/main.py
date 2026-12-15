role_permissions = {
    "admin": {
        ("users", "read"),
        ("users", "create"),
        ("users", "update"),
        ("users", "delete"),
        ("posts", "read"),
        ("posts", "create"),
        ("posts", "update"),
        ("posts", "delete"),
        ("reports", "read"),
        ("reports", "export"),
    },
    "manager": {
        ("users", "read"),
        ("posts", "read"),
        ("posts", "update"),
        ("reports", "read"),
        ("reports", "export"),
    },
    "editor": {
        ("posts", "read"),
        ("posts", "create"),
        ("posts", "update"),
    },
    "viewer": {
        ("posts", "read"),
        ("reports", "read"),
    },
}

users = [
    {
        "id": 101,
        "name": " John ",
        "roles": [" ADMIN "],
        "is_active": True,
    },
    {
        "id": 102,
        "name": "Emma",
        "roles": ["Manager", " viewer "],
        "is_active": True,
    },
    {
        "id": 103,
        "name": " Alex ",
        "roles": ["Editor", " VIEWER ", "editor"],
        "is_active": True,
    },
    {
        "id": 104,
        "name": "David",
        "roles": ["viewer"],
        "is_active": True,
    },
    {
        "id": 105,
        "name": "Sarah",
        "roles": ["admin"],
        "is_active": False,
    },
    {
        "id": 106,
        "name": "Michael",
        "roles": [],
        "is_active": True,
    },
    {
        "id": 107,
        "name": "Sophia",
        "roles": ["unknown", " editor "],
        "is_active": True,
    },
    {
        "id": 108,
        "name": "William",
        "roles": ["unknown"],
        "is_active": True,
    },
]

requests = [
    {
        "id": 1001,
        "user_id": 101,
        "resource": " Users ",
        "action": " DELETE ",
    },
    {
        "id": 1002,
        "user_id": 102,
        "resource": "reports",
        "action": "export",
    },
    {
        "id": 1003,
        "user_id": 102,
        "resource": "users",
        "action": "delete",
    },
    {
        "id": 1004,
        "user_id": 103,
        "resource": " Posts ",
        "action": " CREATE ",
    },
    {
        "id": 1005,
        "user_id": 103,
        "resource": "reports",
        "action": "read",
    },
    {
        "id": 1006,
        "user_id": 103,
        "resource": "posts",
        "action": "delete",
    },
    {
        "id": 1007,
        "user_id": 104,
        "resource": "posts",
        "action": "read",
    },
    {
        "id": 1008,
        "user_id": 104,
        "resource": "reports",
        "action": "export",
    },
    {
        "id": 1009,
        "user_id": 105,
        "resource": "users",
        "action": "read",
    },
    {
        "id": 1010,
        "user_id": 106,
        "resource": "posts",
        "action": "read",
    },
    {
        "id": 1011,
        "user_id": 107,
        "resource": "posts",
        "action": "update",
    },
    {
        "id": 1012,
        "user_id": 108,
        "resource": "posts",
        "action": "read",
    },
    {
        "id": 1013,
        "user_id": 999,
        "resource": "posts",
        "action": "read",
    },
    {
        "id": 1014,
        "user_id": 101,
        "resource": "payments",
        "action": "read",
    },
    {
        "id": 1015,
        "user_id": 101,
        "resource": "posts",
        "action": "publish",
    },
    {
        "id": 1016,
        "user_id": 101,
        "resource": "",
        "action": "read",
    },
    {
        "id": 1017,
        "user_id": 101,
        "resource": "posts",
        "action": None,
    },
    {
        "id": 1018,
        "user_id": True,
        "resource": "posts",
        "action": "read",
    },
    {
        "id": 1019,
        "user_id": " 103 ",
        "resource": "posts",
        "action": "update",
    },
    {
        "id": 1020,
        "user_id": 104,
        "resource": "users",
        "action": "read",
    },
    {
        "id": 1021,
        "user_id": 101,
        "resource": "reports",
        "action": "delete",
    },
    {
        "id": 1022,
        "user_id": 105,
        "resource": "payments",
        "action": "publish",
    },
    {
        "id": 1023,
        "user_id": 999,
        "resource": "payments",
        "action": "publish",
    },
    {
        "id": 1024,
        "user_id": 101,
        "resource": "payments",
        "action": "publish",
    },
]

filter_status = "denied"
filter_resource = "posts"
page_size = 2


# Task 1 — Normalize user and request data
print(
    "******************* Task 1 — Normalize user and request data ***********************"
)
normalised_users = [{**user, "roles": list(user["roles"])} for user in users]
normalised_requests = [{**req} for req in requests]

for user in normalised_users:
    user["name"] = user["name"].strip()
    unique_roles = []
    seen_roles = set()
    for role in user["roles"]:
        normalised_role = role.strip().lower()

        if normalised_role != "" and normalised_role not in seen_roles:
            unique_roles.append(normalised_role)
            seen_roles.add(normalised_role)

    user["roles"] = unique_roles

print(normalised_users)

for request in normalised_requests:
    if type(request["user_id"]) is str:
        request["user_id"] = request["user_id"].strip()
        if request["user_id"].isascii() and request["user_id"].isdecimal():
            request["user_id"] = int(request["user_id"])

    if type(request["resource"]) is str:
        request["resource"] = request["resource"].strip().lower()
    if type(request["action"]) is str:
        request["action"] = request["action"].strip().lower()

print(normalised_requests)

# Task 2 — Build lookup indexes
print("******************* Task 2 — Build lookup indexes ***********************")
users_by_id = {user["id"]: user for user in normalised_users}

permissions_by_role = {key: set(value) for key, value in role_permissions.items()}

valid_resources = set()
valid_actions = set()
for permission in role_permissions.values():
    for resource, action in permission:
        valid_resources.add(resource)
        valid_actions.add(action)


# Task 3 — Calculate effective permissions
print(
    "******************* Task 3 — Calculate effective permissions ***********************"
)
effective_permissions_by_user = {}
unknown_roles_by_user = {}
for user in normalised_users:
    permissions = set()
    unknown_roles = set()
    for role in user["roles"]:
        if role in permissions_by_role:
            permissions.update(permissions_by_role[role])
        else:
            unknown_roles.add(role)

    effective_permissions_by_user[user["id"]] = permissions
    unknown_roles_by_user[user["id"]] = unknown_roles

print(effective_permissions_by_user)
print(unknown_roles_by_user)

# Task 4 — Validate and authorize API requests
print(
    "******************* Task 4 — Validate and authorize API requests ***********************"
)
allowed_requests = []
denied_requests = []

for req in normalised_requests:
    result = {
        "request_id": req["id"],
        "user_id": req["user_id"],
        "resource": req["resource"],
        "action": req["action"],
    }
    if type(req["user_id"]) is not int or req["user_id"] <= 0:
        result["reason"] = "Invalid user ID"
        denied_requests.append(result)
        continue

    if type(req["resource"]) is not str or not req["resource"]:
        result["reason"] = "Invalid resource"
        denied_requests.append(result)
        continue

    if type(req["action"]) is not str or not req["action"]:
        result["reason"] = "Invalid action"
        denied_requests.append(result)
        continue

    if req["user_id"] not in users_by_id:
        result["reason"] = "User not found"
        denied_requests.append(result)
        continue

    if not users_by_id[req["user_id"]]["is_active"]:
        result["reason"] = "Inactive user"
        denied_requests.append(result)
        continue

    if req["resource"] not in valid_resources:
        result["reason"] = "Unknown resource"
        denied_requests.append(result)
        continue

    if req["action"] not in valid_actions:
        result["reason"] = "Unknown action"
        denied_requests.append(result)
        continue

    if (req["resource"], req["action"]) not in effective_permissions_by_user[
        req["user_id"]
    ]:
        result["reason"] = "Permission denied"
        denied_requests.append(result)
        continue

    allowed_requests.append(result)

print("ALLOWED REUESTS : ", allowed_requests)
print("DENIED REUESTS : ", denied_requests)


# Task 5 — Generate structured audit logs
print(
    "******************* Task 5 — Generate structured audit logs ***********************"
)
audit_logs = []
allowed_request_ids = {req["request_id"] for req in allowed_requests}
denied_reasons_by_id = {req["request_id"]: req["reason"] for req in denied_requests}

for req in normalised_requests:
    request = {
        "request_id": req["id"],
        "user_id": req["user_id"],
        "user_name": (
            users_by_id[req["user_id"]]["name"]
            if type(req["user_id"]) is int
            and req["user_id"] > 0
            and req["user_id"] in users_by_id
            else None
        ),
        "resource": req["resource"],
        "action": req["action"],
    }

    if req["id"] in allowed_request_ids:
        request["reason"] = None
        request["status"] = "allowed"

    if req["id"] in denied_reasons_by_id:
        request["reason"] = denied_reasons_by_id[req["id"]]
        request["status"] = "denied"

    audit_logs.append(request)

print(audit_logs)

# Task 6 — Generate usage statistics
print("******************* Task 6 — Generate usage statistics ***********************")
active_users = [user for user in normalised_users if user["is_active"]]

denial_reasons = {}
for req in denied_requests:
    denial_reasons[req["reason"]] = denial_reasons.get(req["reason"], 0) + 1

resource_counts = {}
for req in audit_logs:
    resource = req["resource"]
    if  type(resource) is str and resource:
        resource_counts[resource] = resource_counts.get(resource, 0) + 1

user_request_counts = {
    user["id"]: 0 for user in normalised_users
}
for req in audit_logs:
    user_id = req["user_id"]
    if req["user_name"] is not None:
        user_request_counts[user_id] += 1

summary = {
    "total_users" : len(normalised_users),
    "active_users" : len(active_users),
    "inactive_users" : len(normalised_users) - len(active_users),
    "total_requests" : len(audit_logs),
    "allowed_requests" : len(allowed_requests),
    "denied_requests" : len(denied_requests),
    "denial_reasons" : denial_reasons,
    "resource_counts" : resource_counts,
    "user_request_counts" : user_request_counts,
}

print(summary)

# Task 7 — Filter and paginate audit records
filtered_audit_logs = []
page_number = 1

# Step 1 — Filter records
filtered_audit_logs = [
    log
    for log in audit_logs
    if (filter_resource is None or log["resource"] == filter_resource)
    and (filter_status is None or log["status"] == filter_status)
]

# Step 2 — Calculate pagination metadata
total_filtered_records = len(filtered_audit_logs)
total_pages = (total_filtered_records // page_size) + (1 if total_filtered_records % page_size > 0 else 0)

start = (page_number - 1) * page_size
end = start + page_size

# Step 3 — Generate pages

first_page = filtered_audit_logs[:page_size]
second_page = filtered_audit_logs[page_size:page_size * 2]

first_page_has_next = 1 < total_pages
second_page_has_next = 2 < total_pages