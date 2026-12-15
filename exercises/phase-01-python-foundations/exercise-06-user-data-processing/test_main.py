
import ast
import copy
import io
from contextlib import redirect_stdout
from pathlib import Path


# ============================================================
# TEST CONFIGURATION
# ============================================================

MAIN_FILE = Path(__file__).with_name("main.py")
SOURCE_CODE = MAIN_FILE.read_text(encoding="utf-8")

passed_tests = 0
failed_tests = 0


# ============================================================
# TEST HELPERS
# ============================================================

def check(description, condition):
    global passed_tests, failed_tests

    try:
        assert condition, description
    except AssertionError:
        failed_tests += 1
        print(f"FAIL: {description}")
    else:
        passed_tests += 1
        print(f"PASS: {description}")


def make_user(
    user_id,
    name="John Doe",
    email="john@gmail.com",
    age=25,
    is_active=True
):
    return {
        "id": user_id,
        "name": name,
        "email": email,
        "age": age,
        "is_active": is_active
    }


def run_exercise(dataset=None):
    """
    Execute main.py with its original dataset or a custom dataset.

    The original main.py file is never modified.
    """

    tree = ast.parse(SOURCE_CODE, filename=str(MAIN_FILE))
    namespace = {"__name__": "__main__"}

    if dataset is not None:
        assignment_found = False

        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if (
                        isinstance(target, ast.Name)
                        and target.id == "users"
                    ):
                        node.value = ast.Name(
                            id="_test_dataset",
                            ctx=ast.Load()
                        )
                        assignment_found = True

        if not assignment_found:
            raise RuntimeError(
                "Could not find the users assignment in main.py"
            )

        namespace["_test_dataset"] = copy.deepcopy(dataset)

    ast.fix_missing_locations(tree)

    compiled_code = compile(
        tree,
        str(MAIN_FILE),
        "exec"
    )

    # Hide the normal output from main.py during testing.
    with redirect_stdout(io.StringIO()):
        exec(compiled_code, namespace)

    return namespace


def accepted_ids(result):
    return [
        user["id"]
        for user in result["accepted_users"]
    ]


def rejection_reasons(result):
    return {
        user["id"]: user["reason"]
        for user in result["rejected_users"]
    }


def heading(title):
    print(f"\n{'=' * 65}")
    print(title)
    print("=" * 65)


# ============================================================
# TEST GROUP 1: ORIGINAL DATASET
# ============================================================

heading("TEST GROUP 1: Original dataset")

result = run_exercise()

expected_accepted = [
    make_user(101, "John Doe", "john@gmail.com", 25, True),
    make_user(102, "Alex Smith", "alex@gmail.com", 30, False),
    make_user(107, "Emma", "emma@gmail.com", 24, True),
    make_user(110, "Sophia", "sophia@gmail.com", 65, False)
]

expected_rejected = [
    {"id": 103, "reason": "Invalid name"},
    {"id": 104, "reason": "Missing email"},
    {"id": 105, "reason": "Age out of range"},
    {"id": 106, "reason": "Duplicate email"},
    {"id": 108, "reason": "Invalid email"},
    {"id": 109, "reason": "Invalid age"}
]

expected_summary = {
    "total_users": 10,
    "accepted_users": 4,
    "rejected_users": 6,
    "active_users": 2,
    "inactive_users": 2,
    "duplicate_users": 1
}

check(
    "All 10 users are normalized",
    len(result["normalised_users"]) == 10
)

check(
    "Accepted users match expected records and order",
    result["accepted_users"] == expected_accepted
)

check(
    "Rejected users match expected reasons and order",
    result["rejected_users"] == expected_rejected
)

check(
    "Active user IDs are correct",
    result["active_user_ids"] == [101, 107]
)

check(
    "Inactive user IDs are correct",
    result["inactive_user_ids"] == [102, 110]
)

check(
    "Lookup dictionary contains only accepted IDs",
    list(result["users_by_id"]) == [101, 102, 107, 110]
)

check(
    "Existing user lookup returns correct record",
    result["users_by_id"].get(101) == expected_accepted[0]
)

