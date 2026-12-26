# BB-016 — HTTP

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-016_Http`


## Purpose

Reusable outbound HTTP client conventions and typed client registration.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Http` — **framework**, Planned: HTTP client factories, handlers, headers, authentication and diagnostics.
- `ReSyShop.BuildingBlocks.Http.Refit` — **framework**, Optional: Optional Refit declarative client integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
