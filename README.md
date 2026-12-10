# Awesome-Serverless-Message-Queuing

# Top Serverless Message Queuing Ecosystem

**Curated List of SaaS Products & Open-Source GitHub Projects**  
*Focused on Managed Brokers, Durable Execution & Event-Driven Messaging*  
**Last updated: March 2026**

This repository tracks notable **SaaS platforms** and **open-source projects** for **Serverless Message Queuing**. These tools decouple producers from consumers, buffer traffic spikes, and enable asynchronous processing—without provisioning or managing broker infrastructure. The category spans traditional managed queues (SQS, Pub/Sub), HTTP-based serverless queues (Cloudflare Queues, QStash), and durable execution platforms (Inngest, Trigger.dev) that persist workflow state across steps.

**Examples** include Cloudflare Queues, Amazon SQS, Upstash QStash, RabbitMQ (CloudAMQP), Google Cloud Pub/Sub, Azure Service Bus, Inngest, Trigger.dev, Redis Streams, Apache Kafka (Confluent), and their open-source equivalents (the category leaders and notable projects).

**Open-source emphasis**: This category has a strong open-source foundation at the *broker* layer—**RabbitMQ**, **Redis Streams**, **Apache Kafka**, and **NATS** are all mature, widely deployed messaging systems. However, the *fully managed serverless* experience (per-request billing, zero infrastructure, automatic scaling to zero) is generally proprietary. Self-hosting gives you the broker; you own the operations, scaling, and monitoring. The durable execution platforms (Inngest, Trigger.dev) also offer self-hosting options, but with caveats around managed compute and checkpoint features.

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.

