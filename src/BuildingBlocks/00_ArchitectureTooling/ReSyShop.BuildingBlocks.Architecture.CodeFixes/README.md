# Architecture.CodeFixes

> **Scaffold status:** Planned — no `.cs` files are generated.
> **Path:** `ReSyShop.BuildingBlocks.Architecture.CodeFixes`

## Purpose

Optional code fixes for diagnostics emitted by architecture analyzers.

## What to implement

- Define analyzer/generator diagnostics and stable IDs.
- Document supported language/framework versions.
- Add unit tests for diagnostics, code fixes or generated output.
- Keep tooling dependencies out of runtime application projects.

## Boundaries

- Do not add unrelated responsibilities to this directory.
- Do not expose provider SDK types through provider-neutral contracts.
- Keep business-specific rules in the owning module.
