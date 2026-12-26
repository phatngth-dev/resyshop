# BB-037 — Migrations

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-037_Migrations`


## Purpose

Migration discovery, execution, history and coordination; schema ownership remains with modules.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Migrations.Abstractions` — **contracts**, Planned: Migration runner, descriptor and execution-result contracts.
- `ReSyShop.BuildingBlocks.Migrations.EFCore` — **framework**, Planned: EF Core migration discovery and execution integration.
- `ReSyShop.BuildingBlocks.Migrations.DbUp` — **provider**, Optional: Optional DbUp script execution and journaling integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
