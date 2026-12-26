# BB-026 — Auditing

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/07_Operations/BB-026_Auditing`


## Purpose

Audit record contracts, enrichment and storage/export adapters; business audit meaning remains module-owned.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Auditing.Abstractions` — **contracts**, Planned: Audit actor, action, resource, change and record contracts.
- `ReSyShop.BuildingBlocks.Auditing` — **core**, Planned: Provider-neutral audit recording, enrichment, classification and redaction.
- `ReSyShop.BuildingBlocks.Auditing.EntityFrameworkCore` — **framework**, Optional: EF Core change tracking and audit capture.
- `ReSyShop.BuildingBlocks.Auditing.Messaging` — **framework**, Optional: Publish and consume audit records through messaging contracts.
- `ReSyShop.BuildingBlocks.Auditing.Siem` — **provider**, Optional: SIEM export and security-event mapping.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
