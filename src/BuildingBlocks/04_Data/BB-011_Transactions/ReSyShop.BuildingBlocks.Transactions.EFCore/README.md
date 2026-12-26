# Transactions.EFCore

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** framework project
> **Path:** `src/BuildingBlocks/04_Data/BB-011_Transactions/ReSyShop.BuildingBlocks.Transactions.EFCore`

## Capability

**BB-011 — Transactions** (P1)

## Purpose

EF Core transaction and SaveChanges integration.

## Project layer

`framework`

Included in the full capability scaffold.

## Suggested external dependencies

- Microsoft.EntityFrameworkCore.Relational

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

Use PascalCase dot-separated filenames, for example `Transactions.Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.
