# Exercise 08 — Role-Based Permissions and API Event Processing

Phase 01 — Python Foundations · [Lesson 03 — Python Language Fundamentals](../../../ROADMAP.md#python-language-fundamentals)

Intermediate to advanced Python foundations · Independent backend simulation · Completed

## Objective and problem

A software-as-a-service (SaaS) application gives users roles. Each role grants specific actions on resources. A user can have multiple roles. Their effective permissions are all the permissions granted by their recognized roles, with duplicates removed.

Process a batch of application programming interface (API) requests. Clean the inputs, build lookup indexes, decide whether each request is allowed, keep one audit record per request, and calculate usage counts. Then filter the records and show the first two pages. An audit record is a record of what was requested and how the system decided. This is a simplified authorization exercise that runs entirely in memory.

## Starter dataset

The starter contains four roles with 20 permission entries across their sets, eight users, and 24 requests. Each action in this table forms one permission tuple with the resource at the top of its column. A dash means that role grants no action on that resource. The user inputs appear in the [user table](#normalized-users-and-user-index). The request inputs are the ID, user ID, resource, and action in the [request table](#normalized-requests-authorization-and-audit-logs), with the original values below used where normalization changes them. [Starter file](main.py)

| Role | `users` actions | `posts` actions | `reports` actions |
| --- | --- | --- | --- |
| `admin` | read, create, update, delete | read, create, update, delete | read, export |
| `manager` | read | read, update | read, export |
| `editor` | — | read, create, update | — |
| `viewer` | — | read | read |

| Request ID | Field | Original value |
| ---: | --- | --- |
| 1001 | `resource` | `" Users "` |
| 1001 | `action` | `" DELETE "` |
| 1004 | `resource` | `" Posts "` |
| 1004 | `action` | `" CREATE "` |
| 1019 | `user_id` | `" 103 "` |

```python
filter_status = "denied"
filter_resource = "posts"
page_size = 2
```

## Input scope and constraints

### Role permissions

- The catalogue maps unique, nonempty, normalized lowercase role names to sets. Each set contains two-element tuples of normalized, nonempty resource and action strings.
- The catalogue may be empty. Permissions can overlap, and different roles may refer to the same permission set object.
- There are no wildcard or explicit deny permissions. The `admin` role grants only the permissions listed for it.

### Users

- The user list may be empty. Each `id` is a unique positive integer, with Boolean values excluded.
- Each `name` is a string that stays nonempty after stripping whitespace. Each `is_active` is a Boolean.
- Each `roles` value is a list of strings. These can include duplicates, blanks, and unknown roles. Different users may refer to the same roles list object.

### Requests

- The request list may be empty. Each request has `id`, `user_id`, `resource`, and `action`. Request IDs are unique positive integers, with Boolean values excluded.
- The last three fields are JSON-compatible scalar values. A `user_id` string contains at most 20 characters. Multiple requests can target the same user or permission.
- Missing keys, nested request field values, malformed containers, and arbitrary custom objects are outside the exercise scope.

### Filters and page size

- `filter_status` is `None`, `"allowed"`, or `"denied"`. `filter_resource` is `None` or a normalized nonempty string.
- `page_size` is a positive integer, with Boolean values excluded.

### General restrictions

- Use core Python and the standard library only. Keep custom functions, classes, lambdas, and exception handling out of the exercise. Use concepts already covered in the lesson.
- Use no frameworks, databases, external libraries, or network requests.
- Derive all outputs from the inputs. Keep the original collections intact.
- Preserve the specified ordering. Sets have no required display order.
- Avoid repeatedly scanning the whole user list or role catalogue for each request.

## Functional requirements

### Task 1 — Normalize user and request data (10 marks)

Create `normalised_users` and `normalised_requests`. Keep their original record order.

- **Users.** Preserve `id` and `is_active`. Strip whitespace from each name. Strip and lowercase each role name, remove blanks, and keep only the first occurrence of each normalized role. Keep unknown nonempty roles at this stage. Each normalized user needs a separate dictionary and roles list, even if two input users share a list.
- **Requests.** Preserve `id`. Strip a string `user_id` and convert it to an integer only if it is entirely ASCII decimal digits. Keep other stripped strings as strings and leave non-string values as supplied. Strip and lowercase string resources and actions. Keep non-string resources and actions for validation. Each normalized request needs a separate dictionary.

### Task 2 — Build lookup indexes (10 marks)

| Output | Required contents |
| --- | --- |
| `users_by_id` | Map each user ID to the corresponding normalized user dictionary. The value may reuse that dictionary. |
| `permissions_by_role` | Map every role to a copy of its permission set. Each copy must be independent of the source set and other copied sets, including when two roles share a source set. |
| `valid_resources` | Set of all resource names found anywhere in the permission catalogue. |
| `valid_actions` | Set of all action names found anywhere in the permission catalogue. |

Derive both name sets from the catalogue.

### Task 3 — Calculate effective permissions (15 marks)

Create `effective_permissions_by_user` and `unknown_roles_by_user`. Include every user ID in both mappings, even if its sets are empty.

- Effective permissions combine the grants from recognized roles and contain each exact resource-action pair once. Unknown roles grant nothing. Inactive users still have their assigned permissions calculated. Their active status is checked during authorization.
- The unknown-role set contains each normalized role name absent from the catalogue.
- Each user must have its own effective permission set and its own unknown-role set. Preserve the permission indexes and the source catalogue.

### Task 4 — Validate and authorize API requests (20 marks)

Read normalized requests in source order. Create `allowed_requests` and `denied_requests`. An allowed record has exactly `request_id`, `user_id`, `resource`, and `action`. A denied record has those four fields plus `reason`. The `request_id` is the request's `id`. The other request fields use normalized values.

Stop at the first failing rule. Use the reason shown exactly.

| Priority | Rule | Reason |
| ---: | --- | --- |
| 1 | The user ID must be a positive integer. A Boolean is invalid. | `Invalid user ID` |
| 2 | The resource must be a nonempty string. | `Invalid resource` |
| 3 | The action must be a nonempty string. | `Invalid action` |
| 4 | The user ID must exist in `users_by_id`. | `User not found` |
| 5 | The user must be active. | `Inactive user` |
| 6 | The resource must exist in `valid_resources`. | `Unknown resource` |
| 7 | The action must exist in `valid_actions`. | `Unknown action` |
| 8 | The user's effective permission set must contain the exact resource-action pair. | `Permission denied` |

A request that passes every rule is allowed. Each request appears in just one list, and each list preserves relative request order. Use the indexes and effective permission sets and leave the normalized requests intact. Check the exact permission pair for every user, including administrators. A recognized role can grant a permission even when the same user has an unknown role.

### Task 5 — Generate structured audit logs (15 marks)

Create `audit_logs` with one independent dictionary per request. Preserve the original request order across both outcomes.

| Key | Required value |
| --- | --- |
| `request_id` | The normalized request's `id`. |
| `user_id` | The normalized user ID value, even when it is invalid. |
| `user_name` | The normalized name if the user ID is a valid positive integer and matches a user, including inactive users. Otherwise `None`. A Boolean `True` cannot match user ID `1`. |
| `resource` | The normalized resource value. |
| `action` | The normalized action value. |
| `status` | `"allowed"` or `"denied"`. |
| `reason` | `None` for an allowed request or the exact denial reason for a denied request. |

Preserve the normalized requests and both authorization lists. Avoid repeatedly scanning the full allowed and denied lists for each request.

### Task 6 — Generate usage statistics (10 marks)

Create `summary` with exactly these keys. Every count is an integer.

| Key | What to count |
| --- | --- |
| `total_users` | All normalized users. |
| `active_users` | Normalized users marked active. |
| `inactive_users` | Normalized users marked inactive. |
| `total_requests` | All audit records. |
| `allowed_requests` | Audit records with allowed status. |
| `denied_requests` | Audit records with denied status. |
| `denial_reasons` | Dictionary of counts for observed denial reasons only. |
| `resource_counts` | Dictionary of counts for every observed nonempty string resource, including unknown resources. Skip empty strings and non-string values. |
| `user_request_counts` | Dictionary of counts keyed by every known user ID, including users with zero requests. Count all outcomes for valid known IDs and exclude invalid IDs, Booleans, and unknown users. |

For empty inputs, use zero counts and empty dictionaries wherever no keys are required. With users but no requests, each known user still has a count of zero.

### Task 7 — Filter and paginate audit records (10 marks)

Create `filtered_audit_logs` from `audit_logs`, keeping source order and leaving the original audit list intact. A filter of `None` has no effect. Otherwise the matching field must equal the filter. When both filters are enabled, both must match.

Create `total_filtered_records` and `total_pages` using the filtered count and `page_size`. Create `first_page`, `second_page`, `first_page_has_next`, and `second_page_has_next`. Each page is a separate list. A page that does not exist is an empty list. Each next-page flag is a Boolean. Empty results have zero pages and both flags are `False`. The filtered and page lists may reuse audit dictionaries.

## Verified expected outputs

These are expected results for the starter data. A separate in-memory reference calculation on CPython 3.14.9 verified the tables on 2026-12-11. The completed implementation matched them in the independent review. [Runtime evidence](#runtime-evidence)

### Normalized users and user index

The normalized record for each row has `id`, `name`, `roles`, and `is_active`. The user rows are in source order. `users_by_id` has IDs `101` through `108` as keys and maps each to the corresponding normalized record in this table.

| User ID | Original name | Original roles | Normalized name | Normalized roles | `is_active` |
| ---: | --- | --- | --- | --- | --- |
| 101 | `" John "` | `[" ADMIN "]` | John | `["admin"]` | `True` |
| 102 | `"Emma"` | `["Manager", " viewer "]` | Emma | `["manager", "viewer"]` | `True` |
| 103 | `" Alex "` | `["Editor", " VIEWER ", "editor"]` | Alex | `["editor", "viewer"]` | `True` |
| 104 | `"David"` | `["viewer"]` | David | `["viewer"]` | `True` |
| 105 | `"Sarah"` | `["admin"]` | Sarah | `["admin"]` | `False` |
| 106 | `"Michael"` | `[]` | Michael | `[]` | `True` |
| 107 | `"Sophia"` | `["unknown", " editor "]` | Sophia | `["unknown", "editor"]` | `True` |
| 108 | `"William"` | `["unknown"]` | William | `["unknown"]` | `True` |

### Permission indexes and effective permissions

The expected contents of `permissions_by_role` are the exact tuples in the [starter catalogue table](#starter-dataset), in independent sets. `valid_resources` is `{"posts", "reports", "users"}`. `valid_actions` is `{"create", "delete", "export", "read", "update"}`. The table below gives each user's exact effective permissions. Each action forms one tuple with its column's resource. All dashes in a row mean the effective permission set is empty.

| User ID | `users` actions | `posts` actions | `reports` actions | Permission count | Unknown roles |
| ---: | --- | --- | --- | ---: | --- |
| 101 | read, create, update, delete | read, create, update, delete | read, export | 10 | `set()` |
| 102 | read | read, update | read, export | 5 | `set()` |
| 103 | — | read, create, update | read | 4 | `set()` |
| 104 | — | read | read | 2 | `set()` |
| 105 | read, create, update, delete | read, create, update, delete | read, export | 10 | `set()` |
| 106 | — | — | — | 0 | `set()` |
| 107 | — | read, create, update | — | 3 | `{"unknown"}` |
| 108 | — | — | — | 0 | `{"unknown"}` |

### Normalized requests, authorization, and audit logs

Each row gives all seven audit fields in request order. To read the normalized request values, use `request_id` as `id` and read `user_id`, `resource`, and `action` from the same row. The table shows `""` for an empty string and `None` for the absence of a value. Request 1018 keeps Boolean `True` and request 1019 has integer `103`.

The allowed IDs, in order, are `[1001, 1002, 1004, 1005, 1007, 1011, 1019]`. For allowed records use the request ID, user ID, resource, and action from the corresponding rows. For denied records use the same fields and the reason. Read each result list in table order.

| `request_id` | `user_id` | `user_name` | `resource` | `action` | `status` | `reason` |
| ---: | --- | --- | --- | --- | --- | --- |
| 1001 | 101 | John | users | delete | allowed | `None` |
| 1002 | 102 | Emma | reports | export | allowed | `None` |
| 1003 | 102 | Emma | users | delete | denied | Permission denied |
| 1004 | 103 | Alex | posts | create | allowed | `None` |
| 1005 | 103 | Alex | reports | read | allowed | `None` |
| 1006 | 103 | Alex | posts | delete | denied | Permission denied |
| 1007 | 104 | David | posts | read | allowed | `None` |
| 1008 | 104 | David | reports | export | denied | Permission denied |
| 1009 | 105 | Sarah | users | read | denied | Inactive user |
| 1010 | 106 | Michael | posts | read | denied | Permission denied |
| 1011 | 107 | Sophia | posts | update | allowed | `None` |
| 1012 | 108 | William | posts | read | denied | Permission denied |
| 1013 | 999 | `None` | posts | read | denied | User not found |
| 1014 | 101 | John | payments | read | denied | Unknown resource |
| 1015 | 101 | John | posts | publish | denied | Unknown action |
| 1016 | 101 | John | `""` | read | denied | Invalid resource |
| 1017 | 101 | John | posts | `None` | denied | Invalid action |
| 1018 | `True` | `None` | posts | read | denied | Invalid user ID |
| 1019 | 103 | Alex | posts | update | allowed | `None` |
| 1020 | 104 | David | users | read | denied | Permission denied |
| 1021 | 101 | John | reports | delete | denied | Permission denied |
| 1022 | 105 | Sarah | payments | publish | denied | Inactive user |
| 1023 | 999 | `None` | payments | publish | denied | User not found |
| 1024 | 101 | John | payments | publish | denied | Unknown resource |

### Summary

```python
{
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
```

The original prediction listed 12 `posts` requests and 3 `payments` requests. The verified counts are 11 and 4, respectively. All other supplied checkpoints matched the reference calculation. The resource counts total 23 because request 1016 has an empty resource.

### Filtering and pagination

With the starter filters, the filtered audit records have these request IDs in order.

```text
1006, 1010, 1012, 1013, 1015, 1017, 1018
```

The lists below are shown by request ID. The actual page lists contain audit record dictionaries.

| Output | Expected value |
| --- | --- |
| `total_filtered_records` | `7` |
| `total_pages` | `4` |
| `first_page` | `[1006, 1010]` |
| `second_page` | `[1012, 1013]` |
| `first_page_has_next` | `True` |
| `second_page_has_next` | `True` |

## Required edge cases

| Case | Expected behavior |
| --- | --- |
| 1. Empty users | User totals are zero and `user_request_counts` is empty. Requests with valid IDs and fields are denied with `User not found`. An earlier field failure takes priority. |
| 2. Empty requests | Authorization and audit lists are empty. Request totals are zero. Known user request counts are zero, and no resources or reasons are counted. |
| 3. Empty role catalogue | Both valid-name sets and all effective sets are empty. Nonempty normalized role names are unknown. An active known user with valid request fields is denied with `Unknown resource`. |
| 4. User with no roles | Both per-user sets are empty. A request that passes the first seven rules is denied with `Permission denied`. |
| 5. User with only unknown roles | The unknown-role set records the names. The effective permission set is empty. |
| 6. User with recognized and unknown roles | The recognized role can still authorize its exact permissions, as for user 107. |
| 7. Duplicate and blank role names | `[" Editor ", "", "editor", " viewer ", " "]` becomes `["editor", "viewer"]` in that order. |
| 8. Overlapping role permissions | Two roles granting `("posts", "read")` give that user one copy of the permission. |
| 9. Inactive administrator | Assigned permissions are calculated. Requests that reach the active check receive `Inactive user`. The audit record still includes the user's name. |
| 10. Unknown user | A valid positive ID absent from the index receives `User not found` once the fields pass validation. The audit name is `None`. |
| 11. Boolean ID with a user numbered 1 | `True` is denied with `Invalid user ID`. The audit name is `None` and the request does not count for user `1`. `False` is also invalid. |
| 12. Zero and negative IDs | `0` and `-1` remain integers and are denied with `Invalid user ID`. |
| 13. Float, `None`, or invalid string ID | `103.0`, `None`, `"+103"`, and `"abc"` are denied with `Invalid user ID`. |
| 14. Whitespace and leading zeros | `" 00103 "` becomes integer `103`. |
| 15. Unicode numeric string | `" ١٠٣ "` becomes the string `"١٠٣"` and is denied with `Invalid user ID`. |
| 16. Empty or non-string resource or action | A resource such as `" "` or `0` fails the resource rule. An action such as `""` or `None` fails the action rule when earlier rules pass. |
| 17. Several failures on one request | `True` with an empty resource and action `None` fails first with `Invalid user ID`. Starter requests 1022–1024 show active-state, missing-user, and resource priority when multiple catalogue fields are unknown. |
| 18. Known resource and action but missing pair | `("reports", "delete")` is denied with `Permission denied` for starter user 101. |
| 19. Shared input roles list | If two users share one source list, their normalized lists are distinct. Changing one normalized roles list leaves the other list and source intact. |
| 20. Shared catalogue permission set | If two roles share a source set, each index value is a separate set. Changing one copy leaves the other copy and source intact. |
| 21. Users with identical effective permissions | Equal permission sets are separate objects. Empty unknown-role sets also belong to individual users. |
| 22. Mutation after normalization | Editing a normalized user dictionary, roles list, or request dictionary leaves the inputs intact. |
| 23. All requests allowed | Every request has an audit record with allowed status and `None` reason. The denied list and denial reason counts are empty. |
| 24. All requests denied | The allowed list and allowed count are empty and zero, respectively. Every audit record has denied status and its first-failure reason. |
| 25. No filter matches | The filtered list and both pages are empty. The filtered count and page count are zero, and both flags are `False`. |
| 26. Both filters disabled | All audit records appear in their original order. Pagination uses the full audit count. |
| 27. Only one filter enabled | Status-only filtering allows any resource with the matching status. Resource-only filtering allows either status for the matching resource. |
| 28. Page size exceeds result count | Three results with size five make one page. The second page is empty and both flags are `False`. |
| 29. Exactly divisible page count | Four results with size two make two pages of two. The first flag is `True` and the second is `False`. |
| 30. Partial final page | Three results with size two make a full first page and a one-record second page. The first flag is `True` and the second is `False`. |

Future test fixtures must preserve shared object references, including intentionally shared roles lists and permission sets. Rebuilding them from `repr()` strings loses the sharing these checks need to exercise.

## Complexity assessment questions

Use these variables in your analysis of your own implementation.

| Symbol | Meaning |
| --- | --- |
| `U` | Number of users |
| `R` | Number of roles in the catalogue |
| `P` | Total permission entries across all role sets |
| `L` | Total raw user-role assignments |
| `E` | Total permission entries examined while aggregating recognized user roles |
| `Q` | Number of API requests |
| `F` | Number of filtered audit records |
| `S` | Page size |

1. What is the average time complexity of each of the seven tasks and of your overall implementation? State the assumptions behind your analysis.
2. What additional space do the normalized data, indexes, effective permissions, authorization results, audit logs, summary dictionaries, filtered records, and page slices use? Identify new containers and reused object references.
3. How do your dictionary and set lookups compare with repeated scans of user lists and permission collections? Explain average-case lookup complexity, worst-case hash collisions, and their effect on authorization.

## Assessment rubric

| Component | Marks |
| --- | ---: |
| Task 1 — Normalize data | 10 |
| Task 2 — Build indexes | 10 |
| Task 3 — Effective permissions | 15 |
| Task 4 — Authorization | 20 |
| Task 5 — Audit logs | 15 |
| Task 6 — Usage statistics | 10 |
| Task 7 — Filtering and pagination | 10 |
| Edge-case handling | 5 |
| Complexity analysis | 3 |
| Readability and input preservation | 2 |
| **Total** | **100** |

## Run the exercise

Run from the repository root.

```bash
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/main.py
```

The program prints intermediate results and the usage summary. Run the permanent check-based suite from the repository root.

```bash
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/test_main.py
```

## Completion criteria

- The learner implements all seven tasks and passes mentor review.
- The mentor-authored automated suite passes, including edge cases and shared-reference isolation.
- The learner completes the complexity assessment and the mentor assigns the revised exercise score.
- Codex independently verifies the implementation and the exercise records are updated.

## Verified results and completion

**Completed on 2026-12-14.** The learner authored the seven tasks with mentor guidance during development. ChatGPT supplied the original automated suite and awarded **99.8/100** after feedback. Codex reviewed the implementation, reproduced the original test result, strengthened the permanent suite, and independently verified the assessment outcome. [Assessment record](../../../assessments/phase-01-python-foundations/README.md#exercise-08--role-based-permissions-and-api-event-processing)

### Runtime evidence

Both Python commands above exited with status 0 on CPython 3.14.9, macOS arm64, using the project's `.venv/bin/python`.

| Verification | Passed | Failed | Scope |
| --- | ---: | ---: | --- |
| Original mentor suite | 963 | 0 | 11 groups. The learner reported this result in VS Code, and Codex reproduced it locally. |
| Revised permanent suite | 991 | 0 | 11 groups on the unchanged learner implementation. |
| Independent checks | 382 | 0 | 13 scenarios run with `.venv/bin/python -E -B -`. |

The independent checks used a separate calculation from the original inputs. They covered the starter dataset (51 checks), mixed requests and shared references (34), empty inputs (108), and filter, authorization, and pagination extremes (189).

| Task | Confirmed behavior |
| --- | --- |
| 1. Normalize | Names and roles normalize in source order. Duplicate and blank roles are removed, unknown roles stay, and only ASCII digit strings convert to integer IDs. Normalized dictionaries and roles lists are independent. |
| 2. Index | User lookup reuses normalized records. Each role has an independent permission set. Resource and action sets follow the supplied catalogue. |
| 3. Combine permissions | Each user has independent effective and unknown-role sets. Overlapping grants are counted once per user. Inactive users still have their assigned grants. |
| 4. Authorize | The first failure follows all eight priorities. Booleans and floats equal to a user ID are rejected. Permission checks use the exact pair, including for admins. |
| 5. Audit | All seven audit fields matched, and log order followed the requests even when IDs were out of sequence. The program uses indexed authorization results. |
| 6. Summarize | Counts matched the audit outcomes, including requests from denied known users, zero-request users, and nonempty unknown resources. The allowed and denied list lengths agreed with the audit status counts in every scenario. |
| 7. Paginate | Each filter works alone and in combination. Page lists are independent and reuse the audit dictionaries. Exact fits, partial and empty pages, and Boolean next-page flags matched. |

All 24 starter audit records and the complete summary matched the expected tables. The observed counts were 8 users, 7 active and 1 inactive, and 24 requests, 7 allowed and 17 denied. The resource counts were 4 for `users`, 4 for `reports`, 11 for `posts`, and 4 for `payments`. The filtered records made 4 pages. The first two pages held `[1006, 1010]` and `[1012, 1013]`, and both next-page flags were `True`. [Verified expected outputs](#verified-expected-outputs)

### Permanent test improvements

- Replaced generic pagination descriptions with the status filter, resource filter, page size, and expected behavior for each check. All 60 combinations use audit records fixed independently of the program output. The suite verifies exact pages, Boolean flags, and list containers.
- Replaced the ambiguous allowed-count check with exact allowed and denied records, audit statuses and reasons, and the original order for both extremes. Added full starter authorization and normalized request checks, typed audit comparisons, and an alternate catalogue with names absent from the starter.
- Tightened type checks for IDs, normalized fields, summary integers, page metadata, and preserved input. Added explicit zero-count checks when requests are empty.
- The abstract syntax tree (AST) fixture loader now targets the initial input assignments and deep-copies the whole fixture once. Tests verify that shared source references reach the program. They also mutate normalized values and permission sets, check audit reference reuse, and rerun the same fixture to verify isolation between executions. [Permanent suite](test_main.py)

### Negative controls

Codex ran 20 intentionally incorrect variants using in-memory copies, with one change per variant. Each revised run exited with status 1 and reported failed checks. The exercise file itself stayed intact.

| Area | Variants detected by the revised suite |
| --- | --- |
| Authorization and indexes | Accept Boolean IDs, accept float IDs, ignore inactivity, change validation priority, check resource and action separately, hardcode starter catalogue names, deny the all-allowed case, or allow the all-denied case. |
| References and order | Share effective sets, share unknown-role sets, sort audit records by ID, or mutate original request dictionaries during normalization. |
| Statistics and types | Count unknown users, count invalid IDs equal to known IDs, use a Boolean count, or store one audit ID as a float. |
| Pagination | Round the page count down, shift the first page, repeat the first page for the second, or use an integer flag. |

The original suite missed six of these changes. They were hardcoded catalogue names, swapped results for each of the two authorization extremes, a Boolean count, a float audit ID, and an integer pagination flag. Three other variants caused the original suite to raise an error. The revised suite reported a specific failed check for all 20 variants. These runs cover the listed variants.

### Complexity of the submitted implementation

In addition to the variables in the exercise questions, let `K` be the total number of effective permission entries stored across all users. These bounds assume bounded field lengths and average-case dictionary and set operations. The space column includes containers introduced by each task and omits constant costs where the input can grow.

| Task | Average time | Additional space |
| --- | --- | --- |
| 1. Normalize | O(U + L + Q) | O(U + L + Q) |
| 2. Index | O(U + R + P) | O(U + R + P) |
| 3. Combine permissions | O(U + L + E) | O(U + L + K) |
| 4. Authorize | O(Q) | O(Q) |
| 5. Audit | O(Q) | O(Q) |
| 6. Summarize | O(U + Q) | O(U + Q) |
| 7. Paginate | O(1 + Q + min(F, 2S)), or O(1 + Q) | O(1 + F) |

Overall average time is **O(1 + U + R + P + L + E + Q)**. The extra space is **O(1 + U + R + P + L + K + Q)**. Replacing `K` with `E` gives a looser space bound.

For the starter, `U = 8`, `R = 4`, `P = 20`, `L = 11`, `E = 37`, `K = 34`, `Q = 24`, `F = 7`, and `S = 2`. A single catalogue grant can appear in the set of every user with that role. Therefore the 34 stored entries can exceed the 20 catalogue entries even though each user set removes duplicates. The two page slices together copy up to `min(F, 2S)` references. They reuse the audit records, and the user index reuses the normalized dictionaries.

### Backend lookup trade-off

In a batch authorization job with 100,000 users and 500,000 requests, repeated list scans use O(1) extra space. Average time is O(U × Q) with reasonably distributed matches, and worst-case time is also O(U × Q), with up to 50 billion user comparisons.

A user dictionary adds O(U) space. On average, the work is O(U + Q), or about 100,000 index insertions and 500,000 lookups. The index holds references to existing user dictionaries. With severe collisions, building the index can take O(U²) and the lookups can take O(U × Q). Those counts illustrate the amount of work. Execution time was not benchmarked.

CPython dictionaries use open addressing. After a collision they probe other slots in the table. Integer hashes are generally deterministic, while CPython randomizes string and bytes hashes by default. The local interpreter returned the same hash for three distinct positive integers spaced by its integer hash modulus. In a backend batch job, indexing trades memory for fewer repeated searches. The same approach applies to combining role grants and looking up prior audit outcomes. This exercise covers an in-memory permission decision and audit flow for the documented input scope.

### Assessment and review notes

The mentor deducted 0.05 for an initially less precise pagination bound, 0.10 for undercounting cumulative effective permission storage, and 0.05 for describing separate collision chaining instead of CPython's dictionary probing. The learner subsequently corrected the time and space explanations. The complexity result remains **2.80/3**, with the overall **99.8/100** confirmed.

The review found no functional defect within the documented input scope. Optional cleanup includes removing the initial roles-list copy that is replaced later, fixing the misspelled headings, expressing the two exclusive audit branches directly, and removing unused pagination state. The learner's implementation was kept as submitted.

The next learning activity is the consolidated Lesson 03 assessment. Interview preparation and final theory notes and review remain pending.
