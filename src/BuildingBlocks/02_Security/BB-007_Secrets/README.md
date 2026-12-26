# BB-007 — Secrets

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/02_Security/BB-007_Secrets`


## Purpose

Provider-independent secret retrieval contracts and adapters for external secret stores. General application configuration remains host-owned.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.Secrets.Abstractions` — **contracts**, Planned: Secret references, retrieval contracts and secret metadata.
- `ReSyShop.BuildingBlocks.Secrets.AzureKeyVault` — **provider**, Optional: Azure Key Vault secret retrieval adapter.
- `ReSyShop.BuildingBlocks.Secrets.AwsSecretsManager` — **provider**, Optional: AWS Secrets Manager adapter.
- `ReSyShop.BuildingBlocks.Secrets.Vault` — **provider**, Optional: HashiCorp Vault adapter.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
