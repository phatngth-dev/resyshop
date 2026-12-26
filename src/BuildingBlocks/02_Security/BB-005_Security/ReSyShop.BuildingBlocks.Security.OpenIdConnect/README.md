# Security.OpenIdConnect

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** protocol project
> **Path:** `src/BuildingBlocks/02_Security/BB-005_Security/ReSyShop.BuildingBlocks.Security.OpenIdConnect`

## Capability

**BB-005 — Security** (P0)

## Purpose

OpenID Connect discovery, token and claim integration; not an identity-server implementation.

## Project layer

`protocol`

Optional candidate — create/retain only when a real consumer requires it.

## Suggested external dependencies

- Microsoft.AspNetCore.Authentication.OpenIdConnect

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

Use PascalCase dot-separated filenames, for example `Security.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
