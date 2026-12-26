#!/usr/bin/env python3
"""Scaffold the ReSyShop Building Blocks architecture with README-first folders.

This generator creates:
- The full BB-001..BB-040 capability catalog (BB-039 remains test-only).
- Project layers and implementation folders for each capability.
- README.md in every generated directory, including folders and project roots.
- Optional architecture tooling, Hosts, a reference Samples module, and test folders.
- Minimal SDK-style .csproj files and a ReSyShop.slnx solution.

It deliberately creates NO .cs source files. Each README documents what belongs
in that folder, what should be implemented, and what must stay outside its
architectural boundary.

Python: 3.10+
Example:
    python3 scaffold_reshop_docs.py --profile full --dry-run
    python3 scaffold_reshop_docs.py --profile full

Existing files are preserved by default. Use explicit overwrite switches when
updating generated documentation or project/configuration files.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import textwrap
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

GENERATOR = "scaffold_reshop_docs.py"
DEFAULT_TFM = "net11.0"
DEFAULT_SOLUTION = "ReSyShop.slnx"
PROJECT_PREFIX = "ReSyShop.BuildingBlocks"


@dataclass(frozen=True)
class ProjectSpec:
    name: str
    layer: str
    purpose: str
    folders: tuple[str, ...] = ()
    optional: bool = False
    package_candidates: tuple[str, ...] = ()
    references: tuple[str, ...] = ()  # project names, resolved after catalog creation
    sdk: str = "Microsoft.NET.Sdk"
    properties: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class CapabilitySpec:
    id: str
    family: str
    folder: str
    name: str
    priority: str
    purpose: str
    projects: tuple[ProjectSpec, ...]
    essential: bool = False
    notes: tuple[str, ...] = ()


def P(
    name: str,
    layer: str,
    purpose: str,
    folders: str = "",
    *,
    optional: bool = False,
    packages: str = "",
    refs: tuple[str, ...] = (),
) -> ProjectSpec:
    paths = tuple(x.strip("/") for x in folders.split(";") if x.strip())
    pkgs = tuple(x.strip() for x in packages.split(",") if x.strip())
    return ProjectSpec(name, layer, purpose, paths, optional, pkgs, refs)


CAPABILITIES: tuple[CapabilitySpec, ...] = (
    CapabilitySpec("BB-001", "01_Foundations", "BB-001_Primitives", "Primitives", "P0",
        "Small, stable, provider-neutral primitives shared across modules and technical capabilities.",
        (P("Primitives", "primitives", "Fundamental reusable types; not a shared business-domain model.",
           "Results;Errors;Guards;Identifiers;ValueObjects;Pagination;Time;Collections;Numerics;Diagnostics"),), True,
        ("Keep domain-specific value objects in their owning module.",)),
    CapabilitySpec("BB-002", "01_Foundations", "BB-002_ExecutionContext", "Execution Context", "P0",
        "Represents the current operation's identity, correlation, tenant and propagation metadata without depending on a host or transport.",
        (P("ExecutionContext.Abstractions", "contracts", "Stable execution-context contracts and provider-neutral context data.", "Contracts;Models;Propagation;Errors;Options"),
         P("ExecutionContext", "core", "Provider-neutral context storage, scopes, snapshots and context factories.", "Context;Accessors;Scopes;Snapshots;Factories;Resolution;DependencyInjection"),
         P("ExecutionContext.AspNetCore", "framework", "Resolve and propagate execution context at ASP.NET Core request boundaries.", "Middleware;Http;Headers;Propagation;Diagnostics;DependencyInjection", packages="Microsoft.AspNetCore.Http.Abstractions"),
         P("ExecutionContext.Messaging", "framework", "Map execution context to and from transport-neutral message envelopes.", "Envelopes;Propagation;Mapping;Diagnostics;DependencyInjection")), True),
    CapabilitySpec("BB-003", "01_Foundations", "BB-003_Validation", "Validation", "P0",
        "Reusable validation contracts and execution; adapters integrate concrete validation libraries and HTTP response conventions.",
        (P("Validation.Abstractions", "contracts", "Validation contracts, result models and stable validation errors.", "Contracts;Models;Errors;Metadata"),
         P("Validation", "core", "Provider-neutral validation execution and composition.", "Execution;Pipelines;Composition;Results;DependencyInjection"),
         P("Validation.FluentValidation", "framework", "Adapter between the platform validation contracts and FluentValidation.", "Adapters;Mapping;Extensions;DependencyInjection", packages="FluentValidation"),
         P("Validation.AspNetCore", "framework", "Translate validation failures into consistent ASP.NET Core endpoint and Problem Details behavior.", "EndpointFilters;Filters;ProblemDetails;Mapping;DependencyInjection", packages="Microsoft.AspNetCore.Http.Abstractions")), True),
    CapabilitySpec("BB-004", "01_Foundations", "BB-004_Serialization", "Serialization", "P1",
        "Format-neutral serialization contracts with independently selectable wire-format implementations.",
        (P("Serialization.Abstractions", "contracts", "Serializer contracts, format identifiers and serializer metadata.", "Contracts;Models;Formats;Metadata;Options"),
         P("Serialization.Json", "format", "System.Text.Json serialization, converters, options and dependency registration.", "Serializers;Deserializers;Converters;Resolvers;Options;Diagnostics;DependencyInjection", packages="System.Text.Json"),
         P("Serialization.MessagePack", "format", "Optional MessagePack formatter and resolver integration.", "Serializers;Resolvers;Formatters;DependencyInjection", optional=True, packages="MessagePack"),
         P("Serialization.Protobuf", "format", "Optional Protocol Buffers serialization and mapping integration.", "Serializers;Deserializers;Mapping;DependencyInjection", optional=True, packages="Google.Protobuf"),
         P("Serialization.Newtonsoft", "format", "Optional Newtonsoft.Json compatibility adapter.", "Converters;ContractResolvers;DependencyInjection", optional=True, packages="Newtonsoft.Json")), False),

    CapabilitySpec("BB-005", "02_Security", "BB-005_Security", "Security", "P0",
        "Reusable authentication and authorization concepts, permissions and policy evaluation; host integrations remain adapters.",
        (P("Security.Abstractions", "contracts", "Identity, authentication, authorization and permission contracts.", "Authentication/Contracts;Authentication/Models;Authorization/Contracts;Authorization/Models;Authorization/Requirements;Identity;Permissions;Claims;Policies;Errors"),
         P("Security", "core", "Provider-neutral permission and policy evaluation.", "Authorization;PermissionEvaluation;PolicyEvaluation;Claims;Identity;Context;DependencyInjection"),
         P("Security.AspNetCore", "framework", "ASP.NET Core authentication and authorization integration.", "Authentication;Authorization;Handlers;Requirements;Policies;Filters;Middleware;DependencyInjection", packages="Microsoft.AspNetCore.Authentication.JwtBearer"),
         P("Security.OpenIdConnect", "protocol", "OpenID Connect discovery, token and claim integration; not an identity-server implementation.", "Validation;Claims;Discovery;Tokens;DependencyInjection", optional=True, packages="Microsoft.AspNetCore.Authentication.OpenIdConnect")), True),
    CapabilitySpec("BB-007", "02_Security", "BB-007_Secrets", "Secrets", "P1",
        "Provider-independent secret retrieval contracts and adapters for external secret stores. General application configuration remains host-owned.",
        (P("Secrets.Abstractions", "contracts", "Secret references, retrieval contracts and secret metadata.", "Contracts;Models;References;Errors;Options"),
         P("Secrets.AzureKeyVault", "provider", "Azure Key Vault secret retrieval adapter.", "Clients;Mapping;Options;Caching;DependencyInjection", optional=True, packages="Azure.Security.KeyVault.Secrets"),
         P("Secrets.AwsSecretsManager", "provider", "AWS Secrets Manager adapter.", "Clients;Mapping;Options;Caching;DependencyInjection", optional=True, packages="AWSSDK.SecretsManager"),
         P("Secrets.Vault", "provider", "HashiCorp Vault adapter.", "Clients;Authentication;Mapping;Options;DependencyInjection", optional=True)), True),
    CapabilitySpec("BB-008", "02_Security", "BB-008_Cryptography", "Cryptography", "P1",
        "Cryptographic operations and key-provider contracts; algorithm selection and key custody must remain explicit.",
        (P("Cryptography.Abstractions", "contracts", "Hashing, protection, signing and key-provider contracts.", "Contracts;Models;Algorithms;Options;Errors"),
         P("Cryptography", "core", "Provider-neutral cryptographic orchestration and safe algorithm policy.", "Hashing;Encryption;Signing;Verification;KeyManagement;Encoding;DependencyInjection"),
         P("Cryptography.DataProtection", "framework", "ASP.NET Core Data Protection integration and key persistence configuration.", "Protectors;KeyManagement;Persistence;DependencyInjection", packages="Microsoft.AspNetCore.DataProtection"),
         P("Cryptography.AzureKeyVault", "provider", "Azure Key Vault-backed key operations.", "Keys;Encryption;Signing;DependencyInjection", optional=True),
         P("Cryptography.AwsKms", "provider", "AWS KMS-backed key operations.", "Keys;Encryption;Signing;DependencyInjection", optional=True, packages="AWSSDK.KeyManagementService")), True),

    CapabilitySpec("BB-006", "03_PlatformContext", "BB-006_Tenancy", "Tenancy", "P1",
        "Tenant identity, resolution and isolation mechanisms; tenant business lifecycle remains a module concern.",
        (P("Tenancy.Abstractions", "contracts", "Tenant identity, context, resolution and isolation contracts.", "Contracts;Models;Identifiers;Isolation;Options;Errors"),
         P("Tenancy", "core", "Provider-neutral tenant resolution, context and policy orchestration.", "Resolution;Context;Isolation;Validation;Policies;DependencyInjection"),
         P("Tenancy.AspNetCore", "framework", "Resolve tenant context from HTTP request boundaries.", "Middleware;Resolution;Headers;Claims;Filters;DependencyInjection", packages="Microsoft.AspNetCore.Http.Abstractions"),
         P("Tenancy.EntityFrameworkCore", "framework", "EF Core tenant query filters, model conventions and connection selection hooks.", "Interceptors;QueryFilters;ModelConventions;Connections;DependencyInjection", packages="Microsoft.EntityFrameworkCore"),
         P("Tenancy.Messaging", "framework", "Propagate tenant context across message boundaries.", "Propagation;Envelopes;Consumers;DependencyInjection")), True),
    CapabilitySpec("BB-009", "03_PlatformContext", "BB-009_FeatureManagement", "Feature Management", "P2",
        "Feature evaluation contracts and provider adapters; commercial entitlements and business plans remain module-owned.",
        (P("FeatureManagement.Abstractions", "contracts", "Feature evaluation, context and metadata contracts.", "Contracts;Models;Evaluation;Context;Options"),
         P("FeatureManagement.Microsoft", "provider", "Microsoft feature-management integration.", "Providers;Filters;Evaluation;DependencyInjection", optional=True, packages="Microsoft.FeatureManagement"),
         P("FeatureManagement.OpenFeature", "provider", "OpenFeature provider integration.", "Providers;Evaluation;Context;DependencyInjection", optional=True, packages="OpenFeature"))),

    CapabilitySpec("BB-010", "04_Data", "BB-010_Persistence", "Persistence", "P0",
        "Reusable persistence conventions and provider integrations; individual modules own their DbContexts, entities, mappings and migrations.",
        (P("Persistence.Abstractions", "contracts", "Optional shared persistence contracts only where real cross-module reuse exists.", "Contracts;Models;Diagnostics;Options", optional=True),
         P("Persistence.EFCore", "framework", "Reusable EF Core conventions, interceptors, configuration and diagnostics.", "Context;Conventions;Configurations;Interceptors;ValueConversions;QueryFilters;Execution;Diagnostics;HealthChecks;DependencyInjection;Internal", packages="Microsoft.EntityFrameworkCore"),
         P("Persistence.PostgreSql", "provider", "PostgreSQL-specific EF Core provider configuration and mappings.", "Configuration;TypeMappings;Conventions;Interceptors;Diagnostics;Migrations;HealthChecks;DependencyInjection", optional=True, packages="Npgsql.EntityFrameworkCore.PostgreSQL"),
         P("Persistence.SqlServer", "provider", "SQL Server-specific EF Core provider configuration and mappings.", "Configuration;TypeMappings;Conventions;Interceptors;Diagnostics;Migrations;HealthChecks;DependencyInjection", optional=True, packages="Microsoft.EntityFrameworkCore.SqlServer"),
         P("Persistence.Dapper", "framework", "Dapper connection, command, query and type-handler integration.", "Connections;Commands;Querying;Mapping;TypeHandlers;Transactions;Diagnostics;DependencyInjection", optional=True, packages="Dapper")), True,
        ("Do not introduce a generic repository merely to unify EF Core and Dapper.", "Each module should own its DbContext and persistence model.")),
    CapabilitySpec("BB-011", "04_Data", "BB-011_Transactions", "Transactions", "P1",
        "Transaction execution contracts and framework-specific unit-of-work integration.",
        (P("Transactions.Abstractions", "contracts", "Transaction boundary, execution and result contracts.", "Contracts;Models;Options;Errors"),
         P("Transactions", "core", "Provider-neutral transaction coordination and execution policies.", "Coordination;Execution;Policies;DependencyInjection"),
         P("Transactions.EFCore", "framework", "EF Core transaction and SaveChanges integration.", "Execution;Interceptors;Transactions;SaveChanges;DependencyInjection", packages="Microsoft.EntityFrameworkCore.Relational")), True),
    CapabilitySpec("BB-012", "04_Data", "BB-012_Caching", "Caching", "P0",
        "Cache contracts, memory/Redis implementations and optional hybrid caching.",
        (P("Caching.Abstractions", "contracts", "Cache store, invalidation, key and entry contracts.", "Contracts;Models;Keys;Policies;Options;Errors"),
         P("Caching.Memory", "provider", "In-process memory cache implementation.", "Stores;Keys;Expiration;Policies;DependencyInjection", packages="Microsoft.Extensions.Caching.Memory"),
         P("Caching.Redis", "provider", "Distributed Redis cache implementation and invalidation mechanisms.", "Connections;Stores;Serialization;Keys;Expiration;PubSub;HealthChecks;Diagnostics;DependencyInjection", packages="Microsoft.Extensions.Caching.StackExchangeRedis, StackExchange.Redis"),
         P("Caching.Hybrid", "provider", "Optional two-level local/distributed cache composition.", "Stores;Invalidation;Synchronization;Policies;DependencyInjection", optional=True, packages="Microsoft.Extensions.Caching.Hybrid")), True),
    CapabilitySpec("BB-013", "04_Data", "BB-013_Idempotency", "Idempotency", "P1",
        "Idempotent execution, request fingerprinting and durable result storage adapters.",
        (P("Idempotency.Abstractions", "contracts", "Idempotency keys, execution requests and stored-result contracts.", "Contracts;Models;Keys;Options;Errors"),
         P("Idempotency", "core", "Provider-neutral idempotency execution and fingerprinting policies.", "Execution;Fingerprinting;Policies;Results;DependencyInjection"),
         P("Idempotency.EntityFrameworkCore", "framework", "Durable idempotency storage using EF Core.", "Entities;Configurations;Stores;Interceptors;Transactions;DependencyInjection", packages="Microsoft.EntityFrameworkCore"),
         P("Idempotency.Redis", "provider", "Redis-backed idempotency storage and atomic operations.", "Stores;Scripts;Locks;Expiration;DependencyInjection", optional=True, packages="StackExchange.Redis"),
         P("Idempotency.AspNetCore", "framework", "HTTP idempotency key extraction and response replay integration.", "Middleware;Filters;Headers;Results;DependencyInjection", packages="Microsoft.AspNetCore.Http.Abstractions")), True),
    CapabilitySpec("BB-014", "04_Data", "BB-014_Coordination", "Coordination", "P2",
        "Distributed locks, leases and semaphores used to coordinate independent processes.",
        (P("Coordination.Abstractions", "contracts", "Distributed lock, lease and semaphore contracts.", "Contracts;Locks;Leases;Semaphores;Models;Options;Errors"),
         P("Coordination.PostgreSql", "provider", "PostgreSQL advisory locks and lease mechanisms.", "Locks;AdvisoryLocks;Leases;DependencyInjection", optional=True, packages="Npgsql"),
         P("Coordination.SqlServer", "provider", "SQL Server application locks and lease mechanisms.", "Locks;Leases;DependencyInjection", optional=True, packages="Microsoft.Data.SqlClient"),
         P("Coordination.Redis", "provider", "Redis-backed locks, leases and atomic coordination scripts.", "Locks;Leases;Expiration;Scripts;DependencyInjection", optional=True, packages="StackExchange.Redis"))),
    CapabilitySpec("BB-033", "04_Data", "BB-033_DataLifecycle", "Data Lifecycle", "P2",
        "Reusable retention, archival, classification and deletion mechanisms; regulatory workflows remain module-owned.",
        (P("DataLifecycle.Abstractions", "contracts", "Data lifecycle operations, retention and archival contracts.", "Contracts;Models;Retention;Archiving;Deletion;Options"),
         P("DataLifecycle", "core", "Provider-neutral lifecycle policy evaluation and orchestration.", "Retention;Archiving;Classification;Deletion;Policies;DependencyInjection"),
         P("DataLifecycle.EntityFrameworkCore", "framework", "Database-backed data retention, archival and deletion adapters.", "Configurations;Queries;Deletion;Archiving;DependencyInjection", optional=True, packages="Microsoft.EntityFrameworkCore"),
         P("DataLifecycle.ObjectStorage", "framework", "Object-storage retention, archival and deletion integration.", "Retention;Archiving;Deletion;DependencyInjection", optional=True))),
    CapabilitySpec("BB-037", "04_Data", "BB-037_Migrations", "Migrations", "P2",
        "Migration discovery, execution, history and coordination; schema ownership remains with modules.",
        (P("Migrations.Abstractions", "contracts", "Migration runner, descriptor and execution-result contracts.", "Contracts;Models;Execution;Errors"),
         P("Migrations.EFCore", "framework", "EF Core migration discovery and execution integration.", "Discovery;Execution;History;Locking;Diagnostics;DependencyInjection", packages="Microsoft.EntityFrameworkCore.Relational"),
         P("Migrations.DbUp", "provider", "Optional DbUp script execution and journaling integration.", "Discovery;Execution;Journaling;Scripting;DependencyInjection", optional=True, packages="DbUp"))),

    CapabilitySpec("BB-015", "05_Integration", "BB-015_Messaging", "Messaging", "P0",
        "Message contracts, envelopes, dispatch and selected transport integrations. A messaging framework is an adapter, not the neutral core.",
        (P("Messaging.Abstractions", "contracts", "Provider-independent message, publisher, consumer and routing contracts.", "Contracts;Models;Headers;Delivery;Consumers;Publishing;Subscriptions;Errors;Options"),
         P("Messaging", "core", "Provider-neutral envelopes, dispatch, routing, correlation and delivery policies.", "Envelopes;Dispatching;Routing;Serialization;Headers;Correlation;Delivery;Policies;Diagnostics;DependencyInjection"),
         P("Messaging.Outbox.EFCore", "framework", "Transactional outbox persistence and dispatch coordination.", "Entities;Configurations;Stores;Dispatching;Cleanup;Interceptors;Diagnostics;DependencyInjection", packages="Microsoft.EntityFrameworkCore"),
         P("Messaging.Inbox.EFCore", "framework", "Inbox persistence and consumer deduplication.", "Entities;Configurations;Deduplication;Stores;Processing;Cleanup;DependencyInjection", packages="Microsoft.EntityFrameworkCore"),
         P("Messaging.Wolverine", "framework", "Wolverine messaging-framework adapter.", "Publishers;Consumers;Middleware;Transports;Diagnostics;DependencyInjection", optional=True, packages="WolverineFx"),
         P("Messaging.Wolverine.RabbitMq", "provider", "RabbitMQ transport configuration through Wolverine.", "Configuration;Transports;DependencyInjection", optional=True, packages="WolverineFx.RabbitMQ", refs=("Messaging.Wolverine",)),
         P("Messaging.RabbitMq", "provider", "Direct RabbitMQ.Client transport adapter, when not using Wolverine for the same path.", "Connections;Exchanges;Queues;Publishing;Consumers;Topology;Serialization;DependencyInjection", optional=True, packages="RabbitMQ.Client"),
         P("Messaging.AzureServiceBus", "provider", "Azure Service Bus transport adapter.", "Clients;Queues;Topics;Publishing;Consumers;Sessions;DependencyInjection", optional=True, packages="Azure.Messaging.ServiceBus"),
         P("Messaging.Kafka", "provider", "Kafka producer and consumer transport adapter.", "Producers;Consumers;Topics;Partitions;Offsets;Serialization;DependencyInjection", optional=True, packages="Confluent.Kafka")), True,
        ("Choose one messaging runtime/transport path for each deployed application.", "Do not make the neutral Messaging project depend on Wolverine, MassTransit or broker SDKs.")),
    CapabilitySpec("BB-016", "05_Integration", "BB-016_Http", "HTTP", "P1",
        "Reusable outbound HTTP client conventions and typed client registration.",
        (P("Http", "framework", "HTTP client factories, handlers, headers, authentication and diagnostics.", "Clients;Factories;Handlers;Headers;Authentication;Serialization;Mapping;Diagnostics;Configuration;DependencyInjection", packages="Microsoft.Extensions.Http"),
         P("Http.Refit", "framework", "Optional Refit declarative client integration.", "Clients;Registration;Mapping;DependencyInjection", optional=True, packages="Refit")), True),
    CapabilitySpec("BB-017", "07_Operations", "BB-017_Resilience", "Resilience", "P1",
        "Reusable resilience pipelines for outbound HTTP, messaging and data operations.",
        (P("Resilience", "core", "Provider-neutral resilience policies and pipeline conventions.", "Pipelines;Strategies;Retry;CircuitBreakers;Timeouts;Bulkheads;RateLimiting;Hedging;Fallback;Telemetry;DependencyInjection", packages="Microsoft.Extensions.Resilience"),
         P("Resilience.Http", "framework", "HTTP-specific resilience pipeline integration.", "Handlers;Pipelines;Policies;Timeouts;DependencyInjection", packages="Microsoft.Extensions.Http.Resilience"),
         P("Resilience.Messaging", "framework", "Message publish/consume retry, dead-letter and timeout conventions.", "Publishing;Consumption;Retry;DeadLetter;DependencyInjection", optional=True),
         P("Resilience.Data", "framework", "Database and external data operation resilience integration.", "Execution;Connectivity;Timeouts;DependencyInjection", optional=True))),
    CapabilitySpec("BB-018", "05_Integration", "BB-018_Webhooks", "Webhooks", "P2",
        "Webhook signing, verification and delivery mechanisms; subscription lifecycle and business configuration remain module-owned.",
        (P("Webhooks.Abstractions", "contracts", "Webhook payload, signature and delivery contracts.", "Contracts;Models;Events;Signing;Delivery;Options"),
         P("Webhooks", "core", "Provider-neutral signature validation and delivery orchestration.", "Signing;Verification;Delivery;Retry;Scheduling;Payloads;DependencyInjection"),
         P("Webhooks.AspNetCore", "framework", "HTTP endpoints and request validation for webhook ingestion.", "Endpoints;Middleware;Filters;Verification;Binding;DependencyInjection", optional=True, packages="Microsoft.AspNetCore.Http.Abstractions"))),
    CapabilitySpec("BB-019", "05_Integration", "BB-019_NotificationDelivery", "Notification Delivery", "P2",
        "Low-level channel delivery contracts and provider adapters. Notification lifecycle, preferences and template management belong to a module.",
        (P("NotificationDelivery.Abstractions", "contracts", "Provider-neutral delivery request, recipient, attachment and result contracts.", "Contracts;Models;Channels/Email;Channels/Sms;Channels/Push;Channels/Chat;Recipients;Attachments;Delivery;Results;Errors;Options"),
         P("NotificationDelivery", "core", "Channel-neutral delivery normalization, routing and validation.", "Dispatching;Normalization;Routing;Validation;Diagnostics;DependencyInjection"),
         P("NotificationDelivery.Email.Smtp", "provider", "SMTP email delivery adapter.", "Clients;Messages;Attachments;Mapping;DependencyInjection", optional=True, packages="MailKit"),
         P("NotificationDelivery.Email.Ses", "provider", "Amazon SES email delivery adapter.", "Clients;Messages;Templates;DependencyInjection", optional=True, packages="AWSSDK.SimpleEmailV2"),
         P("NotificationDelivery.Sms.Twilio", "provider", "Twilio SMS delivery adapter.", "Clients;Messages;Mapping;DependencyInjection", optional=True, packages="Twilio"),
         P("NotificationDelivery.Push.Firebase", "provider", "Firebase Cloud Messaging push delivery adapter.", "Clients;Messages;Tokens;DependencyInjection", optional=True, packages="FirebaseAdmin"))),
    CapabilitySpec("BB-035", "05_Integration", "BB-035_EventSchema", "Event Schema", "P2",
        "Event schema descriptors, compatibility and serialization-format integration.",
        (P("EventSchema.Abstractions", "contracts", "Schema, version, compatibility and registry contracts.", "Contracts;Models;Versions;Compatibility;Registration;Errors"),
         P("EventSchema.JsonSchema", "format", "JSON Schema document validation and compatibility integration.", "Documents;Validation;Resolution;Compatibility;DependencyInjection", optional=True),
         P("EventSchema.Protobuf", "format", "Protocol Buffers schema mapping and validation.", "Contracts;Mapping;Validation;DependencyInjection", optional=True, packages="Google.Protobuf"),
         P("EventSchema.Registry", "provider", "Optional external schema-registry client adapter.", "Clients;Registration;Resolution;Compatibility;DependencyInjection", optional=True))),
    CapabilitySpec("BB-036", "05_Integration", "BB-036_ChangeDataCapture", "Change Data Capture", "P3",
        "CDC event contracts and adapters for database change streams; broker/deployment configuration may live outside .NET code.",
        (P("ChangeDataCapture.Abstractions", "contracts", "CDC event, checkpoint and connector contracts.", "Contracts;Models;Events;Checkpoints;Options"),
         P("ChangeDataCapture.Debezium", "provider", "Debezium event consumption, mapping and recovery.", "Connectors;Consumers;Events;Deserialization;Checkpoints;Recovery;DependencyInjection", optional=True),
         P("ChangeDataCapture.PostgreSql", "provider", "PostgreSQL-specific CDC configuration and event mapping.", "Configuration;Mapping;Publications;DependencyInjection", optional=True))),

    CapabilitySpec("BB-020", "06_Processing", "BB-020_BackgroundProcessing", "Background Processing", "P1",
        "Scheduling and execution contracts plus scheduler adapters. Executable worker processes belong under Hosts, not BuildingBlocks.",
        (P("BackgroundProcessing.Abstractions", "contracts", "Job, schedule, recurrence and execution contracts.", "Contracts;Models;Scheduling;Recurrence;Execution;Cancellation;Errors"),
         P("BackgroundProcessing", "core", "Provider-neutral job orchestration and lifecycle policies.", "Scheduling;Execution;Registration;Policies;Diagnostics;DependencyInjection"),
         P("BackgroundProcessing.Hangfire", "provider", "Hangfire scheduler and job-storage integration.", "Clients;Jobs;Scheduling;Serialization;Filters;Dashboard;DependencyInjection", optional=True, packages="Hangfire.AspNetCore"),
         P("BackgroundProcessing.Quartz", "provider", "Quartz scheduler, job and trigger integration.", "Schedulers;Jobs;Triggers;Listeners;DependencyInjection", optional=True, packages="Quartz"),
         P("BackgroundProcessing.Wolverine", "framework", "Wolverine durable local scheduling integration.", "DurableExecution;Scheduling;Handlers;DependencyInjection", optional=True, packages="WolverineFx")), True,
        ("A Worker is an executable host under src/Hosts, not a Building Block project.",)),
    CapabilitySpec("BB-021", "04_Data", "BB-021_ObjectStorage", "Object Storage", "P1",
        "Provider-neutral object storage and selected storage-provider adapters.",
        (P("ObjectStorage.Abstractions", "contracts", "Object operations, bucket, upload, download and metadata contracts.", "Contracts;Models;Metadata;Buckets;Uploads;Downloads;Policies;Options;Errors"),
         P("ObjectStorage.Local", "provider", "Filesystem-backed local object storage implementation.", "Providers;Streams;Paths;Metadata;Security;DependencyInjection", packages="Microsoft.Extensions.FileProviders.Abstractions"),
         P("ObjectStorage.S3", "provider", "S3-compatible object storage adapter, including compatible self-hosted endpoints.", "Clients;Buckets;Objects;Multipart;PresignedUrls;Metadata;Encryption;Mapping;HealthChecks;DependencyInjection", packages="AWSSDK.S3"),
         P("ObjectStorage.AzureBlob", "provider", "Azure Blob Storage adapter.", "Clients;Containers;Blobs;Uploads;Downloads;Metadata;Mapping;DependencyInjection", optional=True, packages="Azure.Storage.Blobs")), True,
        ("RustFS and MinIO should normally use the S3 adapter with endpoint/path-style configuration.",)),
    CapabilitySpec("BB-022", "06_Processing", "BB-022_ContentProcessing", "Content Processing", "P2",
        "Content inspection, file validation and transformation adapters.",
        (P("ContentProcessing.Abstractions", "contracts", "Content inspection, validation, scanning and transformation contracts.", "Contracts;Models;ContentTypes;Validation;Scanning;Options"),
         P("ContentProcessing", "core", "Provider-neutral content pipeline composition and validation.", "Inspection;Validation;Detection;Pipelines;DependencyInjection"),
         P("ContentProcessing.ClamAv", "provider", "Antivirus scanning integration through ClamAV.", "Clients;Scanning;Mapping;DependencyInjection", optional=True),
         P("ContentProcessing.ImageSharp", "provider", "Image metadata, resize, transform and optimization integration.", "Inspection;Resizing;Transformation;Optimization;Metadata;DependencyInjection", optional=True, packages="SixLabors.ImageSharp"),
         P("ContentProcessing.Pdf", "provider", "PDF inspection and transformation adapter.", "Inspection;Metadata;Conversion;DependencyInjection", optional=True))),
    CapabilitySpec("BB-023", "06_Processing", "BB-023_DataExchange", "Data Exchange", "P2",
        "Streaming import/export pipelines and format-specific adapters.",
        (P("DataExchange.Abstractions", "contracts", "Import/export, schema and record-processing contracts.", "Contracts;Models;Schemas;Import;Export;Validation;Options"),
         P("DataExchange", "core", "Provider-neutral streaming, mapping and validation pipelines.", "Pipelines;Mapping;Validation;Streaming;DependencyInjection"),
         P("DataExchange.Csv", "format", "CSV reader, writer and converter integration.", "Readers;Writers;Mapping;Converters;DependencyInjection", optional=True, packages="CsvHelper"),
         P("DataExchange.Excel", "format", "Excel workbook and worksheet import/export integration.", "Readers;Writers;Worksheets;Cells;Formatting;DependencyInjection", optional=True, packages="ClosedXML"),
         P("DataExchange.Json", "format", "JSON data exchange reader/writer integration.", "Readers;Writers;Mapping;DependencyInjection", optional=True))),
    CapabilitySpec("BB-024", "06_Processing", "BB-024_Search", "Search", "P2",
        "Search contracts and engine-specific indexing and querying adapters.",
        (P("Search.Abstractions", "contracts", "Search query, index, filter and result contracts.", "Contracts;Models;Queries;Indexing;Filters;Sorting;Options"),
         P("Search", "core", "Provider-neutral query composition, mapping and indexing orchestration.", "Querying;Indexing;Mapping;Analysis;DependencyInjection"),
         P("Search.PostgreSql", "provider", "PostgreSQL full-text search integration.", "FullTextSearch;Indexing;Ranking;Querying;DependencyInjection", optional=True, packages="Npgsql.EntityFrameworkCore.PostgreSQL"),
         P("Search.OpenSearch", "provider", "OpenSearch client, index and query integration.", "Clients;Indexing;Queries;Aggregations;Mapping;Diagnostics;DependencyInjection", optional=True, packages="OpenSearch.Client"))),
    CapabilitySpec("BB-029", "06_Processing", "BB-029_TemplateRendering", "Template Rendering", "P2",
        "Template rendering contracts and isolated template-engine integrations. Template authoring and governance remain module/product concerns.",
        (P("TemplateRendering.Abstractions", "contracts", "Template, render context, variables and render-result contracts.", "Contracts;Models;Variables;Context;Rendering;Options"),
         P("TemplateRendering", "core", "Provider-neutral compilation, context preparation and safe rendering orchestration.", "Rendering;Compilation;Context;Functions;Filters;Security;DependencyInjection"),
         P("TemplateRendering.Scriban", "provider", "Scriban template engine adapter.", "Engines;Functions;Filters;Mapping;DependencyInjection", optional=True, packages="Scriban"),
         P("TemplateRendering.Fluid", "provider", "Fluid/Liquid-compatible template engine adapter.", "Engines;Filters;Tags;Mapping;DependencyInjection", optional=True, packages="Fluid.Core"))),
    CapabilitySpec("BB-030", "06_Processing", "BB-030_DocumentGeneration", "Document Generation", "P2",
        "Document composition contracts and format-specific document generation engines.",
        (P("DocumentGeneration.Abstractions", "contracts", "Document, page, asset and rendering contracts.", "Contracts;Models;Documents;Pages;Assets;Rendering;Options"),
         P("DocumentGeneration", "core", "Provider-neutral document composition and rendering pipeline.", "Composition;Rendering;Assets;Fonts;Pipelines;DependencyInjection"),
         P("DocumentGeneration.OpenXml", "format", "Office Open XML document generation.", "Word;Spreadsheet;Presentation;Mapping;DependencyInjection", optional=True, packages="DocumentFormat.OpenXml"),
         P("DocumentGeneration.Pdf", "format", "PDF document layout and rendering integration.", "Layout;Pages;Fonts;Images;DependencyInjection", optional=True),
         P("DocumentGeneration.Playwright", "provider", "HTML/browser-based PDF rendering integration.", "Browser;Rendering;Pdf;Assets;DependencyInjection", optional=True, packages="Microsoft.Playwright"))),
    CapabilitySpec("BB-034", "06_Processing", "BB-034_Workflow", "Workflow", "P3",
        "Long-running workflow definitions and engine adapters; business process definitions belong to modules.",
        (P("Workflow.Abstractions", "contracts", "Workflow, activity, state, signal and instance contracts.", "Contracts;Models;Definitions;Instances;Activities;State;Signals;Errors"),
         P("Workflow", "core", "Provider-neutral workflow orchestration, state transitions and recovery policies.", "Execution;Orchestration;StateTransitions;Checkpoints;Recovery;Policies;DependencyInjection"),
         P("Workflow.Temporal", "provider", "Temporal durable workflow and activity integration.", "Clients;Workflows;Activities;Workers;Signals;Queries;DependencyInjection", optional=True),
         P("Workflow.Stateless", "provider", "In-process state machine integration using Stateless.", "StateMachines;Transitions;DependencyInjection", optional=True, packages="Stateless"))),

    CapabilitySpec("BB-025", "07_Operations", "BB-025_Observability", "Observability", "P1",
        "Reusable diagnostics conventions and OpenTelemetry instrumentation. Aspire host defaults remain separate.",
        (P("Observability", "core", "Provider-neutral diagnostic names, correlation, enrichment and redaction conventions.", "Activities;Metrics;Diagnostics;Logging;Correlation;Enrichment;Redaction;Conventions;DependencyInjection"),
         P("Observability.OpenTelemetry", "framework", "OpenTelemetry tracing, metrics, logs, resource and exporter integration.", "Tracing;Metrics;Logs;Instrumentation;Exporters;Enrichment;Sampling;Resources;DependencyInjection", optional=True, packages="OpenTelemetry.Extensions.Hosting"),
         P("Observability.AspNetCore", "framework", "ASP.NET Core request instrumentation and enrichment.", "Middleware;Diagnostics;Enrichment;Filters;DependencyInjection", optional=True, packages="OpenTelemetry.Instrumentation.AspNetCore")), True),
    CapabilitySpec("BB-026", "07_Operations", "BB-026_Auditing", "Auditing", "P2",
        "Audit record contracts, enrichment and storage/export adapters; business audit meaning remains module-owned.",
        (P("Auditing.Abstractions", "contracts", "Audit actor, action, resource, change and record contracts.", "Contracts;Models;Actors;Actions;Resources;Changes;Options;Errors"),
         P("Auditing", "core", "Provider-neutral audit recording, enrichment, classification and redaction.", "Recording;Enrichment;Classification;Serialization;Redaction;DependencyInjection"),
         P("Auditing.EntityFrameworkCore", "framework", "EF Core change tracking and audit capture.", "Interceptors;ChangeTracking;ChangeCapture;Mapping;DependencyInjection", optional=True, packages="Microsoft.EntityFrameworkCore"),
         P("Auditing.Messaging", "framework", "Publish and consume audit records through messaging contracts.", "Publishers;Consumers;DependencyInjection", optional=True),
         P("Auditing.Siem", "provider", "SIEM export and security-event mapping.", "Exporters;Mapping;Formatting;DependencyInjection", optional=True))),
    CapabilitySpec("BB-028", "07_Operations", "BB-028_TrafficManagement", "Traffic Management", "P2",
        "Rate limits, quotas and concurrency controls for APIs and distributed services.",
        (P("TrafficManagement.Abstractions", "contracts", "Rate-limit, quota and concurrency policy contracts.", "Contracts;Models;Limits;Quotas;Policies;Options"),
         P("TrafficManagement.AspNetCore", "framework", "ASP.NET Core rate-limit middleware and endpoint policies.", "Middleware;RateLimiting;Concurrency;Quotas;Filters;DependencyInjection", packages="Microsoft.AspNetCore.RateLimiting"),
         P("TrafficManagement.Redis", "provider", "Distributed counters, quotas and atomic rate-limit storage.", "Counters;Quotas;Leases;Scripts;DependencyInjection", optional=True, packages="StackExchange.Redis"))),
    CapabilitySpec("BB-032", "07_Operations", "BB-032_Localization", "Localization", "P2",
        "Culture resolution and localization conventions; translation content and language lifecycle remain module/product-owned.",
        (P("Localization.Abstractions", "contracts", "Culture, resource and localization provider contracts.", "Contracts;Models;Cultures;Resources;Options"),
         P("Localization", "core", "Provider-neutral culture resolution, formatting and fallback policies.", "Resolution;Formatting;Culture;Fallback;DependencyInjection"),
         P("Localization.Resx", "provider", "RESX resource provider integration.", "Providers;Resources;Mapping;DependencyInjection", optional=True, packages="Microsoft.Extensions.Localization"),
         P("Localization.AspNetCore", "framework", "HTTP culture selection, routing and request localization integration.", "Middleware;Routing;Headers;DependencyInjection", optional=True, packages="Microsoft.AspNetCore.Localization"))),
    CapabilitySpec("BB-038", "07_Operations", "BB-038_Privacy", "Privacy", "P2",
        "Technical privacy primitives such as classification, masking, redaction and retention; legal/business policy remains module-owned.",
        (P("Privacy.Abstractions", "contracts", "Privacy classification, redaction, subject-rights and retention contracts.", "Contracts;Models;Classification;Redaction;Retention;SubjectRights;Options"),
         P("Privacy", "core", "Provider-neutral data classification, masking and minimization mechanisms.", "Classification;Redaction;Masking;Anonymization;Pseudonymization;DataMinimization;DependencyInjection"),
         P("Privacy.Logging", "framework", "Sensitive-data redaction in logging pipelines.", "Enrichment;Redaction;Masking;DependencyInjection", optional=True),
         P("Privacy.EntityFrameworkCore", "framework", "Privacy classification and data handling integration for EF Core.", "Interceptors;Classification;Redaction;DependencyInjection", optional=True, packages="Microsoft.EntityFrameworkCore"),
         P("Privacy.ObjectStorage", "framework", "Privacy retention and deletion integration for object storage.", "Classification;Retention;Deletion;DependencyInjection", optional=True))),

    CapabilitySpec("BB-027", "08_Hosting", "BB-027_ApiHost", "API Host", "P1",
        "Reusable ASP.NET Core API conventions: Problem Details, OpenAPI, versioning, filters and endpoint conventions.",
        (P("ApiHost.AspNetCore", "framework", "Cross-cutting HTTP API host conventions; module endpoints remain in modules.", "Api/Conventions;Api/Metadata;Api/EndpointGroups;ProblemDetails/Factories;ProblemDetails/Mapping;ProblemDetails/Extensions;ProblemDetails/Handlers;OpenApi/Configuration;OpenApi/Transformers;OpenApi/Filters;OpenApi/Examples;OpenApi/Security;Versioning/Readers;Versioning/Policies;Versioning/Mapping;Endpoints/Results;Endpoints/Filters;Endpoints/Conventions;Middleware/ExceptionHandling;Middleware/SecurityHeaders;Middleware/RequestContext;Security/Headers;Security/Cors;Security/Policies;HealthChecks;Diagnostics;Configuration;DependencyInjection", packages="Microsoft.AspNetCore.OpenApi, Asp.Versioning.Http"),)),
    CapabilitySpec("BB-031", "05_Integration", "BB-031_Realtime", "Realtime", "P2",
        "Realtime connection and group contracts with SignalR and optional scale-out integrations.",
        (P("Realtime.Abstractions", "contracts", "Connection, group, publish and realtime event contracts.", "Contracts;Models;Connections;Groups;Publishing;Options"),
         P("Realtime.SignalR", "framework", "SignalR hub and publishing integration.", "Hubs;Connections;Groups;Publishing;Authentication;Serialization;Backplane;DependencyInjection", optional=True, packages="Microsoft.AspNetCore.SignalR"),
         P("Realtime.SignalR.Redis", "provider", "Redis scale-out/backplane integration for SignalR.", "Backplane;Connections;DependencyInjection", optional=True, packages="Microsoft.AspNetCore.SignalR.StackExchangeRedis"))),
    CapabilitySpec("BB-040", "05_Integration", "BB-040_Rpc", "RPC", "P2",
        "RPC contracts and gRPC client/server framework integrations.",
        (P("Rpc.Abstractions", "contracts", "RPC metadata, errors and provider-neutral client/service contracts.", "Contracts;Models;Metadata;Errors;Options"),
         P("Rpc.Grpc", "protocol", "Shared gRPC client primitives, channels and protocol conventions.", "Clients;Channels;Interceptors;Authentication;Serialization;ErrorHandling;Diagnostics;DependencyInjection", optional=True, packages="Grpc.Net.Client, Google.Protobuf"),
         P("Rpc.Grpc.AspNetCore", "framework", "gRPC server hosting and ASP.NET Core integration.", "Services;Interceptors;Authentication;ErrorHandling;Mapping;DependencyInjection", optional=True, packages="Grpc.AspNetCore"),
         P("Rpc.Grpc.Client", "framework", "Typed gRPC client channels and interceptors.", "Channels;Clients;Interceptors;Resilience;DependencyInjection", optional=True, packages="Grpc.Net.Client"))),
)


# Folder-level implementation guidance. Every generated directory receives a README.
FOLDER_GUIDANCE: dict[str, str] = {
    "Contracts": "Place stable public interfaces and ports here. Keep signatures provider-neutral and avoid leaking framework or vendor SDK types.",
    "Models": "Place immutable request, response, descriptor, metadata and snapshot models here. Prefer explicit, validated data shapes over mutable bags.",
    "Options": "Place typed configuration models here. Keep provider-neutral options separate from provider-specific options and validate them at the composition boundary.",
    "Errors": "Define stable error identifiers and capability-specific error models. Avoid exposing vendor exception types as public contracts.",
    "Results": "Place operation results and mapping helpers here. Keep result semantics consistent and avoid duplicating the repository's general Result primitive.",
    "Capabilities": "Describe optional capability metadata and feature descriptors. Do not use this folder as a service locator or runtime plugin registry without a concrete need.",
    "Policies": "Implement provider-neutral decision rules, defaults and policy evaluation. Policies should be deterministic and independently testable.",
    "DependencyInjection": "Provide focused AddXyz/TryAddXyz registration extensions. Do not resolve services manually or hide provider selection in global state.",
    "Internal": "Keep implementation details that are not part of the public API. Prefer internal types and avoid exposing SDK DTOs.",
    "HealthChecks": "Implement health checks for dependencies whose availability materially affects this capability. Distinguish liveness from readiness.",
    "Diagnostics": "Define stable diagnostic names, activities, meters, event IDs and safe enrichment. Never emit secrets or sensitive payloads.",
    "Configuration": "Translate configuration into typed options and provider setup. Avoid mixing host configuration ownership with library defaults.",
    "Mapping": "Map between platform contracts and provider/framework DTOs. Keep mappings explicit and test edge cases and loss of information.",
    "Clients": "Create and configure external SDK clients. Own client lifetime, endpoint settings, authentication and connection behavior here.",
    "Connections": "Manage connection creation and lifecycle. Avoid singleton state that is not safe for concurrency or reconnection.",
    "Middleware": "Implement HTTP pipeline behavior only when it is genuinely cross-cutting. Keep endpoint-specific business rules inside modules.",
    "Filters": "Implement framework filters for narrowly defined cross-cutting behavior. Do not move module authorization or business validation here.",
    "Interceptors": "Implement framework interception at a clear lifecycle boundary. Keep interception side effects observable and testable.",
    "Extensions": "Place small framework integration extensions here. Avoid a broad catch-all Extensions class.",
    "Services": "Place cohesive application-independent services here. Keep classes small and depend on contracts rather than concrete providers.",
    "Factories": "Create factories only when construction has meaningful policy or lifecycle decisions. Do not wrap trivial constructors.",
    "Engines": "Place non-trivial processing engines here, with explicit inputs, outputs and execution policies.",
    "Pipelines": "Compose ordered processing steps here. Define ordering, failure, cancellation and observability behavior explicitly.",
    "Strategies": "Place interchangeable algorithms here when there are multiple real strategies. Avoid speculative strategy interfaces.",
    "Serialization": "Implement serialization boundaries and format mapping. Define versioning and compatibility expectations for persisted or transported data.",
    "Validation": "Implement input and state validation appropriate to this technical boundary. Do not duplicate module business invariants.",
    "Execution": "Implement operation execution and lifecycle management, including cancellation, timeout and error propagation.",
    "Context": "Represent scoped execution context. Avoid storing mutable request-specific state in singleton services.",
    "Models": "Place immutable models for this sub-capability. Keep them focused and avoid duplicating the same model across layers.",
    "Options": "Define options specific to this sub-capability and document defaults, required values and validation rules.",
    "Authentication": "Integrate authentication protocols and credential handling. Never store credentials in source code or log tokens.",
    "Authorization": "Implement authorization evaluation and policy integration. Business permissions should be defined by the owning module.",
    "Claims": "Map identity claims into stable platform representations. Preserve issuer/audience context and avoid trusting unvalidated claims.",
    "Permissions": "Provide permission primitives and evaluation hooks. Permission ownership and assignment workflows belong to modules.",
    "Middleware": "Add request-pipeline integration with explicit ordering and failure semantics.",
    "HealthChecks": "Report dependency readiness without leaking connection strings, credentials or infrastructure details.",
    "OpenApi": "Provide API documentation conventions and schema transformations. Module-specific endpoint metadata remains module-owned.",
    "ProblemDetails": "Normalize HTTP error responses without exposing exception details or internal implementation information.",
    "Versioning": "Define API versioning conventions and compatibility behavior. Avoid silently changing existing contract semantics.",
    "DependencyInjection": "Register only services owned by this project. Prefer options validation and explicit provider registration.",
    "Tests": "Document the test scenarios, fixtures and assertions expected for this test category. Put executable tests in the test project when implementation begins.",
}


def slugify(text: str) -> str:
    return "-".join("".join(ch.lower() if ch.isalnum() else " " for ch in text).split())


def md_list(items: Iterable[str]) -> str:
    values = list(items)
    return "\n".join(f"- {x}" for x in values) if values else "- No additional items are defined yet."


def readme_frontmatter(title: str, kind: str, path: str) -> str:
    return f"# {title}\n\n> **Scaffold status:** Planned structure — no implementation source files have been generated.\n> **Directory type:** {kind}\n> **Path:** `{path}`\n\n"


def root_readme() -> str:
    return """# ReSyShop technical platform scaffold

