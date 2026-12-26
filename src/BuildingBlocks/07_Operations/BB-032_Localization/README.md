# BB-032 — Localization

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/07_Operations/BB-032_Localization`


## Purpose

Culture resolution and localization conventions; translation content and language lifecycle remain module/product-owned.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Localization.Abstractions` — **contracts**, Planned: Culture, resource and localization provider contracts.
- `ReSyShop.BuildingBlocks.Localization` — **core**, Planned: Provider-neutral culture resolution, formatting and fallback policies.
- `ReSyShop.BuildingBlocks.Localization.Resx` — **provider**, Optional: RESX resource provider integration.
- `ReSyShop.BuildingBlocks.Localization.AspNetCore` — **framework**, Optional: HTTP culture selection, routing and request localization integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
