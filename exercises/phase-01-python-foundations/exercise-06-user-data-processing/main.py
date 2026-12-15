import copy
import json

users = [
    {
        "id": 101,
        "name": "  John Doe  ",
        "email": "  JOHN@GMAIL.COM ",
        "age": " 25 ",
        "is_active": True
    },
    {
        "id": 102,
        "name": "Alex Smith",
        "email": "alex@gmail.com",
        "age": 30,
        "is_active": False
    },
    {
        "id": 103,
        "name": "   ",
        "email": "david@gmail.com",
        "age": 22,
        "is_active": True
    },
    {
        "id": 104,
        "name": "Michael",
        "email": None,
        "age": 28,
        "is_active": True
    },
    {
        "id": 105,
        "name": "Sarah",
        "email": "sarah@gmail.com",
        "age": "17",
        "is_active": True
    },
    {
        "id": 106,
        "name": "John",
        "email": "john@gmail.com",
        "age": 27,
        "is_active": True
    },
    {
        "id": 107,
        "name": "Emma",
        "email": "  EMMA@GMAIL.COM  ",
        "age": "24",
        "is_active": True
    },
    {
        "id": 108,
        "name": "Robert",
        "email": "robertgmail.com",
        "age": 35,
        "is_active": True
    },
    {
        "id": 109,
        "name": "William",
        "email": "william@gmail.com",
        "age": None,
        "is_active": True
    },
    {
        "id": 110,
        "name": "Sophia",
        "email": "sophia@gmail.com",
        "age": 65,
        "is_active": False
    }
]


### Task 1: Normalize user data
print("***************** Task 1: Normalizing user data... *********************")
normalised_users = copy.deepcopy(users)
for user in normalised_users:
    if isinstance(user["name"], str):
        user["name"] = user["name"].strip()
    if isinstance(user["email"], str):
        user["email"] = user["email"].strip().lower()
    if isinstance(user["age"], str):
        user["age"] = user["age"].strip()
        if user["age"].isascii() and user["age"].isdecimal():
           user["age"] = int(user["age"])

print(json.dumps(normalised_users, indent=2))

### Task 2 & 3 & 4: Validate user data and Efficient duplicate detection and Categorize users
print("***************** Task 2 & 3 & 4: Validating user data and detecting duplicates... *********************")
valid_users_emails = set()
accepted_users = []
rejected_users = []
for user in normalised_users:
    if not isinstance(user["name"], str) or not user["name"]:
        rejected_users.append({"id": user["id"], "reason": "Invalid name"})
        continue
    if not isinstance(user["email"], str) or not user["email"]:
        rejected_users.append({"id": user["id"], "reason": "Missing email"})
        continue
    if any(char.isspace() for char in user["email"]) or user["email"].count("@") != 1 or user["email"].startswith("@") or user["email"].endswith("@"):
        rejected_users.append({"id": user["id"], "reason": "Invalid email"})
        continue
    if type(user["age"]) is not int:
        rejected_users.append({"id": user["id"], "reason": "Invalid age"})
        continue
    if not 18 <= user["age"] <= 65:
        rejected_users.append({"id": user["id"], "reason": "Age out of range"})
        continue
    if not isinstance(user["is_active"], bool):
        rejected_users.append({"id": user["id"], "reason": "Invalid active status"})
        continue
    if user["email"] in valid_users_emails:
        rejected_users.append({"id": user["id"], "reason": "Duplicate email"})
        continue

    accepted_users.append(user)
    valid_users_emails.add(user["email"])

print("Accepted users: ", json.dumps(accepted_users, indent=2))
print("Rejected users: ",  json.dumps(rejected_users, indent=2))


### Task 5: Extract active and inactive users
print("***************** Task 5: Extracting active and inactive users... *********************")

active_user_ids = [user["id"] for user in accepted_users if user["is_active"]]
inactive_user_ids = [user["id"] for user in accepted_users if not user["is_active"]]

print("Active user IDs: ", active_user_ids)
print("Inactive user IDs: ", inactive_user_ids)


### Task 6: Create an efficient user lookup
print("***************** Task 6: Creating an efficient user lookup... *********************")

users_by_id = {user["id"]: user for user in accepted_users}

print(users_by_id.get(101))
print(users_by_id.get(999))


### Task 7: Generate a summary report
print("***************** Task 7: Generating a summary report... *********************")

duplicate_count = sum(1 for user in rejected_users if user["reason"] == "Duplicate email")
summary = {
    "total_users": len(users),
    "accepted_users": len(accepted_users),
    "rejected_users": len(rejected_users),
    "active_users": len(active_user_ids),
    "inactive_users": len(inactive_user_ids),
    "duplicate_users": duplicate_count
}

print("Summary report: ", json.dumps(summary, indent=2))