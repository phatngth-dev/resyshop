# ReSyShop.Host.Api

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `ReSyShop.Host.Api`

## Purpose

HTTP API composition root. Register modules and cross-cutting integrations; keep use cases and module endpoints inside their modules.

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
