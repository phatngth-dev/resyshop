# BB-018 — Webhooks

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-018_Webhooks`


## Purpose

Webhook signing, verification and delivery mechanisms; subscription lifecycle and business configuration remain module-owned.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Webhooks.Abstractions` — **contracts**, Planned: Webhook payload, signature and delivery contracts.
- `ReSyShop.BuildingBlocks.Webhooks` — **core**, Planned: Provider-neutral signature validation and delivery orchestration.
- `ReSyShop.BuildingBlocks.Webhooks.AspNetCore` — **framework**, Optional: HTTP endpoints and request validation for webhook ingestion.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
