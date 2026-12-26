# BB-017 — Resilience

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/07_Operations/BB-017_Resilience`


## Purpose

Reusable resilience pipelines for outbound HTTP, messaging and data operations.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Resilience` — **core**, Planned: Provider-neutral resilience policies and pipeline conventions.
- `ReSyShop.BuildingBlocks.Resilience.Http` — **framework**, Planned: HTTP-specific resilience pipeline integration.
- `ReSyShop.BuildingBlocks.Resilience.Messaging` — **framework**, Optional: Message publish/consume retry, dead-letter and timeout conventions.
- `ReSyShop.BuildingBlocks.Resilience.Data` — **framework**, Optional: Database and external data operation resilience integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