## Table of Contents
- [SaaS/Hosted Platforms](#saas-hosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)

## SaaS/Hosted Platforms

- **[Amazon SQS](https://aws.amazon.com/sqs/)**  
  The original managed message queue; Standard queues offer at-least-once delivery and nearly unlimited throughput, while FIFO queues guarantee ordering within message groups. Bills per 64 KB payload chunk as one request; first million requests/month free, then $0.40/million for Standard and $0.50/million for FIFO . Retention 4 days default (up to 14), messages up to 1 MiB, visibility timeout up to 12 hours .

- **[Google Cloud Pub/Sub](https://cloud.google.com/pubsub)**  
  Global pub/sub messaging with topics and subscriptions; bills by bytes rather than requests—first 10 GiB/month free, then $40/TiB. Minimum 1 KB assessed per request (batch small messages). Subscriptions retain messages 7 days default (up to 31), ack deadline 10 seconds default (up to 600), dead-letter topics after 5–100 attempts .

- **[Azure Service Bus](https://azure.microsoft.com/en-us/products/service-bus)**  
  Enterprise message broker with queues, topics, and sessions; supports AMQP 1.0 and JMS, with native batch receive and per-message settle (complete/abandon/deadLetter) . Lock duration visibility model; suitable for ordered FIFO-style work distribution with competing consumers .

- **[Cloudflare Queues](https://developers.cloudflare.com/queues/)**  
  Durable message queue for Cloudflare Workers with at-least-once delivery, no egress fees, and native batch receive with per-message settle. Delay up to 12 hours (vs. SQS's 15 minutes), modeled on the SQS tier .

- **[Upstash QStash](https://upstash.com/qstash)**  
  HTTP-based serverless messaging with per-request pricing ($1 per 100K messages, each retry counts as a message). Free tier: 1,000 messages/day. Fixed 1M plan at $180/month for 1M messages/day and 1 TB bandwidth . Supports topics, schedules, and URL groups for fan-out; max message size 10 MB on pay-as-you-go .

- **[Inngest](https://www.inngest.com/)**  
  Durable execution engine that runs event-driven functions on your existing serverless endpoints (Vercel, Lambda, Cloudflare). Functions are split into steps; the runtime persists progress and retries from the failed step. You operate the compute; Inngest handles scheduling, retries, and flow control . Hobby tier limits: 5 steps per run, 2 seconds wall time per step, ~50 KB persisted data .

- **[Trigger.dev](https://trigger.dev/)**  
  Durable execution platform with managed task runtime on Cloud (or self-hosted with Apache 2.0 containers). Uses CRIU checkpointing for long waits—compute billing stops after 5 seconds for time waits, and concurrency slots release after 60 seconds . Includes realtime streams, named queues with per-queue concurrency, and OpenTelemetry traces .

- **[CloudAMQP (RabbitMQ)](https://www.cloudamqp.com/)**  
  Managed RabbitMQ and LavinMQ hosting. Shared plans start free (1M messages/month, 20 connections); dedicated single-node from $49/month (4 GB storage, 2.5k connections, 5k queues); multi-AZ clusters from $147/month . RabbitMQ dedicated plans start at $50/month for 500 msg/s throughput, scaling to $5,499/month for 400k msg/s .

- **[Confluent Cloud (Apache Kafka)](https://www.confluent.io/)**  
  Managed Kafka with pay-as-you-go billing via Confluent Consumption Units (CCUs) at $0.01/CCU on cloud marketplaces; usage-based commitments available for discounts . Not a pure serverless queue—Kafka is a distributed log with partition-based parallelism and long retention, suited for high-throughput event streaming rather than per-request job queuing.

## Open-Source GitHub Projects

- **[RabbitMQ](https://github.com/rabbitmq/rabbitmq-server)**  
  The most widely deployed open-source message broker (MPL 2.0). Supports queues, topics, exchanges, and multiple protocols (AMQP, MQTT, STOMP). CloudAMQP's managed offerings are built on RabbitMQ (and LavinMQ). Self-hosting gives you the broker; you manage clustering, quorum queues, and monitoring .

- **[Redis Streams](https://github.com/redis/redis)**  
  Built into Redis (source-available under RSALv2/SSPLv1); provides a lightweight message broker with consumer groups, message persistence, acknowledgment (`XACK`), and replay from any retained ID . Sub-millisecond latency and low operational complexity, especially if Redis is already deployed. Trade-off vs. Kafka: parallelism requires manual sharding across streams (Kafka partitions automatically), and retention is memory-bound . Delivery is at-least-once; consumers must handle deduplication .

- **[Apache Kafka](https://github.com/apache/kafka)**  
  Distributed event streaming platform (Apache 2.0) with partition-based parallelism, disk-based retention, and exactly-once semantics (transactional producers). The gold standard for high-throughput, long-retention event streaming. Operational complexity is high (brokers, ZooKeeper/KRaft, partition management); Confluent Cloud abstracts this at a cost .

- **[NATS](https://github.com/nats-io/nats-server)**  
  Lightweight pub/sub and streaming messaging (Apache 2.0) with sub-millisecond latency. JetStream adds persistence, at-least-once delivery, and consumer groups. Lower operational overhead than Kafka for many microservice messaging patterns.

### Additional Strong Open-Source Options

- **LavinMQ** — Open-source message broker (Apache 2.0) written in Crystal, compatible with AMQP 0-9-1; CloudAMQP offers managed LavinMQ alongside RabbitMQ, with shared plans starting free .
- **ActiveMQ Artemis** — Open-source multi-protocol broker (Apache 2.0) supporting AMQP, MQTT, STOMP, and OpenWire; AWS offers it via Amazon MQ .
- **jqueue** — Storage-agnostic Python job queue (PyPI, 2026) using object storage (S3/GCS) with compare-and-set semantics for exactly-once delivery; no broker required, ~1–100 ops/sec throughput . Not a general-purpose message broker, but a lightweight pattern for low-throughput job queuing without infrastructure.

**Frameworks for building custom systems**: For a **general-purpose managed queue without SaaS**, **RabbitMQ** is the default open-source choice (mature, multi-protocol, managed hosting available via CloudAMQP) . For **lightweight event-driven microservices** where Redis is already deployed, **Redis Streams** provides persistence and consumer groups with minimal operational overhead . For **high-throughput, long-retention event streaming**, **Apache Kafka** is the standard, at the cost of operational complexity . For **durable execution with self-hosting**, **Inngest** (runs on your infra) and **Trigger.dev** (Apache 2.0 containers, but checkpoints are Cloud-only) are options—neither provides the full managed experience without the vendor's cloud .

## How to Contribute

1. Fork the repo.
2. Add/edit entries in `README.md` (follow existing format).
3. Include: name, link, 1–2 sentence description, and whether it's SaaS or open-source.
4. Submit PR with a short explanation.

Star the repo if you find it useful!

## Disclaimer

- This is a **community-curated** list — not exhaustive and not an endorsement.
- **Category boundaries are blurry**: Traditional queues (SQS, RabbitMQ), pub/sub buses (Pub/Sub, Service Bus topics), event streaming logs (Kafka, Redis Streams), and durable execution platforms (Inngest, Trigger.dev) solve different problems. A queue delivers one message to one consumer; a pub/sub topic fans out to every subscriber; a log retains an ordered history for replay; a durable execution platform persists workflow state across steps .
- **Open-source gives you the broker, not the managed experience**: Self-hosting RabbitMQ, Kafka, or Redis Streams requires you to manage clustering, monitoring, upgrades, and scaling. The "serverless" convenience (per-request billing, zero ops) is proprietary to the managed offerings.
- **Billing units differ significantly**: SQS charges per 64 KB request chunk , Pub/Sub charges per byte with a 1 KB minimum , QStash charges per delivery attempt including retries , and durable execution platforms charge by compute seconds or step executions . The cheapest option depends entirely on message size, volume, and retry behavior.
- **Self-hosting durable execution has gaps**: Trigger.dev self-hosting uses Apache 2.0 containers, but checkpoints, warm starts, auto-scaling, and dedicated support remain Cloud-only . Inngest runs on your infrastructure, but you still rely on Inngest's control plane for scheduling and flow control .

---

**Made for backend developers, platform engineers, and architects evaluating serverless messaging and durable execution options.**  
Let's make message queuing more open, cost-predictable, and honestly scoped.
