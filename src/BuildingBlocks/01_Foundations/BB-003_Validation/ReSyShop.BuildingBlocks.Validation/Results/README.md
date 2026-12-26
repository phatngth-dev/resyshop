# Results

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `Results`

## Purpose

Place operation results and mapping helpers here. Keep result semantics consistent and avoid duplicating the repository's general Result primitive.

## What to implement

- Document the public behavior and expected inputs/outputs before implementation.
- Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.
- Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.
- Record external dependencies and configuration requirements in the project README.

## Boundaries

- Do not add unrelated responsibilities to this directory.
- Do not expose provider SDK types through provider-neutral contracts.
- Keep business-specific rules in the owning module.
