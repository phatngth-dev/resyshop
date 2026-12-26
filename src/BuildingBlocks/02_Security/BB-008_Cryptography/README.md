# BB-008 — Cryptography

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/02_Security/BB-008_Cryptography`


## Purpose

Cryptographic operations and key-provider contracts; algorithm selection and key custody must remain explicit.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Cryptography.Abstractions` — **contracts**, Planned: Hashing, protection, signing and key-provider contracts.
- `ReSyShop.BuildingBlocks.Cryptography` — **core**, Planned: Provider-neutral cryptographic orchestration and safe algorithm policy.
- `ReSyShop.BuildingBlocks.Cryptography.DataProtection` — **framework**, Planned: ASP.NET Core Data Protection integration and key persistence configuration.
- `ReSyShop.BuildingBlocks.Cryptography.AzureKeyVault` — **provider**, Optional: Azure Key Vault-backed key operations.
- `ReSyShop.BuildingBlocks.Cryptography.AwsKms` — **provider**, Optional: AWS KMS-backed key operations.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
