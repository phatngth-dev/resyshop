# BB-001 — Primitives

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/01_Foundations/BB-001_Primitives`


## Purpose

Small, stable, provider-neutral primitives shared across modules and technical capabilities.
## Priority

P0
## Projects

- `ReSyShop.BuildingBlocks.Primitives` — **primitives**, Planned: Fundamental reusable types; not a shared business-domain model.

## Capability-specific boundaries
- Keep domain-specific value objects in their owning module.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
