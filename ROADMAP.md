# Backend engineering roadmap

This curriculum describes planned work. [Progress](PROGRESS.md) records what the learner has demonstrated. Use a short diagnostic for familiar material and spend more time where gaps appear. Review the internal mechanism, predict behavior, practice independently, debug a failure, and explain the result before advancing. Project requirements grow with each phase. Use each phase’s final explanation and debugging goals as interview prompts. Rehearse explaining choices, evidence, and trade-offs in plain English. There are no fixed completion dates.

### Phase 1 — Python foundations

Build reliable Python programs and explain their behavior from execution through testing.

**Prerequisites and phase dependencies.** General programming experience is useful. This phase starts the roadmap.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

**First two lessons.** Lesson 1 covers execution, typing, names, objects, equality, mutation, and copying. Lesson 2 covers allocation, `id()`, lifetime, reference counting, garbage collection, cycles, and which behaviors are specific to CPython.

#### Python execution and internals

- Python source code.
- Compilation and bytecode.
- Python interpreters.
- CPython execution model.
- Python virtual machine.
- Python object model.
- Dynamic typing.
- Strong typing.
- Variables and object references.
- Mutable and immutable objects.
- Object identity.
- Equality.
- Shallow copying.
- Deep copying.
- Memory allocation.
- Object lifetime.
- Reference counting.
- Garbage collection.
- Reference cycles.
- Python memory management.

#### Python language fundamentals

Lesson 03 learning, assessment, and documentation are complete with final mentor approval. The [consolidated notes](notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md) group the scope below into the 19 topics studied with the mentor. [Progress](PROGRESS.md) records the approval.

- Numeric data types.
- Strings.
- Boolean values.
- None.
- Lists.
- Tuples.
- Sets.
- Dictionaries.
- Hashability.
- Operators.
- Conditional statements.
- Loops.
- Comprehensions.
- Unpacking.
- Pattern matching.
- Data structure selection.
- Time and space complexity fundamentals.

#### Functions and modularity

This is Lesson 04. Build on names and object references, control flow, collections, and packing and unpacking. The lesson has not started.

- Function definitions.
- Parameters and arguments.
- Positional and keyword arguments.
- Default arguments.
- args and kwargs.
- Return values.
- Scope.
- LEGB rule.
- Closures.
- Higher-order functions.
- Lambda expressions.
- Modules.
- Packages.
- Imports.
- Python packaging fundamentals.
- Virtual environments.
- Dependency management.

#### Error handling and file operations

- Exceptions.
- Exception hierarchy.
- try, except, else, and finally.
- Custom exceptions.
- Exception chaining.
- File handling.
- Text and binary files.
- JSON.
- CSV.
- pathlib.
- Context managers.

#### Object-oriented programming

- Classes and objects.
- Instance attributes.
- Class attributes.
- Instance methods.
- Class methods.
- Static methods.
- Constructors.
- Encapsulation.
- Inheritance.
- Polymorphism.
- Composition.
- Method resolution order.
- Abstract base classes.
- Protocols.
- Magic methods.
- Properties.
- Dataclasses.
- SOLID principles.

#### Advanced Python

- Decorators.
- Iterables.
- Iterators.
- Generators.
- Lazy evaluation.
- Context manager implementation.
- Type hints.
- Generics.
- Type checking.
- Functional programming concepts.
- Descriptors.
- Python introspection.
- Relevant metaprogramming fundamentals.

#### Concurrency and parallelism

- Processes.
- Threads.
- Threading.
- Multiprocessing.
- Race conditions.
- Locks.
- Synchronization.
- Deadlocks.
- CPU-bound operations.
- I/O-bound operations.
- Asynchronous programming.
- Coroutines.
- asyncio.
- Event loops.
- Tasks.
- Futures.
- Cancellation.
- GIL.
- CPython free-threading considerations.
- Version-specific concurrency behaviour.

#### Engineering practices

- PEP 8.
- Python coding conventions.
- Debugging.
- Logging.
- Unit testing.
- unittest.
- pytest.
- Test fixtures.
- Mocking.
- Type checking.
- Code formatting.
- Linting.
- Profiling.
- Performance fundamentals.

