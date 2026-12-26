# ReSyShop.Modules.Samples.Application

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `ReSyShop.Modules.Samples.Application`

## Purpose

Sample module use cases and application orchestration. Depend on domain and stable technical contracts, not providers.

## What to implement

- Document the public behavior and expected inputs/outputs before implementation.
- Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.
- Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.
- Record external dependencies and configuration requirements in the project README.

## Boundaries

- Keep business invariants and workflows inside the module.
- Application code depends on contracts, not infrastructure providers.
- Infrastructure implements module-owned ports and owns the module DbContext.
- Presentation maps transport requests to use cases; it does not implement business rules.
