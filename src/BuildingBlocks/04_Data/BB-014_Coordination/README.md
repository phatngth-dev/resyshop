# BB-014 — Coordination

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-014_Coordination`


## Purpose

Distributed locks, leases and semaphores used to coordinate independent processes.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Coordination.Abstractions` — **contracts**, Planned: Distributed lock, lease and semaphore contracts.
- `ReSyShop.BuildingBlocks.Coordination.PostgreSql` — **provider**, Optional: PostgreSQL advisory locks and lease mechanisms.
- `ReSyShop.BuildingBlocks.Coordination.SqlServer` — **provider**, Optional: SQL Server application locks and lease mechanisms.
- `ReSyShop.BuildingBlocks.Coordination.Redis` — **provider**, Optional: Redis-backed locks, leases and atomic coordination scripts.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
