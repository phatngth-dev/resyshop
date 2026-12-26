# BB-019 — Notification Delivery

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/05_Integration/BB-019_NotificationDelivery`


## Purpose

Low-level channel delivery contracts and provider adapters. Notification lifecycle, preferences and template management belong to a module.
## Priority

P2
## Projects

- `ReSyShop.BuildingBlocks.NotificationDelivery.Abstractions` — **contracts**, Planned: Provider-neutral delivery request, recipient, attachment and result contracts.
- `ReSyShop.BuildingBlocks.NotificationDelivery` — **core**, Planned: Channel-neutral delivery normalization, routing and validation.
- `ReSyShop.BuildingBlocks.NotificationDelivery.Email.Smtp` — **provider**, Optional: SMTP email delivery adapter.
- `ReSyShop.BuildingBlocks.NotificationDelivery.Email.Ses` — **provider**, Optional: Amazon SES email delivery adapter.
- `ReSyShop.BuildingBlocks.NotificationDelivery.Sms.Twilio` — **provider**, Optional: Twilio SMS delivery adapter.
- `ReSyShop.BuildingBlocks.NotificationDelivery.Push.Firebase` — **provider**, Optional: Firebase Cloud Messaging push delivery adapter.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
