# ApiHost.AspNetCore

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** framework project
> **Path:** `src/BuildingBlocks/08_Hosting/BB-027_ApiHost/ReSyShop.BuildingBlocks.ApiHost.AspNetCore`

## Capability

**BB-027 — API Host** (P1)

## Purpose

Cross-cutting HTTP API host conventions; module endpoints remain in modules.

## Project layer

`framework`

Included in the full capability scaffold.

## Suggested external dependencies

- Microsoft.AspNetCore.OpenApi
- Asp.Versioning.Http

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

Use PascalCase dot-separated filenames, for example `Api.Host.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
