# BB-031 — Realtime

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-031_Realtime`


## Purpose

Realtime connection and group contracts with SignalR and optional scale-out integrations.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Realtime.Abstractions` — **contracts**, Planned: Connection, group, publish and realtime event contracts.
- `ReSyShop.BuildingBlocks.Realtime.SignalR` — **framework**, Optional: SignalR hub and publishing integration.
- `ReSyShop.BuildingBlocks.Realtime.SignalR.Redis` — **provider**, Optional: Redis scale-out/backplane integration for SignalR.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
