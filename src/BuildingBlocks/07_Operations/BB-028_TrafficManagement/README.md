# BB-028 — Traffic Management

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/07_Operations/BB-028_TrafficManagement`


## Purpose

Rate limits, quotas and concurrency controls for APIs and distributed services.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.TrafficManagement.Abstractions` — **contracts**, Planned: Rate-limit, quota and concurrency policy contracts.
- `ReSyShop.BuildingBlocks.TrafficManagement.AspNetCore` — **framework**, Planned: ASP.NET Core rate-limit middleware and endpoint policies.
- `ReSyShop.BuildingBlocks.TrafficManagement.Redis` — **provider**, Optional: Distributed counters, quotas and atomic rate-limit storage.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