check(
    "Missing user lookup returns None",
    result["users_by_id"].get(999) is None
)

check(
    "Duplicate count is correct",
    result["duplicate_count"] == 1
)

check(
    "Summary matches all expected counts",
    result["summary"] == expected_summary
)

check(
    "Accepted email set contains correct emails",
    result["valid_users_emails"] == {
        "john@gmail.com",
        "alex@gmail.com",
        "emma@gmail.com",
        "sophia@gmail.com"
    }
)


# ============================================================
# TEST GROUP 2: EMPTY INPUT
# ============================================================

heading("TEST GROUP 2: Empty input")

result = run_exercise([])

check(
    "Normalized users are empty",
    result["normalised_users"] == []
)

check(
    "Accepted users are empty",
    result["accepted_users"] == []
)

check(
    "Rejected users are empty",
    result["rejected_users"] == []
)

check(
    "Accepted email set is empty",
    result["valid_users_emails"] == set()
)

check(
    "Active user IDs are empty",
    result["active_user_ids"] == []
)

check(
    "Inactive user IDs are empty",
    result["inactive_user_ids"] == []
)

check(
    "User lookup is empty",
    result["users_by_id"] == {}
)

check(
    "Duplicate count is zero",
    result["duplicate_count"] == 0
)

check(
    "All summary counts are zero",
    result["summary"] == {
        "total_users": 0,
        "accepted_users": 0,
        "rejected_users": 0,
        "active_users": 0,
        "inactive_users": 0,
        "duplicate_users": 0
    }
)


# ============================================================
# TEST GROUP 3: NAME VALIDATION
# ============================================================

heading("TEST GROUP 3: Name validation")

dataset = [
    make_user(201, name=None, email="a@gmail.com"),
    make_user(202, name="", email="b@gmail.com"),
    make_user(203, name="   ", email="c@gmail.com"),
    make_user(204, name=123, email="d@gmail.com"),
    make_user(205, name="  Emma  ", email="e@gmail.com")
]

result = run_exercise(dataset)
reasons = rejection_reasons(result)

check("None name is rejected", reasons.get(201) == "Invalid name")
check("Empty name is rejected", reasons.get(202) == "Invalid name")
check("Whitespace name is rejected", reasons.get(203) == "Invalid name")
check("Integer name is rejected", reasons.get(204) == "Invalid name")

check(
    "Valid name is accepted",
    accepted_ids(result) == [205]
)

check(
    "Name whitespace is removed",
    result["users_by_id"].get(205, {}).get("name") == "Emma"
)


# ============================================================
# TEST GROUP 4: EMAIL VALIDATION
# ============================================================

heading("TEST GROUP 4: Email validation")

email_cases = [
    (301, None, "Missing email"),
    (302, "", "Missing email"),
    (303, "   ", "Missing email"),
    (304, 123, "Missing email"),
    (305, "johngmail.com", "Invalid email"),
    (306, "@gmail.com", "Invalid email"),
    (307, "john@", "Invalid email"),
    (308, "john@@gmail.com", "Invalid email"),
    (309, "john doe@gmail.com", "Invalid email"),
    (310, "john\t@gmail.com", "Invalid email"),
    (311, "john\n@gmail.com", "Invalid email"),
    (312, "john\u00a0@gmail.com", "Invalid email")
]

dataset = [
    make_user(user_id, email=email)
    for user_id, email, reason in email_cases
]

dataset.append(
    make_user(313, email="  EMMA@GMAIL.COM  ")
)

result = run_exercise(dataset)
reasons = rejection_reasons(result)

for user_id, email, expected_reason in email_cases:
    check(
        f"Email {email!r} produces {expected_reason}",
        reasons.get(user_id) == expected_reason
    )

check(
    "Only valid email is accepted",
    accepted_ids(result) == [313]
)

check(
    "Email is stripped and converted to lowercase",
    result["users_by_id"].get(313, {}).get("email")
    == "emma@gmail.com"
)


# ============================================================
# TEST GROUP 5: AGE VALIDATION
# ============================================================

heading("TEST GROUP 5: Age normalization and validation")

