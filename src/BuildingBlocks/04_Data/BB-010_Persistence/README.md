# BB-010 — Persistence

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-010_Persistence`


## Purpose

Reusable persistence conventions and provider integrations; individual modules own their DbContexts, entities, mappings and migrations.
## Priority

P0
## Projects

- `ReSyShop.BuildingBlocks.Persistence.Abstractions` — **contracts**, Optional: Optional shared persistence contracts only where real cross-module reuse exists.
- `ReSyShop.BuildingBlocks.Persistence.EFCore` — **framework**, Planned: Reusable EF Core conventions, interceptors, configuration and diagnostics.
- `ReSyShop.BuildingBlocks.Persistence.PostgreSql` — **provider**, Optional: PostgreSQL-specific EF Core provider configuration and mappings.
- `ReSyShop.BuildingBlocks.Persistence.SqlServer` — **provider**, Optional: SQL Server-specific EF Core provider configuration and mappings.
- `ReSyShop.BuildingBlocks.Persistence.Dapper` — **framework**, Optional: Dapper connection, command, query and type-handler integration.

## Capability-specific boundaries
- Do not introduce a generic repository merely to unify EF Core and Dapper.
- Each module should own its DbContext and persistence model.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
