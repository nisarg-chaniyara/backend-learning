
import ast
import copy
import io
from contextlib import redirect_stdout
from pathlib import Path

SOURCE = Path(__file__).with_name("main.py").read_text(
    encoding="utf-8"
)

passed = 0
failed = 0

INPUT_NAMES = {"users", "requests", "role_permissions", "filter_status", "filter_resource", "page_size"}


# ---------------------------------------------
# Test infrastructure — provided by mentor
# ---------------------------------------------

def check(condition, description):
    global passed, failed

    if condition:
        passed += 1
        print(f"PASS: {description}")
    else:
        failed += 1
        print(f"FAIL: {description}")


def same_data(actual, expected):
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        actual_keys = {(type(key), key) for key in actual}
        expected_keys = {(type(key), key) for key in expected}
        return actual_keys == expected_keys and all(
            same_data(actual[key], value) for key, value in expected.items()
        )
    if isinstance(expected, (list, tuple)):
        return len(actual) == len(expected) and all(
            same_data(item, expected_item) for item, expected_item in zip(actual, expected)
        )
    return actual == expected


def input_assignments(tree):
    assignments = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in INPUT_NAMES:
                    assignments.setdefault(target.id, node)
    return assignments


def run_case(overrides=None):
    overrides = overrides or {}
    tree = ast.parse(SOURCE)

    # Replace only the original input assignments.
    assignments = input_assignments(tree)
    for key in overrides:
        assignments[key].value = ast.Subscript(
            value=ast.Name(id="_test_overrides", ctx=ast.Load()),
            slice=ast.Constant(value=key),
            ctx=ast.Load(),
        )

    ast.fix_missing_locations(tree)

    namespace = {"_test_overrides": copy.deepcopy(overrides)}

    with redirect_stdout(io.StringIO()):
        exec(
            compile(tree, "main.py", "exec"),
            namespace
        )

    for key, value in overrides.items():
        check(same_data(namespace[key], value), f"Input values and types preserved: {key}")

    return namespace


def group(title):
    print(f"\n{'=' * 60}")
    print(title)
    print('=' * 60)


def run(**overrides):
    return run_case(overrides)


def u(i=1, roles=None, active=True):
    return dict(id=i, name=" A ", roles=["admin"] if roles is None else roles, is_active=active)


def r(i=1, uid=1, res="users", act="read"):
    return dict(id=i, user_id=uid, resource=res, action=act)


AUDIT_FIELDS = ("request_id", "user_id", "user_name", "resource", "action", "status", "reason")
REQUEST_FIELDS = ("request_id", "user_id", "resource", "action")
# From the exercise specification. No expected record is read from the program.
STARTER_AUDIT_ROWS = [
    (1001, 101, "John", "users", "delete", "allowed", None),
    (1002, 102, "Emma", "reports", "export", "allowed", None),
    (1003, 102, "Emma", "users", "delete", "denied", "Permission denied"),
    (1004, 103, "Alex", "posts", "create", "allowed", None),
    (1005, 103, "Alex", "reports", "read", "allowed", None),
    (1006, 103, "Alex", "posts", "delete", "denied", "Permission denied"),
    (1007, 104, "David", "posts", "read", "allowed", None),
    (1008, 104, "David", "reports", "export", "denied", "Permission denied"),
    (1009, 105, "Sarah", "users", "read", "denied", "Inactive user"),
    (1010, 106, "Michael", "posts", "read", "denied", "Permission denied"),
    (1011, 107, "Sophia", "posts", "update", "allowed", None),
    (1012, 108, "William", "posts", "read", "denied", "Permission denied"),
    (1013, 999, None, "posts", "read", "denied", "User not found"),
    (1014, 101, "John", "payments", "read", "denied", "Unknown resource"),
    (1015, 101, "John", "posts", "publish", "denied", "Unknown action"),
    (1016, 101, "John", "", "read", "denied", "Invalid resource"),
    (1017, 101, "John", "posts", None, "denied", "Invalid action"),
    (1018, True, None, "posts", "read", "denied", "Invalid user ID"),
    (1019, 103, "Alex", "posts", "update", "allowed", None),
    (1020, 104, "David", "users", "read", "denied", "Permission denied"),
    (1021, 101, "John", "reports", "delete", "denied", "Permission denied"),
    (1022, 105, "Sarah", "payments", "publish", "denied", "Inactive user"),
    (1023, 999, None, "payments", "publish", "denied", "User not found"),
    (1024, 101, "John", "payments", "publish", "denied", "Unknown resource"),
]
STARTER_AUDIT = [dict(zip(AUDIT_FIELDS, values)) for values in STARTER_AUDIT_ROWS]

