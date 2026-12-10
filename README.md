# Awesome Serverless Message Queuing

<p align="center">
  <a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-✔-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a>
  <a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>
  <a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>
  <img src="https://img.shields.io/github/stars/ishandutta2007/Awesome-Serverless-Message-Queuing?style=flat-square&logo=github" alt="Stars"/>
  <img src="https://img.shields.io/github/forks/ishandutta2007/Awesome-Serverless-Message-Queuing?style=flat-square&logo=github" alt="Forks"/>
  <img src="https://img.shields.io/github/issues/ishandutta2007/Awesome-Serverless-Message-Queuing?style=flat-square&logo=github" alt="Issues"/>
  <img src="https://img.shields.io/github/last-commit/ishandutta2007/Awesome-Serverless-Message-Queuing?style=flat-square&logo=github" alt="Last Commit"/>
  <img src="https://img.shields.io/github/license/ishandutta2007/Awesome-Serverless-Message-Queuing?style=flat-square" alt="License"/>
</p>

<p align="center">
  <img src="assets/banner.svg" alt="Awesome Serverless Message Queuing Banner" width="100%"/>
</p>

---

## 📊 Sector Overview & Market Dynamics

The **serverless message queuing & durable execution market** is estimated at **$8–12B annually** (2024–2025), growing at ~25% CAGR driven by cloud-native adoption, event-driven architectures, and the shift from VM-based to function-based compute. The sector is **moderately fragmented**: cloud hyperscalers (AWS SQS/SNS, Google Pub/Sub, Azure Service Bus) dominate enterprise volume, while a vibrant tier of specialized serverless-first platforms (Cloudflare Queues, Upstash QStash, Inngest, Trigger.dev) captures developer mindshare and greenfield workloads. No single vendor holds a winner-take-all position; multi-cloud strategies and protocol-level interoperability (AMQP, MQTT, HTTP, Kafka) keep switching costs manageable.

---

## ☁️ SaaS / Hosted Platforms

