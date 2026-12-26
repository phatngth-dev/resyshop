# ContentProcessing.ImageSharp

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** provider project
> **Path:** `src/BuildingBlocks/06_Processing/BB-022_ContentProcessing/ReSyShop.BuildingBlocks.ContentProcessing.ImageSharp`

## Capability

**BB-022 — Content Processing** (P2)

## Purpose

Image metadata, resize, transform and optimization integration.

## Project layer

`provider`

Optional candidate — create/retain only when a real consumer requires it.

## Suggested external dependencies

- SixLabors.ImageSharp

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

Use PascalCase dot-separated filenames, for example `Content.Processing.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