**Practice, project, and completion evidence.** Predict and verify object behavior, then write and debug a small standard-library data import and validation tool. Exercise malformed files, repeated input, empty data, and independent records. Use safe file paths and fictional data. Debug with breakpoints and tracebacks. Finish by explaining name binding, copies, exceptions, and concurrency choices and by showing passing checks for normal and failure cases.

### Phase 2 — Web and networking fundamentals

Trace a request from a Flutter client through the network to a server and back.

**Prerequisites and phase dependencies.** Phase 1 scripting and error handling help with local diagnostics. Prior REST use starts with a short diagnostic.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Connection setup

- Client-server architecture.
- Networking fundamentals.
- OSI and TCP/IP models.
- IP addresses.
- Ports.
- Sockets.
- DNS.
- TCP.
- UDP.
- QUIC fundamentals.
- Connection establishment.

#### HTTP semantics and transport

- HTTP lifecycle.
- HTTP request and response structure.
- HTTP methods.
- HTTP status codes.
- HTTP headers.
- Request and response bodies.
- Content negotiation.
- HTTP/1.1.
- HTTP/2.
- HTTP/3.
- HTTPS.
- TLS.
- Certificates.

#### State, cross-origin requests, and server push

- Cookies.
- Sessions.
- REST architecture.
- REST constraints.
- CORS.
- WebSockets.
- Server-Sent Events.
- Long polling.

#### Intermediaries and diagnostics

- Proxies.
- Reverse proxies.
- Load balancer fundamentals.
- Networking debugging.
- curl and relevant diagnostic tools.

**Practice, project, and completion evidence.** Trace a local request using verbose curl output. Compare connection failures with HTTP errors and exercise methods, status codes, and content negotiation. Explain certificate validation, cookie attributes and cross-origin behavior. Finish by diagnosing an unfamiliar local request failure and explaining protocol choices, connection setup, and server-push options.

### Phase 3 — Backend engineering fundamentals

Design and test the responsibilities inside a backend service.

**Prerequisites and phase dependencies.** Phases 1 and 2 supply implementation and protocol fundamentals.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Request handling and application layers

- Backend application architecture.
- Request-response lifecycle.
- Web servers.
- Application servers.
- Routing.
- Middleware.
- Serialization.
- Deserialization.
- Input validation.
- Controllers.
- Services.
- Repositories.
- Dependency injection.
- Separation of concerns.
- Layered architecture.
- Clean Architecture.
- Domain modeling fundamentals.
- Configuration management.

#### Identity and access

- Authentication.
- Authorization.
- Password hashing.
- Session-based authentication.
- JWT.
- Access tokens.
- Refresh tokens.
- OAuth 2.0.
- OpenID Connect.
- Role-based access control.

#### API contracts and reliability

- Error handling.
- Structured logging.
- API pagination.
- Filtering.
- Sorting.
- API versioning.
- Idempotency.
- Rate limiting.
- Caching.

#### Asynchronous backend work

- Background processing.
- Scheduled jobs.
- Message queues.
- Webhooks.

#### Documentation, testing, and security

- API documentation.
- Unit testing.
- Integration testing.
- End-to-end testing.
- Backend security.
- OWASP API security principles.
- Common backend vulnerabilities.
- Secure input handling.
- Secrets management fundamentals.

**Practice, project, and completion evidence.** Design a fictional inventory API with routing, validation, authorization, pagination, and an idempotent write. Draw the request path through layers. Test failure paths, permission boundaries, duplicate requests, and complete workflows. Trace errors with correlation identifiers and logs that exclude secrets. Finish by explaining design trade-offs and showing how the service handles bad input, retries, and forbidden operations.

### Phase 4 — Databases

Model data, write correct queries, and reason about performance and concurrent changes.

**Prerequisites and phase dependencies.** Phase 1 for integration and Phase 3 for modeling application operations.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Relational databases

- Database fundamentals.
- Relational database architecture.
- PostgreSQL.
- Tables.
- Rows.
- Columns.
- Data types.
- SQL.
- DDL.
- DML.
- DCL.
- TCL.
- Database modeling.
- Entity relationships.
- Primary keys.
- Foreign keys.
- Constraints.
- Normalization.
- Denormalization.

#### SQL proficiency

- SELECT queries.
- Filtering.
- Sorting.
- Aggregations.
- GROUP BY.
- HAVING.
- Joins.
- Subqueries.
- Common table expressions.
- Recursive queries.
- Window functions.
- Views.
- Materialized views.
- Stored procedures and functions.
- Triggers.

