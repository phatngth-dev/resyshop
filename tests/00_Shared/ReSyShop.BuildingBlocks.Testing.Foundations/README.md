# ReSyShop.BuildingBlocks.Testing.Foundations

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `ReSyShop.BuildingBlocks.Testing.Foundations`

## Purpose

Shared test-only utilities. Production projects must never reference this project.

## What to implement

- Document the public behavior and expected inputs/outputs before implementation.
- Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.
- Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.
- Record external dependencies and configuration requirements in the project README.

## Boundaries

- Keep test frameworks and containers out of `src/`.
- Share only stable test primitives; avoid making tests depend on each other's implementation.
