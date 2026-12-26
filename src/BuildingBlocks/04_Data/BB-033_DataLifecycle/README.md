# BB-033 — Data Lifecycle

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-033_DataLifecycle`


## Purpose

Reusable retention, archival, classification and deletion mechanisms; regulatory workflows remain module-owned.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.DataLifecycle.Abstractions` — **contracts**, Planned: Data lifecycle operations, retention and archival contracts.
- `ReSyShop.BuildingBlocks.DataLifecycle` — **core**, Planned: Provider-neutral lifecycle policy evaluation and orchestration.
- `ReSyShop.BuildingBlocks.DataLifecycle.EntityFrameworkCore` — **framework**, Optional: Database-backed data retention, archival and deletion adapters.
- `ReSyShop.BuildingBlocks.DataLifecycle.ObjectStorage` — **framework**, Optional: Object-storage retention, archival and deletion integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
