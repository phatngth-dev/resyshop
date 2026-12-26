# BB-009 — Feature Management

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/03_PlatformContext/BB-009_FeatureManagement`


## Purpose

Feature evaluation contracts and provider adapters; commercial entitlements and business plans remain module-owned.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.FeatureManagement.Abstractions` — **contracts**, Planned: Feature evaluation, context and metadata contracts.
- `ReSyShop.BuildingBlocks.FeatureManagement.Microsoft` — **provider**, Optional: Microsoft feature-management integration.
- `ReSyShop.BuildingBlocks.FeatureManagement.OpenFeature` — **provider**, Optional: OpenFeature provider integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
