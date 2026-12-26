# ReSyShop.Host.Worker

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `ReSyShop.Host.Worker`

## Purpose

Executable background worker host. Compose module handlers and selected scheduler/broker integrations; do not place a generic worker executable inside BuildingBlocks.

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
