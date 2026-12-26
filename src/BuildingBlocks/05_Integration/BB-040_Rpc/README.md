# BB-040 — RPC

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-040_Rpc`


## Purpose

RPC contracts and gRPC client/server framework integrations.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Rpc.Abstractions` — **contracts**, Planned: RPC metadata, errors and provider-neutral client/service contracts.
- `ReSyShop.BuildingBlocks.Rpc.Grpc` — **protocol**, Optional: Shared gRPC client primitives, channels and protocol conventions.
- `ReSyShop.BuildingBlocks.Rpc.Grpc.AspNetCore` — **framework**, Optional: gRPC server hosting and ASP.NET Core integration.
- `ReSyShop.BuildingBlocks.Rpc.Grpc.Client` — **framework**, Optional: Typed gRPC client channels and interceptors.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