age_cases = [
    (401, None, "Invalid age"),
    (402, "abc", "Invalid age"),
    (403, "", "Invalid age"),
    (404, "   ", "Invalid age"),
    (405, True, "Invalid age"),
    (406, False, "Invalid age"),
    (407, 25.5, "Invalid age"),
    (408, "25.5", "Invalid age"),
    (409, "²", "Invalid age"),
    (410, "٢٥", "Invalid age"),
    (411, 17, "Age out of range"),
    (412, 66, "Age out of range"),
    (413, 0, "Age out of range"),
    (414, "17", "Age out of range")
]

dataset = [
    make_user(
        user_id,
        email=f"user{user_id}@gmail.com",
        age=age
    )
    for user_id, age, reason in age_cases
]

dataset.extend([
    make_user(415, email="a@gmail.com", age=18),
    make_user(416, email="b@gmail.com", age=65),
    make_user(417, email="c@gmail.com", age=" 25 "),
    make_user(418, email="d@gmail.com", age="\u00a025\u00a0"),
    make_user(419, email="e@gmail.com", age="18"),
    make_user(420, email="f@gmail.com", age="65")
])

result = run_exercise(dataset)
reasons = rejection_reasons(result)

for user_id, age, expected_reason in age_cases:
    check(
        f"Age {age!r} produces {expected_reason}",
        reasons.get(user_id) == expected_reason
    )

check(
    "All valid ages are accepted in order",
    accepted_ids(result) == [415, 416, 417, 418, 419, 420]
)

expected_ages = {
    415: 18,
    416: 65,
    417: 25,
    418: 25,
    419: 18,
    420: 65
}

for user_id, expected_age in expected_ages.items():
    actual_age = result["users_by_id"].get(user_id, {}).get("age")

    check(
        f"User {user_id} has normalized integer age {expected_age}",
        type(actual_age) is int and actual_age == expected_age
    )


# ============================================================
# TEST GROUP 6: ACTIVE STATUS VALIDATION
# ============================================================

heading("TEST GROUP 6: Active status validation")

dataset = [
    make_user(501, email="a@gmail.com", is_active=True),
    make_user(502, email="b@gmail.com", is_active=False),
    make_user(503, email="c@gmail.com", is_active=1),
    make_user(504, email="d@gmail.com", is_active=0),
    make_user(505, email="e@gmail.com", is_active="True"),
    make_user(506, email="f@gmail.com", is_active="False"),
    make_user(507, email="g@gmail.com", is_active=None)
]

result = run_exercise(dataset)
reasons = rejection_reasons(result)

check(
    "Actual boolean values are accepted",
    accepted_ids(result) == [501, 502]
)

for user_id in [503, 504, 505, 506, 507]:
    check(
        f"Invalid active status for user {user_id} is rejected",
        reasons.get(user_id) == "Invalid active status"
    )

check(
    "True user appears in active IDs",
    result["active_user_ids"] == [501]
)

check(
    "False user appears in inactive IDs",
    result["inactive_user_ids"] == [502]
)


# ============================================================
# TEST GROUP 7: DUPLICATE EMAIL DETECTION
# ============================================================

heading("TEST GROUP 7: Duplicate email detection")

dataset = [
    make_user(601, email="  JOHN@GMAIL.COM  "),
    make_user(602, email="john@gmail.com"),
    make_user(603, email="John@Gmail.Com"),
    make_user(604, email="emma@gmail.com"),
    make_user(605, email="  EMMA@GMAIL.COM ")
]

result = run_exercise(dataset)

check(
    "First valid occurrence of each email is accepted",
    accepted_ids(result) == [601, 604]
)

check(
    "Normalized duplicate emails are rejected",
    result["rejected_users"] == [
        {"id": 602, "reason": "Duplicate email"},
        {"id": 603, "reason": "Duplicate email"},
        {"id": 605, "reason": "Duplicate email"}
    ]
)

check(
    "Email set contains only unique accepted emails",
    result["valid_users_emails"] == {
        "john@gmail.com",
        "emma@gmail.com"
    }
)

check(
    "Duplicate count equals three",
    result["duplicate_count"] == 3
)