#### Database internals and performance

- Indexes.
- B-tree indexes.
- Other relevant PostgreSQL index types.
- Composite indexes.
- Query execution plans.
- EXPLAIN.
- EXPLAIN ANALYZE.
- Query optimization.
- Transactions.
- ACID.
- Isolation levels.
- MVCC.
- Locking.
- Deadlocks.
- Connection pooling.
- Database migrations.
- Backup and recovery fundamentals.
- Database performance optimization.

#### Database integration

- Python database drivers.
- SQLAlchemy.
- ORM fundamentals.
- ORM query generation.
- Relationships.
- Transactions.
- N+1 query problems.
- Lazy and eager loading.
- Alembic migrations.

#### Other database technologies

- Redis.
- Key-value databases.
- Caching strategies.
- Cache expiration.
- Cache invalidation.
- NoSQL fundamentals.
- Document databases.
- Relational versus non-relational trade-offs.

**Practice, project, and completion evidence.** Model an order system using PostgreSQL constraints, reporting queries, and migrations. Test invalid relationships, rollback, competing updates, and restricted access using local data and parameterized queries. Compare plans before and after indexing. Rehearse backup and restore in an approved local environment. Finish by explaining isolation, index costs, ORM query behavior, and a demonstrated recovery.

### Phase 5 — FastAPI

Build and explain a typed, asynchronous Python API where appropriate.

**Prerequisites and phase dependencies.** Phases 1–4, especially async Python, HTTP, service boundaries, and database transactions.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Server interface and routing

- ASGI.
- Uvicorn.
- FastAPI application structure.
- Routing.
- Path parameters.
- Query parameters.
- Request bodies.

#### Models and validation

- Pydantic.
- Data validation.
- Request models.
- Response models.

#### Request lifecycle and configuration

- Dependency injection.
- Middleware.
- Exception handling.
- Configuration.

#### Persistence and access control

- Database integration.
- SQLAlchemy.
- Database migrations.
- Authentication.
- Authorization.

#### Asynchronous work and connections

- Async programming.
- Background tasks.
- File uploads.
- WebSockets.

#### Contracts, tests, and operations

- API documentation.
- OpenAPI.
- Unit testing.
- Integration testing.
- Dependency overrides.
- Application architecture.
- Performance considerations.
- Security.
- Production deployment fundamentals.

**Practice, project, and completion evidence.** Build a production-oriented reservation API with validation, database migrations, authorization, documented contracts, and a deployment plan. Test with dependency overrides and database integration, including conflicts, untrusted uploads if implemented, and errors. Trace the request through ASGI and validation. Finish by demonstrating tested behavior and explaining dependency scope, blocking work, and background task limitations.

### Phase 6 — Django

Build a full Django application and explain how its components fit together.

**Prerequisites and phase dependencies.** Phases 1–4. Phase 5 provides a comparison point.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Project and request structure

- Django architecture.
- MVT architecture.
- Project structure.
- Application structure.
- Settings.
- URL routing.
- Views.

#### Data model and administration

- Models.
- Django ORM.
- QuerySets.
- Model relationships.
- Migrations.
- Django Admin.

#### Rendering and input

- Templates.
- Forms.
- Validation.

#### Request state and access control

- Middleware.
- Authentication.
- Authorization.
- Permissions.
- Custom user models.
- Sessions.

#### Events and transactions

- Signals.
- Transactions.

#### Assets, quality, and deployment

- Static and media files.
- Testing.
- Query optimization.
- Performance.
- Security.
- Deployment.

**Practice, project, and completion evidence.** Build a fictional support desk with admin, forms, permissions, migrations, and documented deployment. Test access control, CSRF protection, validation, and transaction behavior. Inspect generated SQL and diagnose settings or middleware issues. Finish by demonstrating working features and explaining the MVT path, QuerySet evaluation, and security decisions.

### Phase 7 — Django REST Framework

Build a REST API over a Django domain model.

**Prerequisites and phase dependencies.** Phase 6 plus Phases 2–4 for HTTP, authorization, and data access.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Serialization and endpoint construction

- DRF architecture.
- Serializers.
- Model serializers.
- Validation.
- API views.
- Generic views.
- Mixins.
- ViewSets.
- Routers.