> Generated by `scaffold_reshop_docs.py`. This repository is a README-first scaffold.

## Purpose

This repository separates reusable technical Building Blocks, business modules, executable hosts, architecture tooling and test infrastructure.

## Architectural rules

1. A project boundary exists to isolate a real dependency, framework, provider, packaging or deployment boundary — not merely to make folders symmetrical.
2. Contracts must not expose EF Core, ASP.NET Core, Redis, broker, cloud SDK or vendor DTO types unless the contract is explicitly framework-specific.
3. Provider adapters depend inward on contracts. Hosts/composition roots select concrete implementations.
4. Modules own business rules, domain models, DbContexts, schema ownership and module-specific endpoints.
5. Executable API, Gateway, AppHost and Worker projects belong under `src/Hosts/`.
6. Test helpers remain under `tests/`; production projects must never reference test projects.
7. No `.cs` implementation placeholders are generated. Each directory receives a `README.md` explaining intended implementation responsibilities.

## Generated top-level layout

- `src/BuildingBlocks/`: reusable technical capabilities.
- `src/Modules/`: business modules and the Samples reference slice.
- `src/Hosts/`: executable entry points and runtime composition.
- `tests/`: capability and host tests plus shared test harnesses.
- `Directory.Build.props`: common SDK/build settings.
- `Directory.Packages.props`: Central Package Management switch; package pins are intentionally not guessed.

