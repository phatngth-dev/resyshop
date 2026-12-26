# BB-011 — Transactions

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-011_Transactions`


## Purpose

Transaction execution contracts and framework-specific unit-of-work integration.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Transactions.Abstractions` — **contracts**, Planned: Transaction boundary, execution and result contracts.
- `ReSyShop.BuildingBlocks.Transactions` — **core**, Planned: Provider-neutral transaction coordination and execution policies.
- `ReSyShop.BuildingBlocks.Transactions.EFCore` — **framework**, Planned: EF Core transaction and SaveChanges integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
