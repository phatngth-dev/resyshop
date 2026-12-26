# BB-004 — Serialization

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/01_Foundations/BB-004_Serialization`


## Purpose

Format-neutral serialization contracts with independently selectable wire-format implementations.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Serialization.Abstractions` — **contracts**, Planned: Serializer contracts, format identifiers and serializer metadata.
- `ReSyShop.BuildingBlocks.Serialization.Json` — **format**, Planned: System.Text.Json serialization, converters, options and dependency registration.
- `ReSyShop.BuildingBlocks.Serialization.MessagePack` — **format**, Optional: Optional MessagePack formatter and resolver integration.
- `ReSyShop.BuildingBlocks.Serialization.Protobuf` — **format**, Optional: Optional Protocol Buffers serialization and mapping integration.
- `ReSyShop.BuildingBlocks.Serialization.Newtonsoft` — **format**, Optional: Optional Newtonsoft.Json compatibility adapter.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
