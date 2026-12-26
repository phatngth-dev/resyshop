# TrafficManagement.AspNetCore

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** framework project
> **Path:** `src/BuildingBlocks/07_Operations/BB-028_TrafficManagement/ReSyShop.BuildingBlocks.TrafficManagement.AspNetCore`

## Capability

**BB-028 — Traffic Management** (P2)

## Purpose

ASP.NET Core rate-limit middleware and endpoint policies.

## Project layer

`framework`

Included in the full capability scaffold.

## Suggested external dependencies

- Microsoft.AspNetCore.RateLimiting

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

Use PascalCase dot-separated filenames, for example `Traffic.Management.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