## Next implementation sequence

1. Review capability/project boundaries and remove unused optional adapters.
2. Add package pins to `Directory.Packages.props` only for providers being implemented.
3. Implement public contracts before adapters.
4. Add provider conformance tests before switching implementations.
5. Implement one production provider per required capability.
6. Add architecture tests for project-reference rules and public API boundaries.

## Important

A generated `.csproj` is an empty project shell. This scaffold is not a claim that packages restore, APIs compile, or infrastructure integrations are implemented.
"""


def folder_readme(path: str, title: str, purpose: str, *, checklist: Iterable[str] = (), boundaries: Iterable[str] = ()) -> str:
    checklist = list(checklist) or [
        "Document the public behavior and expected inputs/outputs before implementation.",
        "Add implementation types with dot-separated PascalCase filenames, for example `Capability.Component.Responsibility.cs`.",
        "Add unit tests for normal, failure, cancellation and concurrency behavior where applicable.",
        "Record external dependencies and configuration requirements in the project README.",
    ]
    boundaries = list(boundaries) or [
        "Do not add unrelated responsibilities to this directory.",
        "Do not expose provider SDK types through provider-neutral contracts.",
        "Keep business-specific rules in the owning module.",
    ]
    return (f"# {title}\n\n> **Scaffold status:** Planned — no `.cs` files are generated.\n> **Path:** `{path}`\n\n"
            f"## Purpose\n\n{purpose}\n\n## What to implement\n\n{md_list(checklist)}\n\n"
            f"## Boundaries\n\n{md_list(boundaries)}\n")


def project_readme(cap: CapabilitySpec, project: ProjectSpec, rel_dir: str) -> str:
    optional = "Optional candidate — create/retain only when a real consumer requires it." if project.optional else "Included in the full capability scaffold."
    refs = project.references or ("See the capability README for the allowed dependency direction.",)
    packages = project.package_candidates or ("No external package is preselected. Add dependencies only when implementing a concrete feature.",)
    return (readme_frontmatter(project.name, f"{project.layer} project", rel_dir)
            + f"## Capability\n\n**{cap.id} — {cap.name}** ({cap.priority})\n\n"
            + f"## Purpose\n\n{project.purpose}\n\n"
            + f"## Project layer\n\n`{project.layer}`\n\n{optional}\n\n"
            + "## Suggested external dependencies\n\n" + md_list(packages) + "\n\n"
            + "## Project references\n\n" + md_list(refs) + "\n\n"
            + "## Implementation checklist\n\n"
            + md_list([
                "Define the public surface (or keep all types internal when no public API is needed).",
                "Add typed options and validation only when configuration exists; fail fast for invalid required settings.",
                "Add focused dependency-injection registration with clear service lifetimes.",
                "Map provider/framework errors to stable platform errors without leaking vendor DTOs.",
                "Add diagnostics and health checks only where they provide actionable operational value.",
                "Add unit, integration and provider-conformance tests as appropriate.",
                "Document compatibility, cancellation, concurrency, security and lifecycle guarantees.",
            ]) + "\n\n## Naming convention\n\n"
            + "Use PascalCase dot-separated filenames, for example `" + slugify(cap.name).replace("-", ".").title().replace(".", ".") + ".Component.Responsibility.cs`. Keep C# type names and namespaces idiomatic.\n")


def capability_readme(cap: CapabilitySpec, rel_dir: str) -> str:
    lines = [readme_frontmatter(f"{cap.id} — {cap.name}", "Building Block capability", rel_dir),
             "## Purpose\n\n" + cap.purpose,
             "## Priority\n\n" + cap.priority,
             "## Projects\n"]
    for p in cap.projects:
        status = "Optional" if p.optional else "Planned"
        lines.append(f"- `{PROJECT_PREFIX}.{p.name}` — **{p.layer}**, {status}: {p.purpose}")
    lines += ["", "## Capability-specific boundaries", md_list(cap.notes), "",
              "## General rules", md_list([
                  "Create projects only for genuine dependency, framework, provider, package or test boundaries.",
                  "Keep contracts provider-neutral and stable.",
                  "Keep host composition and module business rules outside this capability.",
                  "Do not add every optional provider to a production host; select the provider actually deployed.",
                  "Use README files as implementation specifications; no source placeholders are generated.",
              ])]
    return "\n".join(lines) + "\n"


def family_readme(family: str, caps: list[CapabilitySpec], rel_dir: str) -> str:
    summary = {
        "01_Foundations": "Fundamental primitives, execution context, validation and serialization.",
        "02_Security": "Security, secrets and cryptographic capabilities.",
        "03_PlatformContext": "Cross-cutting tenant and feature-evaluation context.",
        "04_Data": "Persistence, transactions, cache, coordination, storage and data lifecycle.",
        "05_Integration": "Messaging, HTTP, webhooks, notification delivery, real-time, event schemas, CDC and RPC.",
        "06_Processing": "Background execution, content transformation, data exchange, search, templates, documents and workflow.",
        "07_Operations": "Resilience, telemetry, audit, traffic management, localization and privacy.",
        "08_Hosting": "Reusable hosting conventions; executable hosts live under `src/Hosts/`.",
    }.get(family, "Reusable technical capabilities grouped by architectural concern.")
    return (readme_frontmatter(family, "Building Blocks family", rel_dir)
            + f"## Purpose\n\n{summary}\n\n## Capabilities\n\n"
            + md_list([f"`{c.id}_{c.name.replace(' ', '')}` — {c.name} ({c.priority})" for c in caps])
            + "\n\n## Guidance\n\nKeep each capability independently understandable and avoid cross-family dependency cycles.\n")


def all_folder_paths(project: ProjectSpec) -> set[str]:
    return set(project.folders)


def default_folder_purpose(folder_path: str, project: ProjectSpec, cap: CapabilitySpec) -> str:
    leaf = folder_path.split("/")[-1]
    if folder_path in FOLDER_GUIDANCE:
        return FOLDER_GUIDANCE[folder_path]
    if leaf in FOLDER_GUIDANCE:
        return FOLDER_GUIDANCE[leaf]
    return (f"Organize the `{cap.name}` {project.layer} implementation for the `{folder_path}` concern. "
            "Add focused types for this responsibility, document invariants and failure behavior, and keep unrelated concerns in their own folders.")


def add_readme(root: Path, rel_dir: str, content: str, *, overwrite: bool, dry_run: bool) -> None:
    path = root / rel_dir / "README.md"
    if path.exists() and not overwrite:
        return
    if dry_run:
        print(f"[dry] README {path.relative_to(root)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def write_project(root: Path, rel_dir: str, name: str, sdk: str, tfm: str,
                  references: Iterable[str], *, overwrite: bool, dry_run: bool,
                  properties: Iterable[tuple[str, str]] = ()) -> Path:
    path = root / rel_dir / f"{name}.csproj"
    if path.exists() and not overwrite:
        return path
    if dry_run:
        print(f"[dry] CSPR {path.relative_to(root)}")
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    project = ET.Element("Project", {"Sdk": sdk})
    pg = ET.SubElement(project, "PropertyGroup")
    ET.SubElement(pg, "TargetFramework").text = tfm
    ET.SubElement(pg, "Nullable").text = "enable"
    ET.SubElement(pg, "ImplicitUsings").text = "enable"
    ET.SubElement(pg, "IsPackable").text = "true" if "/src/" in f"/{rel_dir}/" else "false"
    for key, value in properties:
        ET.SubElement(pg, key).text = value
    # Callers provide repository-relative project paths. Convert them to paths
    # relative to this .csproj so MSBuild resolves references from any directory.
    refs = sorted(set(references))
    if refs:
        ig = ET.SubElement(project, "ItemGroup")
        for reference in refs:
            reference_path = (root / reference).resolve()
            relative_reference = Path(os.path.relpath(reference_path, path.parent.resolve())).as_posix()
            ET.SubElement(ig, "ProjectReference", {"Include": relative_reference})
    ET.indent(project, space="  ")
    path.write_text(ET.tostring(project, encoding="unicode", xml_declaration=True) + "\n", encoding="utf-8")
    return path


def ensure_repo_files(root: Path, tfm: str, *, overwrite: bool, dry_run: bool) -> None:
    files = {
        "Directory.Build.props": f"""<Project>\n  <PropertyGroup>\n    <TargetFramework>{tfm}</TargetFramework>\n    <Nullable>enable</Nullable>\n    <ImplicitUsings>enable</ImplicitUsings>\n    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>\n    <Deterministic>true</Deterministic>\n    <ContinuousIntegrationBuild Condition=\"'$(CI)' == 'true'\">true</ContinuousIntegrationBuild>\n    <EnableNETAnalyzers>true</EnableNETAnalyzers>\n    <AnalysisLevel>latest-recommended</AnalysisLevel>\n  </PropertyGroup>\n</Project>\n""",
        "Directory.Packages.props": """<Project>\n  <PropertyGroup>\n    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>\n    <CentralPackageTransitivePinningEnabled>true</CentralPackageTransitivePinningEnabled>\n  </PropertyGroup>\n  <!-- Add PackageVersion entries only for dependencies used by implemented projects. -->\n</Project>\n""",
        ".editorconfig": """root = true\n\n[*]\ncharset = utf-8\nend_of_line = lf\ninsert_final_newline = true\ntrim_trailing_whitespace = true\nindent_style = space\nindent_size = 4\n\n[*.{csproj,props,targets,xml,json,yml,yaml,slnx}]\nindent_size = 2\n\n[*.cs]\ncsharp_style_namespace_declarations = file_scoped:warning\ndotnet_sort_system_directives_first = true\ncsharp_using_directive_placement = outside_namespace:warning\n\n# Dot-separated PascalCase source filenames are an intentional repository convention.\n""",
    }
    for rel, content in files.items():
        path = root / rel
        if path.exists() and not overwrite:
            continue
        if dry_run:
            print(f"[dry] CONFIG {rel}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")


