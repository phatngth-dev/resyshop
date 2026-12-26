# BB-020 — Background Processing

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/06_Processing/BB-020_BackgroundProcessing`


## Purpose

Scheduling and execution contracts plus scheduler adapters. Executable worker processes belong under Hosts, not BuildingBlocks.
## Priority

P1
## Projects

- `ReSyShop.BuildingBlocks.BackgroundProcessing.Abstractions` — **contracts**, Planned: Job, schedule, recurrence and execution contracts.
- `ReSyShop.BuildingBlocks.BackgroundProcessing` — **core**, Planned: Provider-neutral job orchestration and lifecycle policies.
- `ReSyShop.BuildingBlocks.BackgroundProcessing.Hangfire` — **provider**, Optional: Hangfire scheduler and job-storage integration.
- `ReSyShop.BuildingBlocks.BackgroundProcessing.Quartz` — **provider**, Optional: Quartz scheduler, job and trigger integration.
- `ReSyShop.BuildingBlocks.BackgroundProcessing.Wolverine` — **framework**, Optional: Wolverine durable local scheduling integration.

## Capability-specific boundaries
- A Worker is an executable host under src/Hosts, not a Building Block project.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
