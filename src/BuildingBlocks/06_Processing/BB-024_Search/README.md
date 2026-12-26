# BB-024 — Search

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/06_Processing/BB-024_Search`


## Purpose

Search contracts and engine-specific indexing and querying adapters.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.Search.Abstractions` — **contracts**, Planned: Search query, index, filter and result contracts.
- `ReSyShop.BuildingBlocks.Search` — **core**, Planned: Provider-neutral query composition, mapping and indexing orchestration.
- `ReSyShop.BuildingBlocks.Search.PostgreSql` — **provider**, Optional: PostgreSQL full-text search integration.
- `ReSyShop.BuildingBlocks.Search.OpenSearch` — **provider**, Optional: OpenSearch client, index and query integration.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
