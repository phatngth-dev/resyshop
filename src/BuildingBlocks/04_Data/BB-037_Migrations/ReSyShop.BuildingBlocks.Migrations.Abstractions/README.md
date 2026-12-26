# Migrations.Abstractions

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** contracts project
> **Path:** `src/BuildingBlocks/04_Data/BB-037_Migrations/ReSyShop.BuildingBlocks.Migrations.Abstractions`

## Capability

**BB-037 — Migrations** (P2)

## Purpose

Migration runner, descriptor and execution-result contracts.

## Project layer

`contracts`

Included in the full capability scaffold.

## Suggested external dependencies

- No external package is preselected. Add dependencies only when implementing a concrete feature.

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

Use PascalCase dot-separated filenames, for example `Migrations.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
