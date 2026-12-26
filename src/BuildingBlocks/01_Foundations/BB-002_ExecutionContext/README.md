# BB-002 — Execution Context

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/01_Foundations/BB-002_ExecutionContext`


## Purpose

Represents the current operation's identity, correlation, tenant and propagation metadata without depending on a host or transport.
## Priority

P0
## Projects

- `ReSyShop.BuildingBlocks.ExecutionContext.Abstractions` — **contracts**, Planned: Stable execution-context contracts and provider-neutral context data.
- `ReSyShop.BuildingBlocks.ExecutionContext` — **core**, Planned: Provider-neutral context storage, scopes, snapshots and context factories.
- `ReSyShop.BuildingBlocks.ExecutionContext.AspNetCore` — **framework**, Planned: Resolve and propagate execution context at ASP.NET Core request boundaries.
- `ReSyShop.BuildingBlocks.ExecutionContext.Messaging` — **framework**, Planned: Map execution context to and from transport-neutral message envelopes.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
