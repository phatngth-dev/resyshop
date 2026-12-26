# BB-012 — Caching

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-012_Caching`


## Purpose

Cache contracts, memory/Redis implementations and optional hybrid caching.
## Priority

P0
## Projects

- `ReSyShop.BuildingBlocks.Caching.Abstractions` — **contracts**, Planned: Cache store, invalidation, key and entry contracts.
- `ReSyShop.BuildingBlocks.Caching.Memory` — **provider**, Planned: In-process memory cache implementation.
- `ReSyShop.BuildingBlocks.Caching.Redis` — **provider**, Planned: Distributed Redis cache implementation and invalidation mechanisms.
- `ReSyShop.BuildingBlocks.Caching.Hybrid` — **provider**, Optional: Optional two-level local/distributed cache composition.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