#### Access control and throttling

- Authentication.
- Permissions.
- Throttling.

#### Collection endpoints and nested data

- Filtering.
- Searching.
- Ordering.
- Pagination.
- Nested relationships.

#### Contracts, quality, and operations

- API versioning.
- Error handling.
- API testing.
- Query optimization.
- N+1 query prevention.
- API documentation.
- API architecture.
- Security.
- Deployment.

**Practice, project, and completion evidence.** Build a production-oriented ticket API with versioned endpoints and permission-aware querysets. Test object-level access, invalid payloads, pagination, throttling, and query counts. Debug serializer and router behavior. Finish by demonstrating a documented API, explaining the serializer and permission lifecycle, and diagnosing an N+1 query.

### Phase 8 — Flask

Build a small Flask service and compare Python framework designs.

**Prerequisites and phase dependencies.** Phases 1–4 for fundamentals and Phases 5–7 for practical comparisons.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Server interface and application structure

- WSGI.
- Flask application structure.
- Application factories.
- Blueprints.

#### Context and request lifecycle

- Request context.
- Application context.
- Routing.
- Request handling.
- Response handling.

#### Integration and operations

- Configuration.
- Database integration.
- Authentication.
- API development.
- Flask extensions.
- Error handling.
- Testing.
- Security.
- Production deployment.

**Practice, project, and completion evidence.** Build a small reporting backend using an application factory and blueprints. Test isolated configuration, errors, and authentication. Trace WSGI and context lifetimes. Verify safe configuration and production server choices. Finish by explaining lifecycle differences and choosing among Flask, FastAPI, Django, and DRF for a concrete scenario.

### Phase 9 — JavaScript and TypeScript

Understand JavaScript runtime behavior and TypeScript compile-time checks.

**Prerequisites and phase dependencies.** Phase 1 offers comparison concepts. Phase 2 gives context for network payloads.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### JavaScript

- JavaScript fundamentals.
- Execution contexts.
- Scope.
- Closures.
- Hoisting.
- var, let, and const.
- Primitive and reference values.
- Equality.
- Objects.
- Prototypes.
- Arrays.
- Functions.
- Modules.
- Error handling.
- Promises.
- Async and await.
- Event loop.
- Microtasks and macrotasks.
- Memory management fundamentals.

#### TypeScript

- TypeScript fundamentals.
- Static typing.
- Type inference.
- Interfaces.
- Type aliases.
- Union types.
- Intersection types.
- Generics.
- Type narrowing.
- Utility types.
- TypeScript configuration.
- TypeScript tooling.
- Runtime validation.
- Testing.

**Practice, project, and completion evidence.** Build a small data validation and transformation module with tests for malformed input and asynchronous errors. Validate external input at runtime and avoid unsafe assumptions about types. Predict scheduling order, debug rejected promises, and compare behavior with Python and Dart. Finish by explaining lexical scope, prototypes, event-loop scheduling, and type erasure.

### Phase 10 — Node.js and Express.js

Build and diagnose a server using Node.js, Express, and TypeScript where appropriate.

**Prerequisites and phase dependencies.** Phases 2–4 for HTTP, service design, and data. Phase 9 for language and runtime foundations.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Runtime and input/output

- Node.js runtime.
- V8.
- libuv.
- Event loop.
- Non-blocking I/O.
- Thread pool.
- Streams.
- Buffers.

#### Packages and dependencies

- npm.
- Package management.
- Dependency management.

#### HTTP application lifecycle

- Express application structure.
- Routing.
- Middleware.
- Request validation.
- Error handling.

#### Persistence and access

- Database integration.
- ORM integration.
- Authentication.
- Authorization.
- API architecture.

#### Jobs and production operation

- Background jobs.
- Message queues.
- Logging.
- Testing.
- Performance.
- Security.
- Production deployment.

**Practice, project, and completion evidence.** Build a production-oriented job processing API with persistence, validation, permissions, and logging. Test middleware behavior, retries, failures, and database boundaries. Diagnose a blocked event loop or stream backpressure with local measurements. Finish by explaining when work runs on the event loop, thread pool, or elsewhere and demonstrating a secure tested service.

### Phase 11 — DevOps and production engineering

Package, operate, and recover a backend in a production-like environment.

