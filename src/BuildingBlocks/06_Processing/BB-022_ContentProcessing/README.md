# BB-022 — Content Processing

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/06_Processing/BB-022_ContentProcessing`


## Purpose

Content inspection, file validation and transformation adapters.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.ContentProcessing.Abstractions` — **contracts**, Planned: Content inspection, validation, scanning and transformation contracts.
- `ReSyShop.BuildingBlocks.ContentProcessing` — **core**, Planned: Provider-neutral content pipeline composition and validation.
- `ReSyShop.BuildingBlocks.ContentProcessing.ClamAv` — **provider**, Optional: Antivirus scanning integration through ClamAV.
- `ReSyShop.BuildingBlocks.ContentProcessing.ImageSharp` — **provider**, Optional: Image metadata, resize, transform and optimization integration.
- `ReSyShop.BuildingBlocks.ContentProcessing.Pdf` — **provider**, Optional: PDF inspection and transformation adapter.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
