# BB-034 — Workflow

> **Scaffold status:** Planned structure — no implementation source files have been generated.
> **Directory type:** Building Block capability
> **Path:** `src/BuildingBlocks/06_Processing/BB-034_Workflow`


## Purpose

Long-running workflow definitions and engine adapters; business process definitions belong to modules.
## Priority

P3
## Projects

- `ReSyShop.BuildingBlocks.Workflow.Abstractions` — **contracts**, Planned: Workflow, activity, state, signal and instance contracts.
- `ReSyShop.BuildingBlocks.Workflow` — **core**, Planned: Provider-neutral workflow orchestration, state transitions and recovery policies.
- `ReSyShop.BuildingBlocks.Workflow.Temporal` — **provider**, Optional: Temporal durable workflow and activity integration.
- `ReSyShop.BuildingBlocks.Workflow.Stateless` — **provider**, Optional: In-process state machine integration using Stateless.

## Capability-specific boundaries
- No additional items are defined yet.

## General rules
- Create projects only for genuine dependency, framework, provider, package or test boundaries.
- Keep contracts provider-neutral and stable.
- Keep host composition and module business rules outside this capability.
- Do not add every optional provider to a production host; select the provider actually deployed.
- Use README files as implementation specifications; no source placeholders are generated.
