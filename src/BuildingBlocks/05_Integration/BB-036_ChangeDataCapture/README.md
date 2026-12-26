# BB-036 — Change Data Capture

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-036_ChangeDataCapture`


## Purpose

CDC event contracts and adapters for database change streams; broker/deployment configuration may live outside .NET code.
## Priority

P3
## Projects

- `ReSyShop.BuildingBlocks.ChangeDataCapture.Abstractions` — **contracts**, Planned: CDC event, checkpoint and connector contracts.
- `ReSyShop.BuildingBlocks.ChangeDataCapture.Debezium` — **provider**, Optional: Debezium event consumption, mapping and recovery.
- `ReSyShop.BuildingBlocks.ChangeDataCapture.PostgreSql` — **provider**, Optional: PostgreSQL-specific CDC configuration and event mapping.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