# ---------------------------------------------
# Group 1 — Original dataset
# ---------------------------------------------

group('1. Original dataset')

n = run()
check(n['summary']['allowed_requests'] == 7, "n['summary']['allowed_requests'] == 7")
check(n['summary']['denied_requests'] == 17, "n['summary']['denied_requests'] == 17")
check(n['total_pages'] == 4, "n['total_pages'] == 4")
check([x['request_id'] for x in n['first_page']] == [1006, 1010], "[x['request_id'] for x in n['first_page']] == [1006, 1010]")
check([x['request_id'] for x in n['second_page']] == [1012, 1013], "[x['request_id'] for x in n['second_page']] == [1012, 1013]")
check(n['first_page_has_next'] is True and n['second_page_has_next'] is True,
      "Starter dataset: both next-page flags are True Booleans")
check(len(n['audit_logs']) == 24, "len(n['audit_logs']) == 24")
check([x['request_id'] for x in n['allowed_requests']] == [1001, 1002, 1004, 1005, 1007, 1011, 1019], "[x['request_id'] for x in n['allowed_requests']] == [1001, 1002, 1004, 1005, 1007, 1011, 1019]")
check(n['unknown_roles_by_user'][107] == {'unknown'}, "n['unknown_roles_by_user'][107] == {'unknown'}")
check(n['effective_permissions_by_user'][103] == {('posts', 'read'), ('posts', 'create'), ('posts', 'update'), ('reports', 'read')}, "n['effective_permissions_by_user'][103] == {('posts', 'read'), ('posts', 'create'), ('posts', 'update'), ('reports', 'read')}")

# ---------------------------------------------
# Group 2 — Invalid user IDs
# ---------------------------------------------

group('2. Invalid user IDs')

for uid in [True, False, 1.0, 0, -1, None, 'abc', '１', '-1', '1.0']:
    n = run(users=[u()], requests=[r(uid=uid)])
    expected_denial = dict(request_id=1, user_id=uid, resource="users", action="read", reason="Invalid user ID")
    check(same_data(n['denied_requests'], [expected_denial]) and not n['allowed_requests'],
          f"User ID {uid!r}: denied exactly once while preserving the ID type")
    check(n['audit_logs'][0]['user_name'] is None, f"User ID {uid!r}: no audit user name")
    check(same_data(n['summary']['user_request_counts'], {1: 0}),
          f"User ID {uid!r}: user 1 request count remains integer zero")

# ---------------------------------------------
# Group 3 — Valid user ID conversion
# ---------------------------------------------

group('3. Valid user ID conversion')

for uid in [' 001 ', 1]:
    n = run(users=[u()], requests=[r(uid=uid)])
    check(same_data(n['allowed_requests'], [dict(request_id=1, user_id=1, resource="users", action="read")])
          and same_data(n['normalised_requests'][0]['user_id'], 1),
          f"User ID {uid!r}: normalizes to integer 1 and is allowed")
    check(same_data(n['summary']['user_request_counts'], {1: 1}),
          f"User ID {uid!r}: counts one request for integer ID 1")

# ---------------------------------------------
# Group 4 — Validation priority
# ---------------------------------------------