def update_slnx(root: Path, solution_name: str, project_paths: list[Path], *, overwrite: bool, dry_run: bool) -> None:
    sln = root / solution_name
    if sln.exists() and not overwrite:
        try:
            tree = ET.parse(sln)
            node = tree.getroot()
            if node.tag != "Solution":
                print(f"[warn] {solution_name} is not a recognized .slnx XML solution; leaving it unchanged.")
                return
        except ET.ParseError:
            print(f"[warn] Could not parse {solution_name}; leaving it unchanged.")
            return
    else:
        node = ET.Element("Solution")
    existing = {el.attrib.get("Path", "").replace("\\", "/") for el in node.findall("Project")}
    for p in project_paths:
        rel = p.relative_to(root).as_posix()
        if rel not in existing:
            ET.SubElement(node, "Project", {"Path": rel})
    if dry_run:
        print(f"[dry] SLNX {solution_name} ({len(project_paths)} project entries considered)")
        return
    ET.indent(node, space="  ")
    sln.write_text(ET.tostring(node, encoding="unicode", xml_declaration=True) + "\n", encoding="utf-8")


def make_host_specs() -> list[tuple[str, str, str, list[str], list[str], str]]:
    """(rel_dir, project_name, sdk, folders, package notes, purpose)"""
    return [
        ("src/Hosts/Platform.Api", "ReSyShop.Host.Api", "Microsoft.NET.Sdk.Web",
         ["Composition", "Composition/Modules", "Composition/BuildingBlocks", "Configuration", "Endpoints", "Extensions", "HealthChecks", "Middleware", "OpenApi", "ProblemDetails", "Properties"],
         ["ASP.NET Core shared framework", "Selected Building Blocks adapters", "ServiceDefaults"],
         "HTTP API composition root. Register modules and cross-cutting integrations; keep use cases and module endpoints inside their modules."),
        ("src/Hosts/Platform.Gateway", "ReSyShop.Host.Gateway", "Microsoft.NET.Sdk.Web",
         ["Composition", "Configuration", "HealthChecks", "Middleware", "Policies/Auth", "Policies/Cors", "Policies/RateLimiting", "Properties", "Routes", "Transforms"],
         ["Yarp.ReverseProxy", "ServiceDefaults"],
         "YARP reverse-proxy host. Own gateway routes, transforms, edge policies and upstream routing; do not duplicate module business logic."),
        ("src/Hosts/Platform.AppHost", "ReSyShop.Host.AppHost", "Microsoft.NET.Sdk",
         ["Configuration", "Extensions", "Properties", "Resources/Databases/PostgreSql", "Resources/Caches/Redis", "Resources/Messaging/RabbitMq", "Resources/Storage/RustFs", "Resources/Observability/Seq", "Resources/Apps/Admin", "Resources/Apps/Storefront", "Resources/Apps/Seller", "Resources/Apps/Portal", "Resources/Services/Api", "Resources/Services/Gateway", "Resources/Services/Worker"],
         ["Aspire.Hosting.AppHost", "Selected Aspire hosting integrations"],
         "Aspire orchestration entry point. Declare local/deployment resources, project dependencies, parameters, health relationships and frontend resources. Keep business behavior out."),
        ("src/Hosts/Platform.ServiceDefaults", "ReSyShop.Host.ServiceDefaults", "Microsoft.NET.Sdk",
         ["Extensions", "HealthChecks", "OpenTelemetry", "Resilience", "ServiceDiscovery"],
         ["OpenTelemetry.Extensions.Hosting", "Microsoft.Extensions.Http.Resilience", "Microsoft.Extensions.ServiceDiscovery"],
         "Shared service runtime defaults: telemetry registration, health checks, service discovery and HTTP client defaults. Do not put business services or provider-specific domain logic here."),
        ("src/Hosts/Platform.Worker", "ReSyShop.Host.Worker", "Microsoft.NET.Sdk",
         ["Composition", "Configuration", "HostedServices", "HealthChecks", "Properties", "Scheduling"],
         ["Microsoft.Extensions.Hosting", "ServiceDefaults", "Selected background-processing adapter"],
         "Executable background worker host. Compose module handlers and selected scheduler/broker integrations; do not place a generic worker executable inside BuildingBlocks."),
    ]


