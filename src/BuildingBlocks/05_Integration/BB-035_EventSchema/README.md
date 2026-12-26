# BB-035 — Event Schema

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-035_EventSchema`


## Purpose

Event schema descriptors, compatibility and serialization-format integration.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.EventSchema.Abstractions` — **contracts**, Planned: Schema, version, compatibility and registry contracts.
- `ReSyShop.BuildingBlocks.EventSchema.JsonSchema` — **format**, Optional: JSON Schema document validation and compatibility integration.
- `ReSyShop.BuildingBlocks.EventSchema.Protobuf` — **format**, Optional: Protocol Buffers schema mapping and validation.
- `ReSyShop.BuildingBlocks.EventSchema.Registry` — **provider**, Optional: Optional external schema-registry client adapter.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