group('4. Validation priority')

for uid, res, act, active, reason in [(True, None, None, False, 'Invalid user ID'), (1, None, None, False, 'Invalid resource'), (1, ' ', None, False, 'Invalid resource'), (1, 'users', None, False, 'Invalid action'), (2, 'unknown', 'unknown', False, 'User not found'), (1, 'unknown', 'unknown', False, 'Inactive user'), (1, 'unknown', 'unknown', True, 'Unknown resource'), (1, 'users', 'unknown', True, 'Unknown action'), (1, 'reports', 'delete', True, 'Permission denied')]:
    n = run(users=[u(active=active)], requests=[r(uid=uid, res=res, act=act)])
    check([record['reason'] for record in n['denied_requests']] == [reason],
          f"User ID {uid!r}, resource {res!r}, action {act!r}, active={active}: first failure is {reason}")

# ---------------------------------------------
# Group 5 — Filtering and pagination
# ---------------------------------------------

group('5. Filtering and pagination')

for status in [None, 'allowed', 'denied']:
    for resource in [None, 'posts', 'users', 'missing']:
        expected_filtered = [
            record for record in STARTER_AUDIT
            if (status is None or record['status'] == status)
            and (resource is None or record['resource'] == resource)
        ]
        record_count = len(expected_filtered)
        for size in [1, 2, 3, 24, 30]:
            n = run(filter_status=status, filter_resource=resource, page_size=size)
            page_count = (record_count + size - 1) // size
            case_label = f"Status={status!r}, resource={resource!r}, page size={size}"
            check(same_data(n['filtered_audit_logs'], expected_filtered), f"{case_label}: matching audit records in order")
            check(same_data(n['total_filtered_records'], record_count), f"{case_label}: integer filtered count {record_count}")
            check(same_data(n['total_pages'], page_count), f"{case_label}: integer page count {page_count}")
            check(same_data(n['first_page'], expected_filtered[:size]), f"{case_label}: exact first page")
            check(same_data(n['second_page'], expected_filtered[size:2 * size]), f"{case_label}: exact second page")
            check(n['first_page_has_next'] is (page_count > 1), f"{case_label}: first next-page Boolean")
            check(n['second_page_has_next'] is (page_count > 2), f"{case_label}: second next-page Boolean")
            check(len({id(n[key]) for key in ('first_page', 'second_page', 'filtered_audit_logs')}) == 3
                  and n['first_page'] is not n['audit_logs'] and n['second_page'] is not n['audit_logs'],
                  f"{case_label}: page lists are separate containers")

# ---------------------------------------------
# Group 6 — Empty collections
# ---------------------------------------------

group('6. Empty collections')

for kw in [dict(users=[]), dict(requests=[]), dict(role_permissions={}), dict(users=[], requests=[], role_permissions={})]:
    n = run(**kw)
    check(len(n['audit_logs']) == len(n['requests']), "len(n['audit_logs']) == len(n['requests'])")
    check(len(n['allowed_requests']) + len(n['denied_requests']) == len(n['requests']), "len(n['allowed_requests']) + len(n['denied_requests']) == len(n['requests'])")
    check(len(n['summary']['user_request_counts']) == len(n['users']), "len(n['summary']['user_request_counts']) == len(n['users'])")
    if 'requests' in kw:
        user_ids = [] if 'users' in kw else range(101, 109)
        check(same_data(n['summary']['user_request_counts'], dict.fromkeys(user_ids, 0)),
              f"Empty requests with overrides {list(kw)}: every known user has integer zero")
        check(n['summary']['denial_reasons'] == n['summary']['resource_counts'] == {},
              f"Empty requests with overrides {list(kw)}: resource and reason counts are empty")

# ---------------------------------------------
# Group 7 — Shared mutable references
# ---------------------------------------------

group('7. Shared mutable references')

