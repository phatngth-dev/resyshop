# Auditing.Messaging

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** framework project
> **Path:** `src/BuildingBlocks/07_Operations/BB-026_Auditing/ReSyShop.BuildingBlocks.Auditing.Messaging`

## Capability

**BB-026 — Auditing** (P2)

## Purpose

Publish and consume audit records through messaging contracts.

## Project layer

`framework`

Optional candidate — create/retain only when a real consumer requires it.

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

Use PascalCase dot-separated filenames, for example `Auditing.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
