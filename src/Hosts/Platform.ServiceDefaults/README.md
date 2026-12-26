# ReSyShop.Host.ServiceDefaults

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `ReSyShop.Host.ServiceDefaults`

## Purpose

Shared service runtime defaults: telemetry registration, health checks, service discovery and HTTP client defaults. Do not put business services or provider-specific domain logic here.

## What to implement

- Define the executable's composition root and startup sequence.
- Bind and validate host-specific configuration at startup.
- Register only selected modules and provider adapters.
- Configure health, telemetry, logging and graceful shutdown.
- Document local development, deployment and operational assumptions.

## Boundaries

- Do not put domain entities, use cases or provider implementations in the executable host.
- Do not make shared ServiceDefaults depend on a business module.
- Keep secrets out of committed configuration.
