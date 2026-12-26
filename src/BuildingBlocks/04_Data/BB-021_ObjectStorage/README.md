# BB-021 — Object Storage

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/04_Data/BB-021_ObjectStorage`


## Purpose

Provider-neutral object storage and selected storage-provider adapters.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.ObjectStorage.Abstractions` — **contracts**, Planned: Object operations, bucket, upload, download and metadata contracts.
- `ReSyShop.BuildingBlocks.ObjectStorage.Local` — **provider**, Planned: Filesystem-backed local object storage implementation.
- `ReSyShop.BuildingBlocks.ObjectStorage.S3` — **provider**, Planned: S3-compatible object storage adapter, including compatible self-hosted endpoints.
- `ReSyShop.BuildingBlocks.ObjectStorage.AzureBlob` — **provider**, Optional: Azure Blob Storage adapter.

## Capability-specific boundaries
- RustFS and MinIO should normally use the S3 adapter with endpoint/path-style configuration.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
