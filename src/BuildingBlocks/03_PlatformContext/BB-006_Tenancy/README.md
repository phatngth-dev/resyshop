# BB-006 — Tenancy

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/03_PlatformContext/BB-006_Tenancy`


## Purpose

Tenant identity, resolution and isolation mechanisms; tenant business lifecycle remains a module concern.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Tenancy.Abstractions` — **contracts**, Planned: Tenant identity, context, resolution and isolation contracts.
- `ReSyShop.BuildingBlocks.Tenancy` — **core**, Planned: Provider-neutral tenant resolution, context and policy orchestration.
- `ReSyShop.BuildingBlocks.Tenancy.AspNetCore` — **framework**, Planned: Resolve tenant context from HTTP request boundaries.
- `ReSyShop.BuildingBlocks.Tenancy.EntityFrameworkCore` — **framework**, Planned: EF Core tenant query filters, model conventions and connection selection hooks.
- `ReSyShop.BuildingBlocks.Tenancy.Messaging` — **framework**, Planned: Propagate tenant context across message boundaries.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
