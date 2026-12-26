# BB-023 — Data Exchange

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/06_Processing/BB-023_DataExchange`


## Purpose

Streaming import/export pipelines and format-specific adapters.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.DataExchange.Abstractions` — **contracts**, Planned: Import/export, schema and record-processing contracts.
- `ReSyShop.BuildingBlocks.DataExchange` — **core**, Planned: Provider-neutral streaming, mapping and validation pipelines.
- `ReSyShop.BuildingBlocks.DataExchange.Csv` — **format**, Optional: CSV reader, writer and converter integration.
- `ReSyShop.BuildingBlocks.DataExchange.Excel` — **format**, Optional: Excel workbook and worksheet import/export integration.
- `ReSyShop.BuildingBlocks.DataExchange.Json` — **format**, Optional: JSON data exchange reader/writer integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