def make_module_specs() -> list[tuple[str, str, str, list[str], str]]:
    return [
        ("src/Modules/Samples/Samples.Contracts", "ReSyShop.Modules.Samples.Contracts", "Microsoft.NET.Sdk",
         ["Events", "Requests", "Responses", "Permissions"], "Stable module contracts shared where a real module boundary requires them."),
        ("src/Modules/Samples/Samples.Domain", "ReSyShop.Modules.Samples.Domain", "Microsoft.NET.Sdk",
         ["Entities", "Aggregates", "ValueObjects", "DomainEvents", "Errors", "Repositories", "Specifications", "Rules"], "Sample module domain model. Keep business invariants and domain-specific value objects here."),
        ("src/Modules/Samples/Samples.Application", "ReSyShop.Modules.Samples.Application", "Microsoft.NET.Sdk",
         ["Abstractions", "Behaviors", "Mappings", "Validators", "UseCases/CreateSample", "UseCases/GetSample", "UseCases/ListSamples", "UseCases/UpdateSample", "UseCases/DeleteSample"], "Sample module use cases and application orchestration. Depend on domain and stable technical contracts, not providers."),
        ("src/Modules/Samples/Samples.Infrastructure", "ReSyShop.Modules.Samples.Infrastructure", "Microsoft.NET.Sdk",
         ["Persistence/Context", "Persistence/Configurations", "Persistence/Repositories", "Persistence/Migrations", "Outbox", "Inbox", "Caching", "ExternalServices", "DependencyInjection"], "Sample module infrastructure. Own its DbContext, mappings and migrations; implement application ports using selected providers."),
        ("src/Modules/Samples/Samples.Presentation", "ReSyShop.Modules.Samples.Presentation", "Microsoft.NET.Sdk",
         ["Endpoints", "Filters", "Mappers", "DependencyInjection"], "Sample module HTTP presentation. Map use cases to endpoints; do not put business logic in endpoint handlers."),
    ]


