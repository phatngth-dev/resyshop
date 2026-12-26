# BB-038 — Privacy

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/07_Operations/BB-038_Privacy`


## Purpose

Technical privacy primitives such as classification, masking, redaction and retention; legal/business policy remains module-owned.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Privacy.Abstractions` — **contracts**, Planned: Privacy classification, redaction, subject-rights and retention contracts.
- `ReSyShop.BuildingBlocks.Privacy` — **core**, Planned: Provider-neutral data classification, masking and minimization mechanisms.
- `ReSyShop.BuildingBlocks.Privacy.Logging` — **framework**, Optional: Sensitive-data redaction in logging pipelines.
- `ReSyShop.BuildingBlocks.Privacy.EntityFrameworkCore` — **framework**, Optional: Privacy classification and data handling integration for EF Core.
- `ReSyShop.BuildingBlocks.Privacy.ObjectStorage` — **framework**, Optional: Privacy retention and deletion integration for object storage.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
