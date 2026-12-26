# BB-027 — API Host

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/08_Hosting/BB-027_ApiHost`


## Purpose

Reusable ASP.NET Core API conventions: Problem Details, OpenAPI, versioning, filters and endpoint conventions.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.ApiHost.AspNetCore` — **framework**, Planned: Cross-cutting HTTP API host conventions; module endpoints remain in modules.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
