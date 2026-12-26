# DurableExecution

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `DurableExecution`

## Purpose

Organize the `Background Processing` framework implementation for the `DurableExecution` concern. Add focused types for this responsibility, document invariants and failure behavior, and keep unrelated concerns in their own folders.

## What to implement

- Document the public behavior and expected inputs/outputs before implementation.
- Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.
- Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.
- Record external dependencies and configuration requirements in the project README.

## Boundaries

- Do not add unrelated responsibilities to this directory.
- Do not expose provider SDK types through provider-neutral contracts.
- Keep business-specific rules in the owning module.