**Prerequisites and phase dependencies.** Phases 2 and 4 plus one completed backend project from Phases 5–10.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Host fundamentals

- Linux fundamentals.
- Filesystem fundamentals.
- File permissions.
- Shell scripting.
- Processes.
- Services.
- Environment configuration.
- Networking.
- SSH fundamentals.

#### Containers

- Docker.
- Docker images.
- Containers.
- Dockerfiles.
- Multi-stage builds.
- Docker Compose.
- Container networking.
- Volumes.
- Container security.

#### Pipelines and ingress

- CI/CD.
- GitHub Actions.
- Automated testing pipelines.
- Nginx.
- Reverse proxies.
- TLS configuration.

#### Infrastructure and deployment

- Cloud computing fundamentals.
- Infrastructure fundamentals.
- Deployment strategies.
- Rolling deployments.
- Blue-green deployments.
- Secrets management.

#### Observability, recovery, and operations

- Logging.
- Monitoring.
- Metrics.
- Distributed tracing.
- Observability.
- Health checks.
- Readiness checks.
- Database backups.
- Recovery strategies.
- Production troubleshooting.
- Incident management fundamentals.
- Infrastructure cost considerations.

**Practice, project, and completion evidence.** Build a containerized service with a test pipeline, reverse proxy, health checks, and operational notes. Rehearse rollback and recovery, exercise missing configuration and readiness failures, and trace incidents using logs and metrics. Limit privileges and protect secrets. Finish by demonstrating a reproducible local deployment and explaining rollout and recovery trade-offs. Deploy externally only with explicit approval.

### Phase 12 — System design and distributed systems

Design systems that meet measurable requirements and handle failures.

**Prerequisites and phase dependencies.** Phases 2–4 and 11, with practical service experience from Phases 5–10.

**Ordered topics.** Work through related topics in short lessons. Explain the internal behavior and reproduce the important cases locally.

#### Requirements and capacity

- System design fundamentals.
- Functional requirements.
- Non-functional requirements.
- Scalability.
- Availability.
- Reliability.
- Durability.
- Latency.
- Throughput.
- Capacity estimation.

#### Scaling and data placement

- Vertical scaling.
- Horizontal scaling.
- Load balancing.
- Caching strategies.
- Database replication.
- Database partitioning.
- Sharding.

#### Distributed consistency

- CAP theorem.
- Consistency models.
- Strong consistency.
- Eventual consistency.

#### Messaging and service boundaries

- Message queues.
- Publish-subscribe systems.
- Event-driven architecture.
- Monoliths.
- Modular monoliths.
- Microservices.

#### Coordination and failure handling

- Distributed transactions.
- Saga patterns.
- Failure handling.
- Retries.
- Exponential backoff.
- Circuit breakers.
- Idempotency.
- Distributed locking fundamentals.

#### Service operation and design interviews

- API gateways.
- Service discovery.
- Distributed observability.
- Fault tolerance.
- Disaster recovery.
- Security.
- Cost and performance trade-offs.
- Practical system design interview problems.

**Practice, project, and completion evidence.** Start with a modular monolith for an order system. Add queues, replication, or service boundaries only when a stated requirement warrants them. Estimate capacity, simulate duplicate events and partial failure, and verify recovery and authorization boundaries in the design. Diagnose a latency or availability scenario from traces and metrics. Finish by defending consistency, reliability, security, and cost trade-offs in a design interview.

## Supporting development skills

Learn Git and GitHub, terminal and shell use, IDE productivity, debugging tools, dependency management, repository hygiene, technical documentation, code review, and development workflows when a practical task calls for them. Revise familiar skills selectively. The first Git task is manually creating and verifying `.gitignore` before staging. Python learning can proceed independently.

## Phase directory identifiers

| Phase | Directory |
| --- | --- |
| 1 | `phase-01-python-foundations/` |
| 2 | `phase-02-web-networking/` |
| 3 | `phase-03-backend-fundamentals/` |
| 4 | `phase-04-databases/` |
| 5 | `phase-05-fastapi/` |
| 6 | `phase-06-django/` |
| 7 | `phase-07-django-rest-framework/` |
| 8 | `phase-08-flask/` |
| 9 | `phase-09-javascript-typescript/` |
| 10 | `phase-10-nodejs-express/` |
| 11 | `phase-11-devops/` |
| 12 | `phase-12-system-design/` |
