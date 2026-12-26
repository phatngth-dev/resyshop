# BB-003 — Validation

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/01_Foundations/BB-003_Validation`


## Purpose

Reusable validation contracts and execution; adapters integrate concrete validation libraries and HTTP response conventions.
## Priority

P0
## Projects

- `ReSyShop.BuildingBlocks.Validation.Abstractions` — **contracts**, Planned: Validation contracts, result models and stable validation errors.
- `ReSyShop.BuildingBlocks.Validation` — **core**, Planned: Provider-neutral validation execution and composition.
- `ReSyShop.BuildingBlocks.Validation.FluentValidation` — **framework**, Planned: Adapter between the platform validation contracts and FluentValidation.
- `ReSyShop.BuildingBlocks.Validation.AspNetCore` — **framework**, Planned: Translate validation failures into consistent ASP.NET Core endpoint and Problem Details behavior.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