roles = [' ADMIN ', 'admin', ' ', 'unknown']
perms = {('users', 'read')}
shared_fixture = dict(
    users=[u(1, roles), u(2, roles)],
    role_permissions={'admin': perms, 'other': perms},
    requests=[r(9), r(2, uid=2)],
    filter_status=None,
    filter_resource=None,
    page_size=1,
)
shared_run = run_case(shared_fixture)
n = shared_run
a, b = n['normalised_users']
check(n['users'][0]['roles'] is n['users'][1]['roles'], "Fixture injection preserves a shared roles list")
check(n['role_permissions']['admin'] is n['role_permissions']['other'],
      "Fixture injection preserves a shared permission set")
check(a['roles'] == ['admin', 'unknown'], "a['roles'] == ['admin', 'unknown']")
check(a['roles'] is not b['roles'], "a['roles'] is not b['roles']")
check(a['roles'] is not n['users'][0]['roles'], "a['roles'] is not n['users'][0]['roles']")
check(n['permissions_by_role']['admin'] is not n['permissions_by_role']['other'], "n['permissions_by_role']['admin'] is not n['permissions_by_role']['other']")
check(n['permissions_by_role']['admin'] is not n['role_permissions']['admin'], "n['permissions_by_role']['admin'] is not n['role_permissions']['admin']")
check(n['effective_permissions_by_user'][1] is not n['effective_permissions_by_user'][2], "n['effective_permissions_by_user'][1] is not n['effective_permissions_by_user'][2]")
check(n['unknown_roles_by_user'][1] is not n['unknown_roles_by_user'][2], "n['unknown_roles_by_user'][1] is not n['unknown_roles_by_user'][2]")
a['roles'].append('test')
check('test' not in b['roles'] and 'test' not in n['users'][0]['roles'], "'test' not in b['roles'] and 'test' not in n['users'][0]['roles']")
n['permissions_by_role']['admin'].clear()
check(n['permissions_by_role']['other'] == perms and n['role_permissions']['admin'] == perms, "n['permissions_by_role']['other'] == perms and n['role_permissions']['admin'] == perms")
n['effective_permissions_by_user'][1].clear()
check(n['effective_permissions_by_user'][2] == perms and n['role_permissions']['admin'] == perms,
      "Clearing one effective permission set leaves the other set and catalogue intact")
n['unknown_roles_by_user'][1].add('test')
check(n['unknown_roles_by_user'][2] == {'unknown'}, "Changing one unknown-role set leaves the other intact")
a['name'] = 'Changed'
n['normalised_requests'][0]['action'] = 'changed'
check(b['name'] == 'A' and n['users'][0]['name'] == ' A ' and n['requests'][0]['action'] == 'read',
      "Editing normalized user and request dictionaries leaves sibling and original records intact")
check(n['filtered_audit_logs'][0] is n['first_page'][0] is n['audit_logs'][0]
      and n['filtered_audit_logs'][1] is n['second_page'][0] is n['audit_logs'][1],
      "Filtered records and both pages reuse the corresponding audit dictionaries")

# ---------------------------------------------
# Group 8 — Exact output structures and statistics
# ---------------------------------------------

group('8. Exact output structures and statistics')

