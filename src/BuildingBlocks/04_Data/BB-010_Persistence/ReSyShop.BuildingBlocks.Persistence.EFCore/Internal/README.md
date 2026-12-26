# Internal

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `Internal`

## Purpose

Keep implementation details that are not part of the public API. Prefer internal types and avoid exposing SDK DTOs.

## What to implement

- Document the public behavior and expected inputs/outputs before implementation.
- Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.
- Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.
- Record external dependencies and configuration requirements in the project README.

## Boundaries

- Do not add unrelated responsibilities to this directory.
- Do not expose provider SDK types through provider-neutral contracts.
- Keep business-specific rules in the owning module.