check(
    "Summary duplicate count equals three",
    result["summary"]["duplicate_users"] == 3
)


# ============================================================
# TEST GROUP 8: REJECTED USERS DO NOT RESERVE EMAILS
# ============================================================

heading("TEST GROUP 8: Rejected users do not reserve emails")

dataset = [
    make_user(701, name="", email="john@gmail.com"),
    make_user(702, email="john@gmail.com"),
    make_user(703, email="john@gmail.com"),
    make_user(704, email="emma@gmail.com", age=17),
    make_user(705, email="emma@gmail.com"),
    make_user(706, email="alex@gmail.com", is_active=1),
    make_user(707, email="alex@gmail.com")
]

result = run_exercise(dataset)

check(
    "Valid users can reuse emails from rejected records",
    accepted_ids(result) == [702, 705, 707]
)

check(
    "Rejection reasons are correct",
    result["rejected_users"] == [
        {"id": 701, "reason": "Invalid name"},
        {"id": 703, "reason": "Duplicate email"},
        {"id": 704, "reason": "Age out of range"},
        {"id": 706, "reason": "Invalid active status"}
    ]
)

check(
    "Only one record is rejected as a duplicate",
    result["duplicate_count"] == 1
)

check(
    "All three accepted emails are recorded",
    result["valid_users_emails"] == {
        "john@gmail.com",
        "emma@gmail.com",
        "alex@gmail.com"
    }
)


# ============================================================
# TEST GROUP 9: VALIDATION PRIORITY
# ============================================================

heading("TEST GROUP 9: Validation priority")

dataset = [
    make_user(801, email="john@gmail.com"),

    # Invalid name takes priority over missing email.
    make_user(802, name="", email=None, age=None),

    # Missing email takes priority over invalid age.
    make_user(803, email=None, age=None),

    # Invalid email takes priority over invalid age.
    make_user(804, email="invalid-email", age=None),

    # Invalid age takes priority over invalid active status.
    make_user(
        805,
        email="a@gmail.com",
        age=True,
        is_active="True"
    ),

    # Age range takes priority over invalid active status.
    make_user(
        806,
        email="b@gmail.com",
        age=17,
        is_active=1
    ),

    # Invalid active status takes priority over duplicate.
    make_user(
        807,
        email="john@gmail.com",
        is_active=1
    ),

    # All validations pass except duplicate detection.
    make_user(808, email="john@gmail.com")
]

result = run_exercise(dataset)

expected_reasons = {
    802: "Invalid name",
    803: "Missing email",
    804: "Invalid email",
    805: "Invalid age",
    806: "Age out of range",
    807: "Invalid active status",
    808: "Duplicate email"
}

reasons = rejection_reasons(result)

for user_id, expected_reason in expected_reasons.items():
    check(
        f"User {user_id}: first failure is {expected_reason}",
        reasons.get(user_id) == expected_reason
    )

check(
    "Each rejected user has exactly one rejection record",
    len(result["rejected_users"]) == 7
)

check(
    "Only the initial valid user is accepted",
    accepted_ids(result) == [801]
)

check(
    "Duplicate count respects validation priority",
    result["duplicate_count"] == 1
)


# ============================================================
# TEST GROUP 10: INPUT PRESERVATION AND OBJECT IDENTITY
# ============================================================

heading("TEST GROUP 10: Input preservation and object identity")

dataset = [
    make_user(
        901,
        name="  John Doe  ",
        email="  JOHN@GMAIL.COM  ",
        age=" 25 "
    ),
    make_user(
        902,
        name="  Emma  ",
        email="  EMMA@GMAIL.COM  ",
        age="30",
        is_active=False
    ),
    make_user(903, name="", email="alex@gmail.com")
]

original_snapshot = copy.deepcopy(dataset)

result = run_exercise(dataset)

original = result["users"]
normalized = result["normalised_users"]
accepted = result["accepted_users"]
rejected = result["rejected_users"]
lookup = result["users_by_id"]

check(
    "Original input values remain unchanged",
    original == original_snapshot
)

check(
    "Normalized list is a separate object",
    normalized is not original
)

