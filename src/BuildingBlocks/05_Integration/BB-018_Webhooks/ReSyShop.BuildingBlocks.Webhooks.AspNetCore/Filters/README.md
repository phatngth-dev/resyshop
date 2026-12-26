# Filters

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `Filters`

## Purpose

Implement framework filters for narrowly defined cross-cutting behavior. Do not move module authorization or business validation here.

## What to implement

- Document the public behavior and expected inputs/outputs before implementation.
- Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.
- Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.
- Record external dependencies and configuration requirements in the project README.

## Boundaries

- Do not add unrelated responsibilities to this directory.
- Do not expose provider SDK types through provider-neutral contracts.
- Keep business-specific rules in the owning module.
