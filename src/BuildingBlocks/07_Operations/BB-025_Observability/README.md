# BB-025 — Observability

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/07_Operations/BB-025_Observability`


## Purpose

Reusable diagnostics conventions and OpenTelemetry instrumentation. Aspire host defaults remain separate.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Observability` — **core**, Planned: Provider-neutral diagnostic names, correlation, enrichment and redaction conventions.
- `ReSyShop.BuildingBlocks.Observability.OpenTelemetry` — **framework**, Optional: OpenTelemetry tracing, metrics, logs, resource and exporter integration.
- `ReSyShop.BuildingBlocks.Observability.AspNetCore` — **framework**, Optional: ASP.NET Core request instrumentation and enrichment.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
