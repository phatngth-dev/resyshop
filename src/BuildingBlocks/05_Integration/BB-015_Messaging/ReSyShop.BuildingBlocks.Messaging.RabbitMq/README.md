# Messaging.RabbitMq

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** provider project
> **Path:** `src/BuildingBlocks/05_Integration/BB-015_Messaging/ReSyShop.BuildingBlocks.Messaging.RabbitMq`

## Capability

**BB-015 — Messaging** (P0)

## Purpose

Direct RabbitMQ.Client transport adapter, when not using Wolverine for the same path.

## Project layer

`provider`

Optional candidate — create/retain only when a real consumer requires it.

## Suggested external dependencies

- RabbitMQ.Client

## Project references

- See the capability README for the allowed dependency direction.

## Implementation checklist

- Define the public surface (or keep all types internal when no public API is needed).
- Add typed options and validation only when configuration exists; fail fast for invalid required settings.
- Add focused dependency-injection registration with clear service lifetimes.
- Map provider/framework errors to stable platform errors without leaking vendor DTOs.
- Add diagnostics and health checks only where they provide actionable operational value.
- Add unit, integration and provider-conformance tests as appropriate.
- Document compatibility, cancellation, concurrency, security and lifecycle guarantees.

## Naming convention

Use PascalCase dot-separated filenames, for example `Messaging.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