n = run()
expected_summary = {
    "total_users": 8,
    "active_users": 7,
    "inactive_users": 1,
    "total_requests": 24,
    "allowed_requests": 7,
    "denied_requests": 17,
    "denial_reasons": {
        "Permission denied": 7,
        "Inactive user": 2,
        "User not found": 2,
        "Unknown resource": 2,
        "Unknown action": 1,
        "Invalid resource": 1,
        "Invalid action": 1,
        "Invalid user ID": 1,
    },
    "resource_counts": {
        "users": 4,
        "reports": 4,
        "posts": 11,
        "payments": 4,
    },
    "user_request_counts": {
        101: 7,
        102: 2,
        103: 4,
        104: 3,
        105: 2,
        106: 1,
        107: 1,
        108: 1,
    },
}
check(same_data(n['summary'], expected_summary), "Starter summary has exact keys, values, and count types")
check(n['valid_resources'] == {'users', 'posts', 'reports'}, "n['valid_resources'] == {'users', 'posts', 'reports'}")
check(n['valid_actions'] == {'read', 'create', 'update', 'delete', 'export'}, "n['valid_actions'] == {'read', 'create', 'update', 'delete', 'export'}")
check(n['permissions_by_role'] == n['role_permissions'], "n['permissions_by_role'] == n['role_permissions']")
check([x['name'] for x in n['normalised_users']] == ['John', 'Emma', 'Alex', 'David', 'Sarah', 'Michael', 'Sophia', 'William'], "[x['name'] for x in n['normalised_users']] == ['John', 'Emma', 'Alex', 'David', 'Sarah', 'Michael', 'Sophia', 'William']")
check([x['roles'] for x in n['normalised_users']] == [['admin'], ['manager', 'viewer'], ['editor', 'viewer'], ['viewer'], ['admin'], [], ['unknown', 'editor'], ['unknown']], "[x['roles'] for x in n['normalised_users']] == [['admin'], ['manager', 'viewer'], ['editor', 'viewer'], ['viewer'], ['admin'], [], ['unknown', 'editor'], ['unknown']]")
check([len(n['effective_permissions_by_user'][i]) for i in range(101, 109)] == [10, 5, 4, 2, 10, 0, 3, 0], "[len(n['effective_permissions_by_user'][i]) for i in range(101, 109)] == [10, 5, 4, 2, 10, 0, 3, 0]")
check([x['request_id'] for x in n['audit_logs']] == list(range(1001, 1025)), "[x['request_id'] for x in n['audit_logs']] == list(range(1001, 1025))")
check([x['request_id'] for x in n['filtered_audit_logs']] == [1006, 1010, 1012, 1013, 1015, 1017, 1018], "[x['request_id'] for x in n['filtered_audit_logs']] == [1006, 1010, 1012, 1013, 1015, 1017, 1018]")
for log, expected, normalized in zip(n['audit_logs'], STARTER_AUDIT, n['normalised_requests']):
    rid = expected['request_id']
    check(set(log) == set(AUDIT_FIELDS), f"Audit {rid}: exact fields")
    check(same_data(tuple(log[key] for key in REQUEST_FIELDS), tuple(expected[key] for key in REQUEST_FIELDS)),
          f"Audit {rid}: exact request payload and types")
    check(same_data((log['status'], log['reason']), (expected['status'], expected['reason'])),
          f"Audit {rid}: exact status and reason")
    check(same_data(log['user_name'], expected['user_name']), f"Audit {rid}: independently expected user name")
    check(log is not normalized, f"Audit {rid}: dictionary is independent of the normalized request")
expected_normalized = [
    dict(id=log['request_id'], user_id=log['user_id'], resource=log['resource'], action=log['action'])
    for log in STARTER_AUDIT
]
check(same_data(n['normalised_requests'], expected_normalized), "Starter requests: exact normalized payloads in order")
for status in ('allowed', 'denied'):
    fields = REQUEST_FIELDS if status == 'allowed' else (*REQUEST_FIELDS, 'reason')
    expected_outcomes = [
        {key: log[key] for key in fields} for log in STARTER_AUDIT if log['status'] == status
    ]
    check(same_data(n[f'{status}_requests'], expected_outcomes), f"Starter {status} outcomes: exact records in order")
check(len({id(log) for log in n['audit_logs']}) == 24, "Starter audit dictionaries are mutually independent")
for user in n['normalised_users']:
    check(n['users_by_id'][user['id']] is user, "n['users_by_id'][user['id']] is user")

alternate = run(
    users=[u(1, ['contributor'])],
    role_permissions={'contributor': {('tickets', 'assign')}},
    requests=[r(14, res='tickets', act='assign'), r(8), r(2, res='tickets')],
)
check((alternate['valid_resources'], alternate['valid_actions']) == ({'tickets'}, {'assign'}),
      "Alternate catalogue supplies a new resource and action")