def make_tooling_specs() -> list[tuple[str, str, str, list[str], str]]:
    return [
        ("src/BuildingBlocks/00_ArchitectureTooling/ReSyShop.BuildingBlocks.Architecture.Analyzers", "ReSyShop.BuildingBlocks.Architecture.Analyzers", "Microsoft.NET.Sdk",
         ["Rules/DependencyRules", "Rules/NamingRules", "Rules/LayerRules", "Rules/ContractRules", "Rules/SecurityRules", "Diagnostics", "CodeAnalysis", "Configuration"], "Roslyn analyzers for dependency direction, project boundaries, naming and security conventions."),
        ("src/BuildingBlocks/00_ArchitectureTooling/ReSyShop.BuildingBlocks.Architecture.CodeFixes", "ReSyShop.BuildingBlocks.Architecture.CodeFixes", "Microsoft.NET.Sdk",
         ["Providers", "Refactoring", "Diagnostics"], "Optional code fixes for diagnostics emitted by architecture analyzers."),
        ("src/BuildingBlocks/00_ArchitectureTooling/ReSyShop.BuildingBlocks.Primitives.Generators", "ReSyShop.BuildingBlocks.Primitives.Generators", "Microsoft.NET.Sdk",
         ["Generators", "Models", "Templates", "Diagnostics"], "Source generators for repetitive, deterministic primitives such as strongly typed identifiers; generated APIs need explicit compatibility tests."),
    ]


def test_categories_for(cap: CapabilitySpec) -> list[tuple[str, str]]:
    """Return applicable test folders and what they should prove."""
    cats = [("Unit", "Fast, isolated behavior tests. Cover normal paths, failures, boundary conditions and cancellation."),
            ("Architecture", "Reference-direction, public API, naming and provider-isolation rules for this capability.")]
    if cap.id not in {"BB-001"}:
        cats.append(("Integration", "Exercise actual framework/provider behavior. Use disposable real infrastructure where applicable; do not substitute an in-memory fake for database-provider behavior."))
    if any(p.layer in {"provider", "framework", "format", "protocol"} for p in cap.projects):
        cats.append(("Contracts", "Run the same provider-conformance suite against each implementation that claims the same abstraction."))
    if cap.id in {"BB-005", "BB-006", "BB-007", "BB-008", "BB-013", "BB-015", "BB-018", "BB-019", "BB-021", "BB-026", "BB-028", "BB-038", "BB-040"}:
        cats.append(("Security", "Test authorization, isolation, secret handling, redaction, signature validation and abuse-resistant behavior relevant to this capability."))
    if cap.id in {"BB-010", "BB-012", "BB-014", "BB-015", "BB-020", "BB-021", "BB-024", "BB-025", "BB-031", "BB-034", "BB-036", "BB-040"}:
        cats.append(("Performance", "Benchmark throughput, allocation, latency, contention and resource usage where meaningful."))
    return cats


def create_test_scaffold(root: Path, caps: list[CapabilitySpec], *, overwrite_readmes: bool, dry_run: bool) -> list[tuple[str, str, str, str]]:
    """Create test folders/READMEs and return (relative dir, project name, capability id, category)."""
    specs: list[tuple[str, str, str, str]] = []
    shared = {
        "tests/00_Shared/ReSyShop.BuildingBlocks.Testing.Foundations": ["Builders", "Fakes", "Stubs", "Assertions", "Time", "Identifiers", "Results"],
        "tests/00_Shared/ReSyShop.BuildingBlocks.Testing.Harness": ["Containers/PostgreSql", "Containers/Redis", "Containers/RabbitMq", "Containers/Keycloak", "Containers/ObjectStorage", "Fixtures", "Database", "Messaging", "Storage", "AspNetCore", "FaultInjection", "ContractSuites"],
    }
    for base, folders in shared.items():
        add_readme(root, base, folder_readme(Path(base).name, Path(base).name, "Shared test-only utilities. Production projects must never reference this project.", boundaries=["Keep test frameworks and containers out of `src/`.", "Share only stable test primitives; avoid making tests depend on each other's implementation."]), overwrite=overwrite_readmes, dry_run=dry_run)
        shared_name = Path(base).name
        specs.append((base, shared_name, "", "Shared"))
        for folder in folders:
            rel = f"{base}/{folder}"
            purpose = FOLDER_GUIDANCE.get(folder.split("/")[-1], "Test-only fixture or helper area for reusable test infrastructure.")
            add_readme(root, rel, folder_readme(folder.split("/")[-1], folder.split("/")[-1], purpose), overwrite=overwrite_readmes, dry_run=dry_run)
    for cap in caps:
        base = f"tests/BuildingBlocks/{cap.id}_{cap.name.replace(' ', '')}"
        add_readme(root, base, folder_readme(f"{cap.id} {cap.name} tests", "Capability test suite", f"Test organization for {cap.name}. Create test projects only for categories that have meaningful scenarios and distinct dependencies."), overwrite=overwrite_readmes, dry_run=dry_run)
        for category, purpose in test_categories_for(cap):
            rel = f"{base}/{category}"
            add_readme(root, rel, folder_readme(category, f"{cap.name} — {category} tests", purpose,
                boundaries=["Reference only the production projects and test utilities required by this suite.", "Do not add tests that require an unrelated provider or host.", "Keep deterministic unit tests separate from infrastructure-dependent integration tests."]), overwrite=overwrite_readmes, dry_run=dry_run)
            test_name = f"ReSyShop.BuildingBlocks.{cap.name.replace(' ', '')}.{category}.Tests"
            specs.append((rel, test_name, cap.id, category))
    # Cross-cutting host/module suites live outside individual capability test folders.
    cross = {
        "tests/Modules/Samples/Functional": "Exercise the composed module through its public application/presentation boundaries.",
        "tests/Hosts/Api.Functional": "Exercise HTTP pipeline, authentication, validation, Problem Details and endpoint composition using a real test host.",
        "tests/Hosts/EndToEnd": "Exercise complete deployed-like workflows spanning API, database, outbox, broker, worker and storage where configured.",
        "tests/Hosts/Security": "Exercise host-level authentication, authorization, tenant isolation, headers and abuse controls.",
        "tests/Hosts/Performance": "Run host-level load and performance tests with documented infrastructure and workload profiles.",
    }
    for rel, purpose in cross.items():
        add_readme(root, rel, folder_readme(Path(rel).name, Path(rel).name, purpose), overwrite=overwrite_readmes, dry_run=dry_run)
        short = Path(rel).name.replace(".", "")
        test_name = {
            "Functional": "ReSyShop.Modules.Samples.Functional.Tests",
            "Api.Functional": "ReSyShop.Host.Api.Functional.Tests",
            "EndToEnd": "ReSyShop.Host.EndToEnd.Tests",
            "Security": "ReSyShop.Host.Security.Tests",
            "Performance": "ReSyShop.Host.Performance.Tests",
        }.get(Path(rel).name, f"ReSyShop.Tests.{short}")
        specs.append((rel, test_name, "", Path(rel).name))
    return specs


