# BB-030 — Document Generation

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/06_Processing/BB-030_DocumentGeneration`


## Purpose

Document composition contracts and format-specific document generation engines.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.DocumentGeneration.Abstractions` — **contracts**, Planned: Document, page, asset and rendering contracts.
- `ReSyShop.BuildingBlocks.DocumentGeneration` — **core**, Planned: Provider-neutral document composition and rendering pipeline.
- `ReSyShop.BuildingBlocks.DocumentGeneration.OpenXml` — **format**, Optional: Office Open XML document generation.
- `ReSyShop.BuildingBlocks.DocumentGeneration.Pdf` — **format**, Optional: PDF document layout and rendering integration.
- `ReSyShop.BuildingBlocks.DocumentGeneration.Playwright` — **provider**, Optional: HTML/browser-based PDF rendering integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
