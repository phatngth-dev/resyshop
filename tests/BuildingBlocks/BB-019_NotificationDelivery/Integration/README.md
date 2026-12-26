# Notification Delivery — Integration tests

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `Integration`

## Purpose

Exercise actual framework/provider behavior. Use disposable real infrastructure where applicable; do not substitute an in-memory fake for database-provider behavior.

## What to implement

- Document the public behavior and expected inputs/outputs before implementation.
- Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.
- Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.
- Record external dependencies and configuration requirements in the project README.

## Boundaries

- Reference only the production projects and test utilities required by this suite.
- Do not add tests that require an unrelated provider or host.
- Keep deterministic unit tests separate from infrastructure-dependent integration tests.
