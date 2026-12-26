# BB-013 — Idempotency

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-013_Idempotency`


## Purpose

Idempotent execution, request fingerprinting and durable result storage adapters.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Idempotency.Abstractions` — **contracts**, Planned: Idempotency keys, execution requests and stored-result contracts.
- `ReSyShop.BuildingBlocks.Idempotency` — **core**, Planned: Provider-neutral idempotency execution and fingerprinting policies.
- `ReSyShop.BuildingBlocks.Idempotency.EntityFrameworkCore` — **framework**, Planned: Durable idempotency storage using EF Core.
- `ReSyShop.BuildingBlocks.Idempotency.Redis` — **provider**, Optional: Redis-backed idempotency storage and atomic operations.
- `ReSyShop.BuildingBlocks.Idempotency.AspNetCore` — **framework**, Planned: HTTP idempotency key extraction and response replay integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
