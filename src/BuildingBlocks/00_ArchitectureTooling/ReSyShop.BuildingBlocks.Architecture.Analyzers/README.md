# Architecture.Analyzers

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `ReSyShop.BuildingBlocks.Architecture.Analyzers`

## Purpose

Roslyn analyzers for dependency direction, project boundaries, naming and security conventions.

## What to implement

- Define analyzer/generator diagnostics and stable IDs.
- Document supported language/framework versions.
- Add unit tests for diagnostics, code fixes or generated output.
- Keep tooling dependencies out of runtime application projects.

## Boundaries

- Do not add unrelated responsibilities to this directory.
- Do not expose provider SDK types through provider-neutral contracts.
- Keep business-specific rules in the owning module.