| # | Product | Category | Pricing (Starting Tier) | Free Tier / Trial | Company Size (Revenue / Valuation) | Description |
|---|---------|----------|------------------------|-------------------|-----------------------------------|-------------|
| 1 | **Amazon SQS** | Managed Queue | **$0.40/million requests** (Standard), $0.50/million (FIFO) — per 64 KB chunk | **1M requests/month free** (forever), then pay-as-you-go | **AWS: ~$100B+ annual cloud revenue** (Amazon valuation ~$1.9T) | The original managed message queue; Standard queues offer at-least-once delivery and nearly unlimited throughput, FIFO guarantees ordering within message groups. Retention 4–14 days, messages up to 1 MiB, visibility timeout up to 12 hours. |
| 2 | **Google Cloud Pub/Sub** | Pub/Sub Messaging | **$40/TiB** (after 10 GiB/month free), minimum 1 KB assessed per request | **10 GiB/month free** (forever), then $40/TiB | **Google Cloud: ~$43B annual revenue** (Alphabet valuation ~$2.1T) | Global pub/sub with topics/subscriptions; bills by bytes not requests. Subscriptions retain 7–31 days, ack deadline 10–600s, dead-letter topics after 5–100 attempts. |
| 3 | **Azure Service Bus** | Enterprise Message Broker | **~$0.05/million ops** (Basic), **$0.80/million ops** (Standard), **$10.40/month** (Premium base) | **Free tier**: 1M ops/month (Basic), 12.5M ops/month (Standard trial) | **Microsoft Intelligent Cloud: ~$100B+ annual revenue** (Microsoft valuation ~$3.1T) | Enterprise broker with queues, topics, sessions; AMQP 1.0 & JMS, batch receive, per-message settle. Competing consumers, ordered FIFO-style work distribution. |
| 4 | **Confluent Cloud (Apache Kafka)** | Managed Event Streaming | **$0.01/CCU** (Consumption Unit) on cloud marketplaces; ~$0.11/GB in + $0.10/GB out | **Free trial**: 30 days, up to $400 credits | **Confluent: ~$950M ARR (2024)**, valuation ~$7B | Managed Kafka with CCU-based billing. Partition-based parallelism, long retention, exactly-once semantics. Suited for high-throughput event streaming, not per-request job queuing. |
| 5 | **Cloudflare Queues** | Serverless Queue (Workers) | **$0.40/million operations** + $0.60/GB egress (no egress fees within Cloudflare) | **1M ops/month free** (forever on Workers Paid plan) | **Cloudflare: ~$1.3B ARR (2024)**, valuation ~$30B | Durable queue for Cloudflare Workers with at-least-once delivery, native batch receive, per-message settle. Delay up to 12 hours (vs SQS 15 min). |
| 6 | **Upstash QStash** | HTTP Serverless Messaging | **$1/100K messages** (pay-as-you-go), **$180/month** for 1M messages/day + 1 TB bandwidth | **1,000 messages/day free** (forever), retries count as messages | **Upstash: ~$10–20M ARR (est.)**, Seed/Series A (~$50–100M valuation) | HTTP-based serverless messaging with topics, schedules, URL groups for fan-out. Max 10 MB message size on pay-as-you-go. |
| 7 | **Inngest** | Durable Execution | **Hobby: Free** (5 steps/run, 2s wall time/step, ~50 KB persisted), **Pro: $29/month** + usage | **Hobby tier free forever** (limits above), no trial expiry | **Inngest: ~$5–15M ARR (est.)**, Series A (~$100M+ valuation) | Durable execution engine running event-driven functions on your serverless endpoints (Vercel, Lambda, Cloudflare). Steps persisted, retries from failed step. |
| 8 | **Trigger.dev** | Durable Execution | **Cloud: $10/month** (10K task runs), **Pro: $50/month** (100K), **Enterprise: custom** | **Free tier: 100 task runs/month** (forever), self-hosted OSS (Apache 2.0) | **Trigger.dev: ~$3–10M ARR (est.)**, Series A (~$50–100M valuation) | Durable execution with managed task runtime. CRIU checkpointing for long waits—compute billing stops after 5s, concurrency slots release after 60s. Realtime streams, named queues, OpenTelemetry. |
| 9 | **CloudAMQP (RabbitMQ / LavinMQ)** | Managed RabbitMQ | **Free shared**: 1M msgs/month, 20 connections; **Dedicated: $49/month** (4 GB, 2.5K conn), **RabbitMQ dedicated: $50/month** (500 msg/s) | **Free shared plan forever**: 1M msgs/month, 20 connections | **CloudAMQP (84codes): ~$10–20M ARR (est.)**, private (~$50–100M valuation) | Managed RabbitMQ & LavinMQ hosting. Shared plans free, dedicated single-node from $49/mo, multi-AZ clusters from $147/mo. RabbitMQ plans scale to 400K msg/s at $5,499/mo. |

> **Sorting**: By company size (revenue/valuation) descending — Hyperscalers first, then specialized platforms.

---

## 📦 Open-Source GitHub Projects