check(same_data(alternate['allowed_requests'], [dict(request_id=14, user_id=1, resource='tickets', action='assign')]),
      "Alternate catalogue grants its exact permission")
check([(record['request_id'], record['reason']) for record in alternate['denied_requests']]
      == [(8, 'Unknown resource'), (2, 'Unknown action')],
      "Alternate catalogue rejects missing starter names in request order")

# ---------------------------------------------
# Group 9 — Invalid resource and action types
# ---------------------------------------------

group('9. Invalid resource and action types')

for res, act in [(None, 'read'), (False, 'read'), (1.5, 'read'), ('users', False), ('users', 3), ('users', ' ')]:
    n = run(users=[u()], requests=[r(res=res, act=act)])
    reason = 'Invalid resource' if type(res) is not str else 'Invalid action'
    expected_action = '' if act == ' ' else act
    expected_denial = dict(request_id=1, user_id=1, resource=res, action=expected_action, reason=reason)
    check(same_data(n['denied_requests'], [expected_denial]),
          f"Resource {res!r}, action {act!r}: exact denial and preserved field types")

# ---------------------------------------------
# Group 10 — Authorization extremes and request order
# ---------------------------------------------

group('10. Authorization extremes and request order')

for status, uid, name, reason in [('allowed', 1, 'A', None), ('denied', 999, None, 'User not found')]:
    request_ids = [9, 2]
    n = run(users=[u()], requests=[r(request_id, uid=uid) for request_id in request_ids],
            filter_status=None, filter_resource=None)
    expected_records = [
        dict(request_id=request_id, user_id=uid, resource='users', action='read')
        for request_id in request_ids
    ]
    expected_allowed = expected_records if status == 'allowed' else []
    expected_denied = [dict(record, reason=reason) for record in expected_records] if status == 'denied' else []
    expected_audit = [dict(record, user_name=name, status=status, reason=reason) for record in expected_records]
    check(same_data(n['allowed_requests'], expected_allowed),
          f"All {status}: exact allowed count, records, and request order")
    check(same_data(n['denied_requests'], expected_denied),
          f"All {status}: exact denied count, records, and reasons in request order")
    check(same_data(n['audit_logs'], expected_audit), f"All {status}: exact audit statuses and original request order")

group("11. Original input preservation and fixture isolation")
original_inputs = {key: ast.literal_eval(node.value) for key, node in input_assignments(ast.parse(SOURCE)).items()}
case = run_case()
for key, value in original_inputs.items():
    check(same_data(case[key], value), f"Original input values and types preserved: {key}")
rerun = run_case(shared_fixture)
check(rerun['users'][0]['roles'] is not shared_run['users'][0]['roles']
      and rerun['role_permissions']['admin'] is not shared_run['role_permissions']['admin'],
      "Each run gets a fresh copy of the shared input graph")
check(rerun['normalised_users'][0]['roles'] == ['admin', 'unknown']
      and rerun['normalised_users'][0]['name'] == 'A'
      and rerun['normalised_requests'][0]['action'] == 'read'
      and rerun['permissions_by_role']['admin'] == perms
      and rerun['effective_permissions_by_user'][1] == perms
      and rerun['unknown_roles_by_user'][1] == {'unknown'},
      "Changes to derived data in one run do not leak into the next")

# ---------------------------------------------
# Final test report
# ---------------------------------------------

print("\n" + "=" * 60)
print("FINAL TEST REPORT")
print("=" * 60)

print(f"Total checks : {passed + failed}")
print(f"Passed       : {passed}")
print(f"Failed       : {failed}")

if failed == 0:
    print("RESULT       : ALL TESTS PASSED")
else:
    print("RESULT       : TESTS FAILED")
    raise SystemExit(1)