def ensure_parent_readmes(root: Path, rel_paths: set[str], *, overwrite: bool, dry_run: bool) -> None:
    # Create README for every parent directory in the generated structure.
    parents: set[str] = set()
    for rel in rel_paths:
        p = Path(rel)
        while str(p) not in {".", ""}:
            parents.add(p.as_posix())
            p = p.parent
    for rel in sorted(parents, key=lambda x: (x.count("/"), x)):
        title = Path(rel).name
        purpose = {
            "src": "Production source code: reusable technical capabilities, business modules and executable hosts.",
            "BuildingBlocks": "Reusable technical capabilities with explicit contracts, runtime implementations and provider/framework adapters.",
            "Modules": "Business modules. Each module owns its domain model, use cases, persistence and presentation boundaries.",
            "Hosts": "Executable composition roots and runtime entry points.",
            "tests": "Automated verification. Test utilities are isolated from production source.",
            "00_ArchitectureTooling": "Build-time architecture analyzers, code fixes and source generators; not runtime services.",
        }.get(title, "Organizational directory. See child project and capability READMEs for implementation details.")
        add_readme(root, rel, folder_readme(title, title, purpose), overwrite=overwrite, dry_run=dry_run)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a README-first ReSyShop Building Blocks scaffold.")
    parser.add_argument("--profile", choices=("full", "essential"), default="full", help="full includes optional provider/project candidates; essential excludes optional candidates and P2/P3 capabilities.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root (default: current directory).")
    parser.add_argument("--target-framework", default=DEFAULT_TFM, help=f"Target framework for generated project shells (default: {DEFAULT_TFM}).")
    parser.add_argument("--solution", default=DEFAULT_SOLUTION, help=f"Solution filename (default: {DEFAULT_SOLUTION}).")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing files.")
    parser.add_argument("--no-solution", action="store_true", help="Do not create or update the .slnx solution.")
    parser.add_argument("--no-hosts", action="store_true", help="Skip executable host project scaffolding.")
    parser.add_argument("--no-reference-module", action="store_true", help="Skip the Samples reference module.")
    parser.add_argument("--no-tests", action="store_true", help="Skip test folder and README scaffolding.")
    parser.add_argument("--no-tooling", action="store_true", help="Skip optional analyzer/code-fix/source-generator project shells.")
    parser.add_argument("--overwrite-readmes", action="store_true", help="Overwrite existing README.md files.")
    parser.add_argument("--overwrite-projects", action="store_true", help="Overwrite existing .csproj files.")
    parser.add_argument("--overwrite-config", action="store_true", help="Overwrite Directory.Build.props, Directory.Packages.props and .editorconfig.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    caps = [c for c in CAPABILITIES if args.profile == "full" or c.priority in {"P0", "P1"}]
    if args.profile == "full":
        selected_caps = caps
    else:
        selected_caps = [CapabilitySpec(c.id, c.family, c.folder, c.name, c.priority, c.purpose,
                         tuple(p for p in c.projects if not p.optional), c.essential, c.notes) for c in caps]

    project_records: list[tuple[str, ProjectSpec, CapabilitySpec | None]] = []
    all_rel_dirs: set[str] = set()
    solution_projects: list[Path] = []
    project_by_name: dict[str, str] = {}
    caps_by_family: dict[str, list[CapabilitySpec]] = {}

    # Build Building Blocks project records.
    for cap in selected_caps:
        caps_by_family.setdefault(cap.family, []).append(cap)
        cap_rel = f"src/BuildingBlocks/{cap.family}/{cap.folder}"
        all_rel_dirs.add(cap_rel)
        for project in cap.projects:
            rel = f"{cap_rel}/{PROJECT_PREFIX}.{project.name}"
            project_records.append((rel, project, cap))
            project_by_name[project.name] = rel
            all_rel_dirs.add(rel)
            for folder in project.folders:
                all_rel_dirs.add(f"{rel}/{folder}")

    # Additional build-time tooling projects.
    if not args.no_tooling:
        for rel, name, sdk, folders, purpose in make_tooling_specs():
            project = ProjectSpec(name.split("ReSyShop.BuildingBlocks.", 1)[-1], "tooling", purpose, tuple(folders), True, (), (), sdk, (("IsRoslynComponent", "true"),) if "Analyzers" in name else ())
            project_records.append((rel, project, None))
            project_by_name[project.name] = rel
            all_rel_dirs.add(rel)
            all_rel_dirs.update(f"{rel}/{f}" for f in folders)

    # Host projects.
    host_records: list[tuple[str, str, str, list[str], list[str], str]] = []
    if not args.no_hosts:
        host_records = make_host_specs()
        for rel, name, sdk, folders, pkg_notes, purpose in host_records:
            all_rel_dirs.add(rel)
            all_rel_dirs.update(f"{rel}/{f}" for f in folders)
            project_by_name[name] = rel

    # Sample module projects.
    module_records: list[tuple[str, str, str, list[str], str]] = []
    if not args.no_reference_module:
        module_records = make_module_specs()
        for rel, name, sdk, folders, purpose in module_records:
            all_rel_dirs.add(rel)
            all_rel_dirs.update(f"{rel}/{f}" for f in folders)
            project_by_name[name] = rel

    ensure_repo_files(root, args.target_framework, overwrite=args.overwrite_config, dry_run=args.dry_run)
    add_readme(root, ".", root_readme(), overwrite=args.overwrite_readmes, dry_run=args.dry_run)

    # Family and capability READMEs.
    for family, family_caps in caps_by_family.items():
        family_rel = f"src/BuildingBlocks/{family}"
        add_readme(root, family_rel, family_readme(family, family_caps, family_rel), overwrite=args.overwrite_readmes, dry_run=args.dry_run)
    for cap in selected_caps:
        rel = f"src/BuildingBlocks/{cap.family}/{cap.folder}"
        add_readme(root, rel, capability_readme(cap, rel), overwrite=args.overwrite_readmes, dry_run=args.dry_run)

    # Create project READMEs and every declared internal folder README.
    for rel, project, cap in project_records:
        if cap:
            content = project_readme(cap, project, rel)
            add_readme(root, rel, content, overwrite=args.overwrite_readmes, dry_run=args.dry_run)
            for folder in project.folders:
                purpose = default_folder_purpose(folder, project, cap)
                folder_rel = f"{rel}/{folder}"
                add_readme(root, folder_rel, folder_readme(Path(folder).name, Path(folder).name, purpose), overwrite=args.overwrite_readmes, dry_run=args.dry_run)
        else:
            add_readme(root, rel, folder_readme(Path(rel).name, project.name, project.purpose,
                checklist=["Define analyzer/generator diagnostics and stable IDs.", "Document supported language/framework versions.", "Add unit tests for diagnostics, code fixes or generated output.", "Keep tooling dependencies out of runtime application projects."]), overwrite=args.overwrite_readmes, dry_run=args.dry_run)
            for folder in project.folders:
                folder_rel = f"{rel}/{folder}"
                leaf = Path(folder).name
                purpose = FOLDER_GUIDANCE.get(leaf, f"Implement the {leaf} responsibility for this build-time tooling project.")
                add_readme(root, folder_rel, folder_readme(leaf, leaf, purpose), overwrite=args.overwrite_readmes, dry_run=args.dry_run)

    # Host project READMEs and folders.
    host_paths: dict[str, Path] = {}
    for rel, name, sdk, folders, pkg_notes, purpose in host_records:
        host_paths[name] = root / rel / f"{name}.csproj"
        add_readme(root, rel, folder_readme(name, name, purpose,
            checklist=["Define the executable's composition root and startup sequence.", "Bind and validate host-specific configuration at startup.", "Register only selected modules and provider adapters.", "Configure health, telemetry, logging and graceful shutdown.", "Document local development, deployment and operational assumptions."],
            boundaries=["Do not put domain entities, use cases or provider implementations in the executable host.", "Do not make shared ServiceDefaults depend on a business module.", "Keep secrets out of committed configuration."]), overwrite=args.overwrite_readmes, dry_run=args.dry_run)
        for folder in folders:
            folder_rel = f"{rel}/{folder}"
            leaf = Path(folder).name
            desc = {
                "Composition": "Compose module registrations, Building Block adapters and host services in an explicit order.",
                "Resources": "Declare Aspire resource definitions and resource-specific configuration; avoid business logic.",
                "Properties": "Local launch profiles and developer-only run configuration. Never commit credentials.",
                "Routes": "YARP route and cluster configuration; validate authorization, transforms and destination policies.",
                "Transforms": "Reusable reverse-proxy request/response transforms with documented header and security behavior.",
                "Middleware": "Host-only middleware that belongs in the request pipeline and is not a reusable business feature.",
                "HealthChecks": "Host readiness and liveness checks, including dependency health where appropriate.",
                "OpenTelemetry": "Host-specific telemetry resource identity, exporters and instrumentation registration.",
                "ServiceDiscovery": "Service discovery and endpoint resolution defaults for this host.",
            }.get(leaf, FOLDER_GUIDANCE.get(leaf, f"Implement the {leaf} concern for this host; keep runtime composition explicit and testable."))
            add_readme(root, folder_rel, folder_readme(leaf, leaf, desc), overwrite=args.overwrite_readmes, dry_run=args.dry_run)

    # Reference module README and folder documentation.
    module_paths: dict[str, Path] = {}
    for rel, name, sdk, folders, purpose in module_records:
        module_paths[name] = root / rel / f"{name}.csproj"
        add_readme(root, rel, folder_readme(name, name, purpose,
            boundaries=["Keep business invariants and workflows inside the module.", "Application code depends on contracts, not infrastructure providers.", "Infrastructure implements module-owned ports and owns the module DbContext.", "Presentation maps transport requests to use cases; it does not implement business rules."]), overwrite=args.overwrite_readmes, dry_run=args.dry_run)
        for folder in folders:
            folder_rel = f"{rel}/{folder}"
            leaf = Path(folder).name
            desc = {
                "Entities": "Implement domain entities and aggregate roots with behavior and invariant protection.",
                "Aggregates": "Define aggregate boundaries and consistency rules; avoid oversized aggregates.",
                "ValueObjects": "Implement immutable, domain-specific value objects and validation.",
                "DomainEvents": "Represent facts that have occurred in the domain; do not put integration transport DTOs here.",
                "UseCases": "Organize one application operation per feature/slice, with request, handler and result responsibilities.",
                "Persistence": "Keep database implementation details inside the module infrastructure project.",
                "Configurations": "Define EF Core entity mappings and constraints for this module's model.",
                "Migrations": "Own this module's schema migrations and document how they are applied.",
                "Endpoints": "Map HTTP contracts to application use cases; keep endpoints thin.",
            }.get(leaf, FOLDER_GUIDANCE.get(leaf, f"Implement the {leaf} responsibility for this module."))
            add_readme(root, folder_rel, folder_readme(leaf, leaf, desc), overwrite=args.overwrite_readmes, dry_run=args.dry_run)

    # Test folders and README files. Each test category also gets a test-project shell.
    test_project_specs: list[tuple[str, str, str, str]] = []
    if not args.no_tests:
        test_project_specs = create_test_scaffold(root, selected_caps, overwrite_readmes=args.overwrite_readmes, dry_run=args.dry_run)
        for test_dir, _, _, _ in test_project_specs:
            all_rel_dirs.add(test_dir)

    # Generate .csproj files in a second pass so project references can be resolved.
    project_paths: list[Path] = []
    cap_project_path: dict[tuple[str, str], str] = {}
    for rel, project, cap in project_records:
        if cap:
            cap_project_path[(cap.id, project.name)] = f"{rel}/{project.name}.csproj"

    for rel, project, cap in project_records:
        refs: list[str] = []
        # Same-capability dependencies: adapters/framework integrations depend inward.
        if cap:
            same = [p for r, p, c in project_records if c and c.id == cap.id]
            abs_project = next((p for p in same if p.layer == "contracts"), None)
            core_project = next((p for p in same if p.layer == "core"), None)
            if project.layer == "core" and abs_project:
                target = f"{next(r for r, p, c in project_records if c and c.id == cap.id and p.name == abs_project.name)}/{PROJECT_PREFIX}.{abs_project.name}.csproj"
                refs.append(target)
            elif project.layer in {"framework", "provider", "format", "protocol"}:
                for dep in (abs_project, core_project):
                    if dep and dep.name != project.name:
                        target = f"{next(r for r, p, c in project_records if c and c.id == cap.id and p.name == dep.name)}/{PROJECT_PREFIX}.{dep.name}.csproj"
                        refs.append(target)
            for ref_name in project.references:
                ref_rel = project_by_name.get(ref_name)
                if ref_rel:
                    refs.append(f"{ref_rel}/{Path(ref_rel).name}.csproj")
        proj_path = write_project(root, rel, Path(rel).name,
                                  "Microsoft.NET.Sdk", args.target_framework, refs,
                                  overwrite=args.overwrite_projects, dry_run=args.dry_run,
                                  properties=project.properties)
        project_paths.append(proj_path)

    # Host and module project shells and explicit high-level composition references.
    for rel, name, sdk, folders, pkg_notes, purpose in host_records:
        refs: list[str] = []
        if name == "ReSyShop.Host.Api":
            refs.extend([f"src/Hosts/Platform.ServiceDefaults/ReSyShop.Host.ServiceDefaults.csproj"])
            if "ReSyShop.Modules.Samples.Presentation" in project_by_name:
                refs.append(f"{project_by_name['ReSyShop.Modules.Samples.Presentation']}/ReSyShop.Modules.Samples.Presentation.csproj")
            if "ReSyShop.Modules.Samples.Infrastructure" in project_by_name:
                refs.append(f"{project_by_name['ReSyShop.Modules.Samples.Infrastructure']}/ReSyShop.Modules.Samples.Infrastructure.csproj")
        elif name == "ReSyShop.Host.Gateway":
            refs.append("src/Hosts/Platform.ServiceDefaults/ReSyShop.Host.ServiceDefaults.csproj")
        elif name == "ReSyShop.Host.Worker":
            refs.append("src/Hosts/Platform.ServiceDefaults/ReSyShop.Host.ServiceDefaults.csproj")
            if "ReSyShop.Modules.Samples.Infrastructure" in project_by_name:
                refs.append(f"{project_by_name['ReSyShop.Modules.Samples.Infrastructure']}/ReSyShop.Modules.Samples.Infrastructure.csproj")
        elif name == "ReSyShop.Host.AppHost":
            for host_name in ("ReSyShop.Host.Api", "ReSyShop.Host.Gateway", "ReSyShop.Host.Worker"):
                if host_name in project_by_name:
                    hrel = project_by_name[host_name]
                    refs.append(f"{hrel}/{host_name}.csproj")
        path = write_project(root, rel, name, sdk, args.target_framework, refs,
                             overwrite=args.overwrite_projects, dry_run=args.dry_run,
                             properties=(("OutputType", "Exe"), ("IsAspireHost", "true")) if name.endswith("AppHost") else
                                         (("OutputType", "Exe"),) if name.endswith("Worker") else ())
        project_paths.append(path)

    for rel, name, sdk, folders, purpose in module_records:
        refs: list[str] = []
        if name.endswith("Domain"):
            prim = next((r for r, p, c in project_records if c and c.id == "BB-001"), None)
            if prim:
                refs.append(f"{prim}/ReSyShop.BuildingBlocks.Primitives.csproj")
        elif name.endswith("Application"):
            refs.extend([f"{module_paths['ReSyShop.Modules.Samples.Domain'].parent.as_posix()}/ReSyShop.Modules.Samples.Domain.csproj",
                         f"{module_paths['ReSyShop.Modules.Samples.Contracts'].parent.as_posix()}/ReSyShop.Modules.Samples.Contracts.csproj"])
            for bid, suffix in (("BB-002", "ExecutionContext.Abstractions"), ("BB-003", "Validation.Abstractions"), ("BB-015", "Messaging.Abstractions")):
                entry = next((r for r, p, c in project_records if c and c.id == bid and p.name.endswith("Abstractions")), None)
                if entry:
                    projname = next(p.name for r, p, c in project_records if c and c.id == bid and r == entry)
                    refs.append(f"{entry}/{PROJECT_PREFIX}.{projname}.csproj")
        elif name.endswith("Infrastructure"):
            refs.extend([f"{module_paths['ReSyShop.Modules.Samples.Application'].parent.as_posix()}/ReSyShop.Modules.Samples.Application.csproj",
                         f"{module_paths['ReSyShop.Modules.Samples.Domain'].parent.as_posix()}/ReSyShop.Modules.Samples.Domain.csproj"])
            wanted = {"BB-010": "Persistence.EFCore", "BB-012": "Caching.Redis", "BB-015": "Messaging.Outbox.EFCore"}
            for bid, suffix in wanted.items():
                entry = next((r for r, p, c in project_records if c and c.id == bid and p.name == suffix), None)
                if entry:
                    refs.append(f"{entry}/{PROJECT_PREFIX}.{suffix}.csproj")
        elif name.endswith("Presentation"):
            refs.extend([f"{module_paths['ReSyShop.Modules.Samples.Application'].parent.as_posix()}/ReSyShop.Modules.Samples.Application.csproj",
                         f"{module_paths['ReSyShop.Modules.Samples.Contracts'].parent.as_posix()}/ReSyShop.Modules.Samples.Contracts.csproj"])
        path = write_project(root, rel, name, sdk, args.target_framework, refs,
                             overwrite=args.overwrite_projects, dry_run=args.dry_run)
        project_paths.append(path)

    # Test-only project shells: no test source files or package references are generated.
    if test_project_specs:
        shared_foundations = "tests/00_Shared/ReSyShop.BuildingBlocks.Testing.Foundations/ReSyShop.BuildingBlocks.Testing.Foundations.csproj"
        shared_harness = "tests/00_Shared/ReSyShop.BuildingBlocks.Testing.Harness/ReSyShop.BuildingBlocks.Testing.Harness.csproj"
        for rel, name, cap_id, category in test_project_specs:
            refs: list[str] = []
            properties = (("IsTestProject", "true"),) if category != "Shared" else ()
            if category == "Shared":
                if name.endswith("Harness"):
                    refs.append(shared_foundations)
            else:
                refs.append(shared_foundations)
                if category in {"Integration", "Contracts", "Security", "Functional", "Api.Functional", "EndToEnd"}:
                    refs.append(shared_harness)
                if cap_id:
                    for prod_rel, prod_project, prod_cap in project_records:
                        if prod_cap and prod_cap.id == cap_id:
                            refs.append(f"{prod_rel}/{(PROJECT_PREFIX + '.' + prod_project.name)}.csproj")
                elif category == "Functional" and module_records:
                    refs.extend([f"{module_paths['ReSyShop.Modules.Samples.Application'].parent.as_posix()}/ReSyShop.Modules.Samples.Application.csproj",
                                 f"{module_paths['ReSyShop.Modules.Samples.Presentation'].parent.as_posix()}/ReSyShop.Modules.Samples.Presentation.csproj"])
                elif category in {"Api.Functional", "Security", "EndToEnd", "Performance"} and host_records:
                    for host_name in ("ReSyShop.Host.Api", "ReSyShop.Host.Gateway", "ReSyShop.Host.Worker"):
                        if host_name in host_paths:
                            host_rel = host_paths[host_name].relative_to(root).parent.as_posix()
                            refs.append(f"{host_rel}/{host_name}.csproj")
            # The project directory name may differ from the project file name for shared helpers.
            pth = write_project(root, rel, name, "Microsoft.NET.Sdk", args.target_framework, refs,
                                overwrite=args.overwrite_projects, dry_run=args.dry_run,
                                properties=properties)
            project_paths.append(pth)

    if not args.no_solution:
        update_slnx(root, args.solution, project_paths, overwrite=False, dry_run=args.dry_run)

    # Include nested test helper folders (for example Containers/) when documenting parents.
    if not args.no_tests:
        for directory in (root / "tests").rglob("*"):
            if directory.is_dir():
                all_rel_dirs.add(directory.relative_to(root).as_posix())

    # Ensure all parents (family roots, src/BuildingBlocks, src, tests, etc.) are documented.
    ensure_parent_readmes(root, all_rel_dirs, overwrite=args.overwrite_readmes, dry_run=args.dry_run)
    add_readme(root, "src/BuildingBlocks", folder_readme("BuildingBlocks", "BuildingBlocks", "Reusable technical capabilities grouped by architectural family."), overwrite=args.overwrite_readmes, dry_run=args.dry_run)
    if not args.no_tests:
        add_readme(root, "tests/BuildingBlocks", folder_readme("BuildingBlocks tests", "BuildingBlocks tests", "Capability-specific automated tests. Keep test categories focused and avoid one test project referencing every production package."), overwrite=args.overwrite_readmes, dry_run=args.dry_run)

    project_count = len(project_paths)
    folder_count = len(all_rel_dirs)
    print("\nScaffold summary")
    print(f"  Profile             : {args.profile}")
    print(f"  Capabilities        : {len(selected_caps)}")
    print(f"  Production/tooling  : {len(project_records)}")
    print(f"  Hosts               : {len(host_records)}")
    print(f"  Reference module    : {len(module_records)}")
    print(f"  Project shells      : {project_count}")
    print(f"  Documented folders  : {folder_count} (plus parent directories)")
    print(f"  Target framework    : {args.target_framework}")
    print(f"  Solution            : {'disabled' if args.no_solution else args.solution}")
    print("  Source files         : 0 (.cs files are intentionally not generated)")
    print("\nNext steps")
    print("  1. Review generated README.md files and remove optional projects you will not implement.")
    print("  2. Add package pins to Directory.Packages.props for selected implementations only.")
    print("  3. Add implementation files and tests incrementally.")
    print("  4. Run dotnet restore/build after selecting and pinning actual package dependencies.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
