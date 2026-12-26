# BB-005 — Security

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/02_Security/BB-005_Security`


## Purpose

Reusable authentication and authorization concepts, permissions and policy evaluation; host integrations remain adapters.
## Priority

P0
## Projects

- `ReSyShop.BuildingBlocks.Security.Abstractions` — **contracts**, Planned: Identity, authentication, authorization and permission contracts.
- `ReSyShop.BuildingBlocks.Security` — **core**, Planned: Provider-neutral permission and policy evaluation.
- `ReSyShop.BuildingBlocks.Security.AspNetCore` — **framework**, Planned: ASP.NET Core authentication and authorization integration.
- `ReSyShop.BuildingBlocks.Security.OpenIdConnect` — **protocol**, Optional: OpenID Connect discovery, token and claim integration; not an identity-server implementation.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
