# BB-015 — Messaging

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-015_Messaging`


## Purpose

Message contracts, envelopes, dispatch and selected transport integrations. A messaging framework is an adapter, not the neutral core.
## Priority

P0
## Projects

- `ReSyShop.BuildingBlocks.Messaging.Abstractions` — **contracts**, Planned: Provider-independent message, publisher, consumer and routing contracts.
- `ReSyShop.BuildingBlocks.Messaging` — **core**, Planned: Provider-neutral envelopes, dispatch, routing, correlation and delivery policies.
- `ReSyShop.BuildingBlocks.Messaging.Outbox.EFCore` — **framework**, Planned: Transactional outbox persistence and dispatch coordination.
- `ReSyShop.BuildingBlocks.Messaging.Inbox.EFCore` — **framework**, Planned: Inbox persistence and consumer deduplication.
- `ReSyShop.BuildingBlocks.Messaging.Wolverine` — **framework**, Optional: Wolverine messaging-framework adapter.
- `ReSyShop.BuildingBlocks.Messaging.Wolverine.RabbitMq` — **provider**, Optional: RabbitMQ transport configuration through Wolverine.
- `ReSyShop.BuildingBlocks.Messaging.RabbitMq` — **provider**, Optional: Direct RabbitMQ.Client transport adapter, when not using Wolverine for the same path.
- `ReSyShop.BuildingBlocks.Messaging.AzureServiceBus` — **provider**, Optional: Azure Service Bus transport adapter.
- `ReSyShop.BuildingBlocks.Messaging.Kafka` — **provider**, Optional: Kafka producer and consumer transport adapter.

## Capability-specific boundaries
- Choose one messaging runtime/transport path for each deployed application.
- Do not make the neutral Messaging project depend on Wolverine, MassTransit or broker SDKs.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
