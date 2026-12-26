# BB-029 — Template Rendering

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/06_Processing/BB-029_TemplateRendering`


## Purpose

Template rendering contracts and isolated template-engine integrations. Template authoring and governance remain module/product concerns.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.TemplateRendering.Abstractions` — **contracts**, Planned: Template, render context, variables and render-result contracts.
- `ReSyShop.BuildingBlocks.TemplateRendering` — **core**, Planned: Provider-neutral compilation, context preparation and safe rendering orchestration.
- `ReSyShop.BuildingBlocks.TemplateRendering.Scriban` — **provider**, Optional: Scriban template engine adapter.
- `ReSyShop.BuildingBlocks.TemplateRendering.Fluid` — **provider**, Optional: Fluid/Liquid-compatible template engine adapter.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