check(
    "Every normalized user dictionary is a separate object",
    all(
        normalized_user is not original_user
        for normalized_user, original_user
        in zip(normalized, original)
    )
)

check(
    "Accepted list references normalized dictionaries",
    accepted[0] is normalized[0]
    and accepted[1] is normalized[1]
)

check(
    "Lookup references accepted dictionaries",
    lookup[901] is accepted[0]
    and lookup[902] is accepted[1]
)

check(
    "Lookup does not reference original dictionaries",
    lookup[901] is not original[0]
)

check(
    "Rejection dictionary is a newly created object",
    rejected[0] is not normalized[2]
)

check(
    "Rejection dictionary contains only ID and reason",
    rejected[0] == {
        "id": 903,
        "reason": "Invalid name"
    }
)

check(
    "Normalization preserves IDs and active statuses",
    all(
        original_user["id"] == normalized_user["id"]
        and original_user["is_active"]
        is normalized_user["is_active"]
        for original_user, normalized_user
        in zip(original, normalized)
    )
)

# Verify actual reference sharing by modifying a normalized user.
lookup[901]["name"] = "Updated John"

check(
    "Lookup mutation is visible in accepted users",
    accepted[0]["name"] == "Updated John"
)

check(
    "Lookup mutation is visible in normalized users",
    normalized[0]["name"] == "Updated John"
)

check(
    "Lookup mutation does not affect original input",
    original == original_snapshot
)


# ============================================================
# TEST GROUP 11: ALL USERS ACCEPTED
# ============================================================

heading("TEST GROUP 11: All users accepted")

dataset = [
    make_user(1001, email="a@gmail.com", is_active=True),
    make_user(1002, email="b@gmail.com", is_active=False),
    make_user(1003, email="c@gmail.com", is_active=True)
]

result = run_exercise(dataset)

check(
    "All valid users are accepted in order",
    accepted_ids(result) == [1001, 1002, 1003]
)

check(
    "No users are rejected",
    result["rejected_users"] == []
)

check(
    "Active user order is preserved",
    result["active_user_ids"] == [1001, 1003]
)

check(
    "Inactive user IDs are correct",
    result["inactive_user_ids"] == [1002]
)

check(
    "Summary is correct when all users are accepted",
    result["summary"] == {
        "total_users": 3,
        "accepted_users": 3,
        "rejected_users": 0,
        "active_users": 2,
        "inactive_users": 1,
        "duplicate_users": 0
    }
)


# ============================================================
# TEST GROUP 12: ALL USERS REJECTED
# ============================================================

heading("TEST GROUP 12: All users rejected")

dataset = [
    make_user(1101, name=""),
    make_user(1102, email=None),
    make_user(1103, age=66)
]

result = run_exercise(dataset)

check(
    "No users are accepted",
    result["accepted_users"] == []
)

check(
    "All users are rejected with correct reasons",
    result["rejected_users"] == [
        {"id": 1101, "reason": "Invalid name"},
        {"id": 1102, "reason": "Missing email"},
        {"id": 1103, "reason": "Age out of range"}
    ]
)

check(
    "No email addresses are reserved",
    result["valid_users_emails"] == set()
)

check(
    "Active and inactive ID lists are empty",
    result["active_user_ids"] == []
    and result["inactive_user_ids"] == []
)

check(
    "User lookup dictionary is empty",
    result["users_by_id"] == {}
)

check(
    "Summary is correct when all users are rejected",
    result["summary"] == {
        "total_users": 3,
        "accepted_users": 0,
        "rejected_users": 3,
        "active_users": 0,
        "inactive_users": 0,
        "duplicate_users": 0
    }
)


# ============================================================
# FINAL TEST REPORT
# ============================================================

heading("FINAL TEST REPORT")

total_tests = passed_tests + failed_tests

print(f"Total tests : {total_tests}")
print(f"Passed      : {passed_tests}")
print(f"Failed      : {failed_tests}")

if failed_tests == 0:
    print("\nSUCCESS: All Exercise 06 tests passed!")
else:
    print("\nFAILED: Some Exercise 06 tests failed.")

assert failed_tests == 0, f"{failed_tests} test(s) failed"