| GitHub_Stars | Project | Category | Description |
|-------|---------|----------|-------------|
| [![Redis Stars](https://img.shields.io/github/stars/redis/redis?style=social&label=★&color=white)](https://github.com/redis/redis/stargazers) | **[Redis](https://github.com/redis/redis)** (77,992 ⭐) | In-Memory Data Store + Streams | Built-in Streams provide lightweight message broker with consumer groups, persistence, `XACK`, replay from any ID. Sub-ms latency, low ops complexity if Redis already deployed. Trade-off vs Kafka: manual sharding, memory-bound retention. At-least-once delivery. |
| [![Apache Airflow Stars](https://img.shields.io/github/stars/apache/airflow?style=social&label=★&color=white)](https://github.com/apache/airflow/stargazers) | **[Apache Airflow](https://github.com/apache/airflow)** (47,885 ⭐) | Workflow Orchestration | DAG-based workflow platform with rich scheduler, operators, and UI. Not a message broker but often used for durable execution patterns. Extensive provider ecosystem. |
| [![Valkey Stars](https://img.shields.io/github/stars/valkey-io/valkey?style=social&label=★&color=white)](https://github.com/valkey-io/valkey/stargazers) | **[Valkey](https://github.com/valkey-io/valkey)** (28,094 ⭐) | Redis Fork + Streams | Community-driven fork of Redis (BSD-3), fully open governance. Drop-in replacement with Streams support. Backed by AWS, Google, Oracle, others. |
| [![Apache Kafka Stars](https://img.shields.io/github/stars/apache/kafka?style=social&label=★&color=white)](https://github.com/apache/kafka/stargazers) | **[Apache Kafka](https://github.com/apache/kafka)** (34,463 ⭐) | Distributed Event Streaming | Partition-based parallelism, disk-based retention, exactly-once semantics (transactional producers). Gold standard for high-throughput, long-retention streaming. High operational complexity (KRaft, partitions). |
| [![Prefect Stars](https://img.shields.io/github/stars/prefecthq/prefect?style=social&label=★&color=white)](https://github.com/prefecthq/prefect/stargazers) | **[Prefect](https://github.com/prefecthq/prefect)** (24,310 ⭐) | Workflow Orchestration / Durable Execution | Python-native workflow orchestration with observability, retries, scheduling. Prefect Cloud adds managed infrastructure. Hybrid execution model. |
| [![Temporal Stars](https://img.shields.io/github/stars/temporalio/temporal?style=social&label=★&color=white)](https://github.com/temporalio/temporal/stargazers) | **[Temporal](https://github.com/temporalio/temporal)** (25,000 ⭐) | Durable Execution Platform | Workflow-as-code with automatic retries, timeouts, visibility. Long-running workflows, signals, queries. Self-hosted or Temporal Cloud. Strong consistency guarantees. |
| [![Apache RocketMQ Stars](https://img.shields.io/github/stars/apache/rocketmq?style=social&label=★&color=white)](https://github.com/apache/rocketmq/stargazers) | **[Apache RocketMQ](https://github.com/apache/rocketmq)** (22,667 ⭐) | Distributed Messaging/Streaming | Low-latency, high-throughput messaging with transactional messages, scheduled/delayed messages, message tracing. Widely used in Chinese tech giants. |
| [![NATS Stars](https://img.shields.io/github/stars/nats-io/nats-server?style=social&label=★&color=white)](https://github.com/nats-io/nats-server/stargazers) | **[NATS](https://github.com/nats-io/nats-server)** (21,414 ⭐) | Lightweight Pub/Sub + Streaming | Sub-ms latency, JetStream adds persistence, at-least-once, consumer groups. Lower ops overhead than Kafka for microservice messaging. |
| [![EMQX Stars](https://img.shields.io/github/stars/emqx/emqx?style=social&label=★&color=white)](https://github.com/emqx/emqx/stargazers) | **[EMQX](https://github.com/emqx/emqx)** (17,000 ⭐) | MQTT Broker + Messaging | Scalable MQTT 5.0/3.1.1 broker with rule engine, data bridging. 100M+ concurrent connections benchmarked. IoT-focused but general pub/sub. |
| [![Trigger.dev Stars](https://img.shields.io/github/stars/triggerdotdev/trigger.dev?style=social&label=★&color=white)](https://github.com/triggerdotdev/trigger.dev/stargazers) | **[Trigger.dev](https://github.com/triggerdotdev/trigger.dev)** (16,937 ⭐) | Durable Execution (Self-Hostable) | CRIU checkpointing, realtime streams, named queues, OpenTelemetry. Self-hosted Apache 2.0, checkpoints Cloud-only. |
| [![Dagster Stars](https://img.shields.io/github/stars/dagster-io/dagster?style=social&label=★&color=white)](https://github.com/dagster-io/dagster/stargazers) | **[Dagster](https://github.com/dagster-io/dagster)** (16,531 ⭐) | Data Orchestration / Durable Execution | Asset-based orchestration with software-defined assets, type checking, partitioning. Dagster Cloud for managed. |
| [![Apache Pulsar Stars](https://img.shields.io/github/stars/apache/pulsar?style=social&label=★&color=white)](https://github.com/apache/pulsar/stargazers) | **[Apache Pulsar](https://github.com/apache/pulsar)** (15,377 ⭐) | Cloud-Native Messaging/Streaming | Tiered storage, geo-replication, multi-tenancy, Functions (lightweight compute). Separation of compute/storage. |
| [![RabbitMQ Stars](https://img.shields.io/github/stars/rabbitmq/rabbitmq-server?style=social&label=★&color=white)](https://github.com/rabbitmq/rabbitmq-server/stargazers) | **[RabbitMQ](https://github.com/rabbitmq/rabbitmq-server)** (14,006 ⭐) | Message Broker (AMQP) | Most widely deployed open-source broker (MPL 2.0). Queues, topics, exchanges, multiple protocols (AMQP, MQTT, STOMP). Quorum queues for HA. CloudAMQP's managed offerings built on it. |
| [![Inngest Stars](https://img.shields.io/github/stars/inngest/inngest?style=social&label=★&color=white)](https://github.com/inngest/inngest/stargazers) | **[Inngest](https://github.com/inngest/inngest)** (6,117 ⭐) | Durable Execution (Self-Hostable) | Runs on your infra, control plane managed. Steps persisted, retries from failure. Hobby limits: 5 steps/run, 2s/step. |
| [![Zeebe Stars](https://img.shields.io/github/stars/zeebe-io/zeebe?style=social&label=★&color=white)](https://github.com/zeebe-io/zeebe/stargazers) | **[Zeebe](https://github.com/zeebe-io/zeebe)** (4,378 ⭐) | Workflow Engine (BPMN) | Camunda's cloud-native workflow engine. BPMN-based, horizontal scalability, exporter for observability. |
| [![Knative Eventing Stars](https://img.shields.io/github/stars/knative/eventing?style=social&label=★&color=white)](https://github.com/knative/eventing/stargazers) | **[Knative Eventing](https://github.com/knative/eventing)** (1,564 ⭐) | Event-Driven on Kubernetes | Serverless eventing on K8s: brokers, triggers, sources, sinks. CloudEvents spec. Part of Knative ecosystem. |
| [![CloudAMQP LavinMQ Stars](https://img.shields.io/github/stars/cloudamqp/lavinmq?style=social&label=★&color=white)](https://github.com/cloudamqp/lavinmq/stargazers) | **[LavinMQ](https://github.com/cloudamqp/lavinmq)** (1,048 ⭐) | Message Broker (AMQP, Crystal) | Open-source broker (Apache 2.0) in Crystal, AMQP 0-9-1 compatible. CloudAMQP offers managed LavinMQ alongside RabbitMQ. |
| [![Apache ActiveMQ Artemis Stars](https://img.shields.io/github/stars/apache/activemq-artemis?style=social&label=★&color=white)](https://github.com/apache/activemq-artemis/stargazers) | **[ActiveMQ Artemis](https://github.com/apache/activemq-artemis)** (1,078 ⭐) | Multi-Protocol Broker | Apache 2.0, supports AMQP, MQTT, STOMP, OpenWire. AWS offers via Amazon MQ. High performance, clustering. |
| [![HStreamDB Stars](https://img.shields.io/github/stars/hstreamdb/hstream?style=social&label=★&color=white)](https://github.com/hstreamdb/hstream/stargazers) | **[HStreamDB](https://github.com/hstreamdb/hstream)** (722 ⭐) | Streaming Database | SQL-based stream processing, persistent storage, Kafka-compatible. Built on Raft consensus. |

> **Sorting**: By GitHub_Stars descending. Badges link to each repo's stargazers page. `style=social` and `color=white` per requirements.

---

### Additional Strong Open-Source Options

- **jqueue** — Storage-agnostic Python job queue (2026) using object storage (S3/GCS) with compare-and-set for exactly-once delivery; no broker required, ~1–100 ops/sec. Lightweight pattern for low-throughput job queuing without infrastructure.
- **Dragonfly** — Redis-compatible in-memory datastore (multi-threaded, ~3x throughput), supports Streams. Modern alternative to Redis.

---

## 🤝 How to Contribute

1. **Fork** the repo.
2. **Add/edit entries** in `README.md` (follow existing format).
3. **Include**: name, link, 1–2 sentence description, SaaS or open-source, pricing/free tier (for SaaS), GitHub_Stars (for OSS).
4. **Submit PR** with a short explanation.

⭐ **Star the repo** if you find it useful!

---

## ⚠️ Disclaimer

- This is a **community-curated** list — not exhaustive and not an endorsement.
- **Category boundaries are blurry**: Traditional queues (SQS, RabbitMQ), pub/sub buses (Pub/Sub, Service Bus topics), event streaming logs (Kafka, Redis Streams), and durable execution platforms (Inngest, Trigger.dev) solve different problems. A queue delivers one message to one consumer; a pub/sub topic fans out to every subscriber; a log retains an ordered history for replay; a durable execution platform persists workflow state across steps.
- **Open-source gives you the broker, not the managed experience**: Self-hosting RabbitMQ, Kafka, or Redis Streams requires you to manage clustering, monitoring, upgrades, and scaling. The "serverless" convenience (per-request billing, zero ops) is proprietary to the managed offerings.
- **Billing units differ significantly**: SQS charges per 64 KB request chunk, Pub/Sub charges per byte with a 1 KB minimum, QStash charges per delivery attempt including retries, and durable execution platforms charge by compute seconds or step executions. The cheapest option depends entirely on message size, volume, and retry behavior.
- **Self-hosting durable execution has gaps**: Trigger.dev self-hosting uses Apache 2.0 containers, but checkpoints, warm starts, auto-scaling, and dedicated support remain Cloud-only. Inngest runs on your infrastructure, but you still rely on Inngest's control plane for scheduling and flow control.

---

## 🙏 Support

Thank you for checking out **Awesome Serverless Message Queuing**! 🎉

If this list helped you discover a new tool, compare options, or save research time — please consider:

- ⭐ **Starring** this repository
- 🍴 **Forking** to create your own curated list
- 🔗 **Sharing** with colleagues or on social media
- ☕ **Buying me a coffee** via [GitHub Sponsors](https://github.com/sponsors/ishandutta2007) — every contribution helps maintain and expand this resource!

Your support keeps this list fresh, accurate, and growing. 🚀

---

## 📈 Star History

[![Star History Chart](https://star-history.dera.page/svg?repos=ishandutta2007/Awesome-Serverless-Message-Queuing&type=date&legend=top-left)](https://star-history.dera.page/#ishandutta2007/Awesome-Serverless-Message-Queuing&type=date&legend=top-left)
[![Star History Chart](https://www.star-history.com/svg?repos=ishandutta2007/Awesome-Serverless-Message-Queuing&type=date&legend=top-left)](https://www.star-history.com/#ishandutta2007/Awesome-Serverless-Message-Queuing&type=date&legend=top-left)

---

**Made for backend developers, platform engineers, and architects evaluating serverless messaging and durable execution options.**  
Let's make message queuing more open, cost-predictable, and honestly scoped. 💪
