# scripts/catalog_domain2.py
# Domain 2: Design Resilient Architectures (14 Single-Choice Topics x 4 Sets = 56 SC + 12 MC = 68 Questions)
# SAA-C03 Domain 2 represents ~26% of the exam (17 of 65 questions per set = 26.2%).
# Notice: Topics 21, 34, and 36 are implemented as Multi-Choice questions in multichoice_catalog.py.

domain2_topics = [
    # -------------------------------------------------------------------------
    # 22. AWS Backup Centralized Multi-Account Data Protection & Vault Lock
    # -------------------------------------------------------------------------
    {
        "id": 22,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["AWS Backup", "Amazon EBS", "Amazon RDS"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Centralized Organizations Backup & Cross-Region Copy",
                "scenario": "An enterprise operates 50 AWS accounts inside AWS Organizations. The operations director needs an automated backup strategy protecting Amazon RDS databases, EBS volumes, and EFS file systems uniformly across accounts while replicating backups to us-west-2 for regional disaster recovery with minimal scripting.",
                "question": "Which backup architecture meets these enterprise resilience goals with the least operational overhead?",
                "correct": "Apply AWS Organizations Backup Policies centrally with cross-Region copy actions targeting us-west-2 backup vaults.",
                "distractors": [
                    ("Schedule custom Python Boto3 scripts on EC2 instances inside every member account to trigger and copy manual snapshots.", "Running bespoke cron scripts across 50 accounts creates heavy maintenance toil, silent failure risks, and fragmented audit trails."),
                    ("Use Amazon Data Lifecycle Manager (Amazon DLM) in each account to schedule snapshots across RDS, EFS, and EBS volumes.", "Amazon DLM supports EBS volumes and EBS-backed AMIs only; it cannot protect Amazon RDS databases or Amazon EFS file systems."),
                    ("Run an AWS Lambda function nightly to assume cross-account roles and export database dumps into S3 buckets.", "Custom Lambda exports exceed execution limits on large databases, miss EFS POSIX backups, and lack unified snapshot retention governance.")
                ],
                "why": "AWS Backup integrates natively with AWS Organizations so a centralized policy enforces automated snapshots, retention lifecycles, and cross-Region copies for EBS, RDS, EFS, DynamoDB, and S3 across every member account.",
                "summary": "AWS Organizations Backup Policies orchestrate cross-service backups and cross-Region DR copies centrally without custom scripting.",
                "doc": "https://docs.aws.amazon.com/aws-backup/latest/devguide/what-is-backup.html",
                "cheat": ["AWS Backup + Organizations: Centralized policies across RDS, EBS, EFS, DynamoDB, FSx, S3.", "Supports automated cross-Region and cross-account vault copies."]
            },
            {
                "examSet": "set-2",
                "title": "WORM Ransomware Defense via AWS Backup Vault Lock",
                "scenario": "A brokerage firm must harden critical database and storage backups against ransomware and malicious insiders. Regulatory rules mandate that once created, backups cannot be deleted or have retention shortened by any user—including the AWS account root user—for 7 years.",
                "question": "Which data protection configuration enforces immutable backup retention against every administrator?",
                "correct": "Turn on AWS Backup Vault Lock in Compliance mode specifying a 7-year minimum retention period on the backup vault.",
                "distractors": [
                    ("Create an Amazon S3 archive bucket protected by a bucket policy explicitly denying s3:DeleteObject for all IAM roles.", "Standard S3 bucket policies without S3 Object Lock Compliance mode can be removed or edited by administrative users or the root account."),
                    ("Configure KMS key policies to restrict ScheduleKeyDeletion permissions across all IAM administrator roles in the account.", "Restricting KMS key deletion stops cryptographic key removal, yet attackers can still delete the underlying un-locked snapshots directly."),
                    ("Attach Amazon CloudWatch metric alarms to CloudTrail DeleteRecoveryPoint events alerting security operations via Amazon SNS.", "CloudWatch SNS notifications warn staff only after recovery points have already been permanently destroyed.")
                ],
                "why": "AWS Backup Vault Lock in Compliance mode locks backup retention in Write Once, Read Many (WORM) state after the cooling-off window, preventing deletion or shortening even by the AWS account root user.",
                "summary": "AWS Backup Vault Lock Compliance mode enforces immutable WORM retention on recovery points against all principals including root.",
                "doc": "https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html",
                "cheat": ["Backup Vault Lock Compliance mode: Immutable WORM retention even against the root account after the grace period."]
            },
            {
                "examSet": "set-3",
                "title": "Continuous Backup Compliance Auditing with Audit Manager",
                "scenario": "A healthcare provider must demonstrate continuous compliance across its AWS accounts to federal auditors. Compliance staff require automated daily reports proving which Amazon EC2 instances and RDS databases match approved backup frequency and retention schedules.",
                "question": "Which AWS feature provides continuous backup policy evaluation and audit reporting?",
                "correct": "Configure AWS Backup Audit Manager with compliance frameworks and automated daily S3 report delivery.",
                "distractors": [
                    ("Enable AWS Trusted Advisor Fault Tolerance summary notifications sent weekly across all AWS Organizations accounts.", "Trusted Advisor provides basic point-in-time advisories rather than customizable daily compliance frameworks tracking RDS and EC2 backup rules."),
                    ("Run daily Amazon Athena queries against CloudTrail management logs counting missing CreateSnapshot events per account.", "Searching historical logs for absent API events fails to inspect backup vault encryption, cross-region copy adherence, or retention durations."),
                    ("Attach an AWS Config rule running Systems Manager commands inside EC2 instances to verify local crontab backup jobs.", "Inspecting guest OS cron jobs ignores AWS Backup vault recovery points and cannot evaluate managed Amazon RDS instances.")
                ],
                "why": "AWS Backup Audit Manager evaluates resource protection continuously against built-in or customized frameworks (frequency, retention, KMS encryption, Vault Lock) and publishes daily audit reports automatically.",
                "summary": "AWS Backup Audit Manager evaluates backup posture continuously and automates compliance report generation.",
                "doc": "https://docs.aws.amazon.com/aws-backup/latest/devguide/audit-manager.html",
                "cheat": ["Backup Audit Manager audits backup coverage, minimum retention, encryption, and cross-Region copy rules automatically."]
            },
            {
                "examSet": "set-4",
                "title": "Hourly Backup Replication Meeting Strict 1-Hour RPO",
                "scenario": "A billing application runs on EC2 with EBS volumes and Amazon RDS PostgreSQL in us-east-1. Disaster recovery requirements dictate a maximum Recovery Point Objective (RPO) of 1 hour and Recovery Time Objective (RTO) of 2 hours in us-west-2 with low operational complexity.",
                "question": "Which disaster recovery workflow achieves the 1-hour RPO cleanly without managing replication servers?",
                "correct": "Create an AWS Backup plan taking hourly EBS and RDS backups with automated cross-Region copy to a us-west-2 vault.",
                "distractors": [
                    ("Schedule daily RDS snapshots exported to S3 alongside 6-hour AWS DataSync replication jobs into us-west-2.", "Daily backups with 6-hour sync windows violate the strict 1-hour RPO mandate and require complex manual restore orchestration."),
                    ("Deploy the billing platform across active-active EKS clusters in both Regions using synchronous database dual writes.", "Dual-write multi-region Kubernetes architecture incurs massive cost and distributed consistency complexity far beyond a 2-hour RTO."),
                    ("Run self-managed PostgreSQL on EC2 using AWS DMS continuous CDC streams into another EC2 host in us-west-2.", "Self-hosting PostgreSQL on EC2 adds OS patching, clustering, and DMS replication instance management over native AWS Backup.")
                ],
                "why": "AWS Backup supports backup frequencies as fast as hourly (or continuous PITR where supported) and natively replicates encrypted recovery points into us-west-2 automatically, meeting the 1-hour RPO and 2-hour RTO comfortably.",
                "summary": "AWS Backup hourly backup plans with cross-Region copy deliver 1-hour RPO disaster recovery across EBS and RDS effortlessly.",
                "doc": "https://docs.aws.amazon.com/aws-backup/latest/devguide/creating-a-backup-plan.html",
                "cheat": ["AWS Backup minimum scheduled frequency is 1 hour (plus continuous backup / PITR for supported RDS/S3/DynamoDB engines)."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 23. SNS + SQS Fan-Out & Subscription Filter Policies
    # -------------------------------------------------------------------------
    {
        "id": 23,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon SNS", "Amazon SQS", "Microservices"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "SNS + SQS Fan-Out Architecture for Order Events",
                "scenario": "An e-commerce checkout API emits order confirmation events needed by three independent backend consumers: Fraud Check, Warehouse Fulfillment, and Customer Emailing. Adding future downstream services must require zero updates to the checkout API codebase.",
                "question": "Which messaging architecture decouples the checkout producer while supporting extensible parallel delivery?",
                "correct": "Route events via an Amazon SNS topic with three separate subscribing SQS queues.",
                "distractors": [
                    ("Deploy one shared Amazon SQS queue polled concurrently by all three downstream worker fleets for every order event.", "SQS competing consumers distribute each message to only one worker, preventing the other two microservices from receiving a copy."),
                    ("Configure Amazon Data Firehose writing order events into Amazon Aurora for periodic consumer SELECT polling.", "Routing microservice messages through Data Firehose into relational tables creates minute-scale batch latency and database polling contention."),
                    ("Run three AWS Lambda consumer functions sequentially via synchronous AWS Step Functions retries on every event.", "Synchronous Step Functions orchestration couples upstream checkout latency to downstream timeouts unless paired with decoupled queues.")
                ],
                "why": "Using the SNS-to-SQS Fan-Out pattern broadcasts each checkout message across every subscribed SQS queue asynchronously, buffering spikes independently per microservice while enabling seamless future subscriptions.",
                "summary": "The SNS + SQS Fan-Out pattern pushes a single published event reliably to independent SQS queue buffers per microservice.",
                "doc": "https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscribers.html",
                "cheat": ["SNS = Pub/Sub broadcast.", "Subscribed SQS queues = Durable parallel buffers; no single consumer blocks others."]
            },
            {
                "examSet": "set-2",
                "title": "Selective Message Routing via SNS Filter Policies",
                "scenario": "A fintech service publishes payment events onto an Amazon SNS topic. An Anti-Money-Laundering (AML) SQS queue must receive only transactions exceeding $10,000, while an Accounting SQS queue receives all payments—without writing application router code.",
                "question": "Which Amazon SNS feature routes high-value transactions selectively at the topic subscription layer?",
                "correct": "Apply an Amazon SNS Subscription Filter Policy with numeric rule amount > 10000 on the AML SQS subscription.",
                "distractors": [
                    ("Run consumer worker polling across the full queue stream to drop messages under $10,000 inside application logic.", "Filtering in consumer workers wastes EC2/Lambda compute, incurs SQS API charges, and requires maintaining filtering code manually."),
                    ("Replace Amazon SNS with an Amazon SQS FIFO queue configured with custom MessageGroupId routing labels.", "SQS MessageGroupId enforces strict ordering per key; SQS queues cannot filter or duplicate events selectively across subscribers."),
                    ("Attach an S3 Bucket Notification prefix rule splitting SNS events based on JSON transaction amount values.", "Amazon S3 Event Notifications filter strictly by object key prefixes/suffixes rather than numeric JSON attributes inside SNS messages.")
                ],
                "why": "Amazon SNS Subscription Filter Policies inspect message attributes or JSON payload fields natively, forwarding messages to a subscriber SQS queue only when filter conditions match.",
                "summary": "Amazon SNS Subscription Filter Policies filter events at the subscription layer so consumers receive solely relevant messages.",
                "doc": "https://docs.aws.amazon.com/sns/latest/dg/sns-subscription-filter-policies.html",
                "cheat": ["SNS Filter Policy: Evaluates message attributes OR JSON message body before pushing to SQS/Lambda."]
            },
            {
                "examSet": "set-3",
                "title": "Isolating Slow Consumers Across 50 Downstream Subscribers",
                "scenario": "A live sports platform distributes score updates across 50 partner analytics microservices. If one partner microservice stalls for two hours or undergoes maintenance, its backlog must never slow delivery or cause dropped events for the remaining 49 subscribers.",
                "question": "Which architecture protects healthy consumers against individual subscriber slowdowns or outages?",
                "correct": "Deploy an Amazon SNS topic fanned out to 50 isolated Amazon SQS queues (one per subscriber) for live score updates.",
                "distractors": [
                    ("Configure direct HTTPS webhook endpoints inside Amazon SNS for all 50 microservices without intermediate queues.", "If an HTTPS subscriber goes offline long enough to exhaust SNS delivery retries, unprocessed score messages are permanently discarded."),
                    ("Deploy one single-shard Amazon Kinesis Data Stream shared directly across all 50 partner microservices concurrently.", "Sharing 2 MB/sec read throughput on one Kinesis shard across 50 consumers triggers immediate HTTP 429 ReadProvisionedThroughputExceeded throttling."),
                    ("Store live score updates onto a shared Amazon EFS file lock file polled concurrently across all 50 compute clusters.", "Polling shared EFS files introduces heavy metadata lock contention and lacks retry, retention, or per-consumer progress tracking.")
                ],
                "why": "Decoupling each of the 50 microservices behind its own Amazon SQS queue retains up to 14 days of messages independently per consumer without interrupting SNS publication to the other 49 consumers.",
                "summary": "Give every fan-out subscriber a dedicated SQS queue behind an SNS topic so consumer outages isolate safely without message loss.",
                "doc": "https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscribers.html",
                "cheat": ["Direct SNS -> HTTP/Lambda drops after retry exhaustion unless backed by DLQ; SNS -> SQS buffers up to 14 days natively."]
            },
            {
                "examSet": "set-4",
                "title": "Filtering Healthcare Department Events Without Custom Routing",
                "scenario": "A hospital integration hub broadcasts patient admission events through Amazon SNS. Cardiology analytics needs only cardiology events, whereas patient billing needs all hospital departments—without modifying the admitting application.",
                "question": "Which SNS configuration filters cardiology notifications cleanly before they enter queues?",
                "correct": "Enable an SNS Subscription Filter Policy matching department=cardiology on the analytics SQS subscription.",
                "distractors": [
                    ("Attach an Amazon EventBridge Schema Registry directly onto the admitting application EC2 network interface.", "EventBridge Schema Registry stores OpenAPI/JSONSchema definitions; it does not sit inline on SNS subscriptions to filter queue payloads."),
                    ("Configure an Amazon SQS Redrive Allow Policy on the billing queue rejecting all non-cardiology messages.", "SQS Redrive Allow Policies authorize which source queues may direct poison-pill messages into a DLQ; they never filter attributes."),
                    ("Provision an AWS Glue Data Catalog classifier reading SNS HTTPS traffic to drop irrelevant cardiology payloads.", "AWS Glue Data Catalog stores analytics table metadata for S3 data lakes and cannot intercept SNS messaging topics.")
                ],
                "why": "Configuring `{\"department\": [\"cardiology\"]}` inside the Subscription Filter Policy on the analytics queue subscription ensures only matching events enqueue for cardiology workers while billing continues receiving everything.",
                "summary": "Use SNS Subscription Filter Policies (attribute or payload-body matching) to deliver department-specific streams codelessly.",
                "doc": "https://docs.aws.amazon.com/sns/latest/dg/sns-subscription-filter-policies.html",
                "cheat": ["Filter Policy default operates on MessageAttributes; set FilterPolicyScope=MessageBody to filter payload JSON directly."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 24. AWS EventBridge Content-Based Routing & SaaS Integration
    # -------------------------------------------------------------------------
    {
        "id": 24,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon EventBridge", "EventBridge Pipes", "AWS CloudTrail", "Serverless"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Content-Based Event Routing with Amazon EventBridge",
                "scenario": "An order portal emits thousands of JSON lifecycle events hourly. Cancelled events must invoke a refund Lambda, VIP orders must push into a priority SQS queue, and all events must archive to S3—managed declaratively with zero server fleet maintenance.",
                "question": "Which serverless routing service inspects JSON payload bodies declaratively to match and route events?",
                "correct": "Configure an Amazon EventBridge custom event bus with rules matching specific JSON event patterns.",
                "distractors": [
                    ("Run self-managed Apache Kafka clusters on EC2 instances writing custom Java consumer filters per routing rule.", "Managing EC2 Kafka brokers incurs continuous instance charges, ZooKeeper/KRaft upkeep, and operational patching toil."),
                    ("Deploy one shared SQS standard queue scanned continuously by a large router Lambda switching over payload strings.", "Single-queue dispatcher Lambdas waste invocations filtering irrelevant traffic and lack native declarative SaaS/S3 rules."),
                    ("Use AWS IoT Core rules engines inside private VPC subnets to evaluate order JSON structures over MQTT brokers.", "AWS IoT Core targets embedded device MQTT fleets rather than centralized enterprise microservice event buses.")
                ],
                "why": "Amazon EventBridge inspects JSON event payload attributes declaratively via rule patterns (content-based filtering) and routes matching events in parallel to Lambda, SQS, Step Functions, or S3 archive replay targets.",
                "summary": "Amazon EventBridge routes JSON events declaratively via pattern matching across AWS targets without servers or polling.",
                "doc": "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html",
                "cheat": ["EventBridge: Content-based JSON filtering, Event Replay/Archiving, 20+ AWS targets, zero infrastructure."]
            },
            {
                "examSet": "set-2",
                "title": "Automated Security Notifications on S3 Bucket Policy Edits",
                "scenario": "A security operations team must dispatch immediate alerts to a webhook endpoint whenever an engineer calls `s3:PutBucketPolicy` in any Region or account, forwarding rich principal metadata with minimal polling latency.",
                "question": "Which event-driven pipeline captures CloudTrail control-plane API modifications automatically?",
                "correct": "Create an EventBridge rule filtering AWS API Call via CloudTrail events for s3:PutBucketPolicy targeting an API Destination or Lambda.",
                "distractors": [
                    ("Enable CloudWatch Logs metric filters counting occurrences of the string PutBucketPolicy before sending basic SNS alarms.", "Metric filters track numeric counts only and strip out critical event metadata (who called it, which bucket, exact policy diff)."),
                    ("Run a Python daemon polling CloudTrail LookupEvents API every 30 seconds across all AWS accounts.", "Continuous API polling hits CloudTrail rate limits, adds up to 30-second detection gaps, and requires EC2 runtime management."),
                    ("Enable Amazon S3 Event Notifications on every corporate bucket subscribing to s3:PutObject and DeleteObject events.", "S3 Event Notifications trigger solely on object-level data events and never emit bucket-level IAM policy configuration changes.")
                ],
                "why": "AWS CloudTrail delivers management-plane API events directly onto the default Amazon EventBridge event bus within seconds, allowing rules matching `eventName: [\"PutBucketPolicy\"]` to forward complete JSON context automatically.",
                "summary": "Match CloudTrail management API calls directly inside Amazon EventBridge rules to react immediately to configuration edits.",
                "doc": "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-cloudtrail-events",
                "cheat": ["Bucket policy/IAM/EC2 launch changes arrive natively on EventBridge default bus via CloudTrail management events."]
            },
            {
                "examSet": "set-3",
                "title": "Direct Third-Party SaaS Event Ingestion with EventBridge",
                "scenario": "A customer support division must synchronize ticket updates generated inside third-party SaaS platforms (such as Zendesk or Datadog) directly into downstream AWS Lambda workflows—without writing webhook ingestion API gateways or periodic polling scripts.",
                "question": "Which managed AWS capability connects supported external SaaS providers directly into event workflows?",
                "correct": "Connect the SaaS provider through an EventBridge Partner Event Source to a partner bus.",
                "distractors": [
                    ("Launch public-facing API Gateway endpoints paired with custom webhook HMAC verifiers and SQS DLQ ingestion code.", "Maintaining custom public webhook APIs and HMAC validation duplicates work when Partner Event Sources integrate natively."),
                    ("Configure Amazon AppFlow schedules every 5 minutes polling SaaS endpoints to overwrite CSV files inside S3.", "Polling AppFlow schedules adds multi-minute latency and extracts batch files instead of real-time event triggers."),
                    ("Deploy an AWS PrivateLink interface endpoint directly inside the vendor's SaaS datacenter without internet transit.", "AWS PrivateLink connects AWS VPCs and cannot span into unpeered third-party SaaS clouds without prior AWS hosting.")
                ],
                "why": "Amazon EventBridge Partner Event Buses ingest real-time events straight from integrated SaaS vendors natively over private AWS partner integrations with zero webhook API servers to maintain.",
                "summary": "EventBridge Partner Event Sources ingest third-party SaaS events directly into AWS without managing webhook endpoints.",
                "doc": "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-saas.html",
                "cheat": ["EventBridge integrates natively with 30+ SaaS partners via Partner Event Sources (Zendesk, Datadog, Stripe, Auth0, etc.)."]
            },
            {
                "examSet": "set-4",
                "title": "Point-to-Point SQS Enrichment & Filtering via EventBridge Pipes",
                "scenario": "A logistics platform receives raw carrier shipment events in an Amazon SQS queue. Architects must filter out heartbeat records, enrich valid payloads with shipment metadata from an API Destination, and deliver transformed records to an AWS Step Functions workflow—with zero custom poller Lambda code to maintain.",
                "question": "Which serverless integration service connects the SQS source to Step Functions with built-in filtering and enrichment at the lowest operational overhead?",
                "correct": "Configure an Amazon EventBridge Pipe connecting the SQS queue source to Step Functions with filter and enrichment steps.",
                "distractors": [
                    ("Write a custom AWS Lambda poller function triggered by SQS that filters heartbeats, calls the enrichment API, and starts Step Functions.", "Maintaining a custom Lambda glue function adds code maintenance, IAM boilerplate, and error-handling logic that EventBridge Pipes replaces codelessly."),
                    ("Route all SQS messages through an Amazon Data Firehose stream with inline Lambda transformation into Step Functions.", "Amazon Data Firehose delivers buffered streams to storage/analytics targets (S3, Redshift, OpenSearch), not direct Step Functions orchestration."),
                    ("Deploy an Amazon EKS cluster running Apache Camel integration pods polling SQS continuously for message filtering.", "Operating EKS worker nodes and Apache Camel pods introduces severe cluster patching and operational overhead compared to serverless EventBridge Pipes.")
                ],
                "why": "Amazon EventBridge Pipes provides managed point-to-point integration between sources (SQS, DynamoDB Streams, Kinesis, Kafka) and targets (Step Functions, EventBridge buses, SQS) with built-in event filtering, optional enrichment (API Destinations, Lambda, Step Functions), and zero polling glue code.",
                "summary": "Use Amazon EventBridge Pipes to connect point-to-point event sources to targets with built-in filtering and enrichment without custom glue code.",
                "doc": "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html",
                "cheat": ["EventBridge Pipes: Point-to-point (1 Source -> Filter -> Enrich -> 1 Target) eliminating custom SQS/Kinesis/DynamoDB poller Lambdas."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 25. AWS Step Functions (Standard vs Express, Distributed Map, Saga Pattern)
    # -------------------------------------------------------------------------
    {
        "id": 25,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["AWS Step Functions", "AWS Lambda", "Serverless"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Long-Running Human-Approval Loan Workflows with Step Functions",
                "scenario": "A mortgage processing workflow spans credit verification, fraud scoring, and manual underwriter sign-off. Executions often pause up to 5 days waiting for human review, requiring exact-once step execution, visual audit histories, and built-in retry handling.",
                "question": "Which serverless orchestration workflow satisfies this multi-day human approval requirement?",
                "correct": "Deploy an AWS Step Functions Standard Workflow using callback task tokens for human approvals with built-in Catch blocks.",
                "distractors": [
                    ("Deploy an AWS Step Functions Express Workflow with asynchronous SQS polling timeouts across 5 days.", "Express Workflows have a hard 5-minute maximum execution duration, run at-least-once, and cannot wait days for human callbacks."),
                    ("Run a coordinator AWS Lambda function polling Amazon DynamoDB status flags until manual underwriter sign-off arrives.", "AWS Lambda times out after 15 minutes and billing idle wait loops wastes compute resources continuously."),
                    ("Create an Amazon EventBridge Scheduler cron rule invoking AWS Lambda every minute to poll DynamoDB approval flags.", "Repeatedly polling DynamoDB via scheduled Lambda invocations wastes compute and delays approvals compared to event-driven Step Functions task tokens."),
                ],
                "why": "Step Functions Standard Workflows run up to 1 year, support `waitForTaskToken` callbacks pausing at zero idle cost during human approvals, maintain full audit histories, and guarantee exactly-once step execution.",
                "summary": "Use Step Functions Standard Workflows for multi-day orchestrations, exact-once semantics, visual history, and human callback pauses.",
                "doc": "https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html",
                "cheat": ["Standard Workflows: Max 1 year, exactly-once, visual history, waitForTaskToken (pay per state transition).", "Express Workflows: Max 5 minutes, high volume >100k/s."]
            },
            {
                "examSet": "set-2",
                "title": "High-Throughput 200,000/sec Short IoT Orchestration",
                "scenario": "An IoT ingestion pipeline handles 200,000 telemetry events per second. Each event needs 3 rapid Lambda validation, enrichment, and DynamoDB persistence steps completing inside 3 seconds at the lowest possible workflow orchestration cost.",
                "question": "Which Step Functions workflow mode delivers high-concurrency, sub-5-minute orchestration economically?",
                "correct": "Configure an AWS Step Functions Express Workflow tailored for high-volume and short-duration streaming events.",
                "distractors": [
                    ("Deploy a Step Functions Standard Workflow state machine across every incoming telemetry message at 200,000 events/sec.", "Standard Workflows bill per state transition and cap transition rates far lower than high-volume Express Workflows, escalating cost dramatically."),
                    ("Provision an auto-scaling Apache Airflow cluster running on c6i.8xlarge EC2 instances inside private subnets.", "Managed Airflow excels at hourly batch DAGs rather than 200,000/sec sub-second real-time microservice streaming pipelines."),
                    ("Deploy three Amazon SQS FIFO queues with synchronous polling Lambdas between every validation and enrichment stage.", "Chaining intermediate SQS FIFO queues enforces unnecessary strict ordering (capped per group) and lacks cohesive branching workflow state.")
                ],
                "why": "Step Functions Express Workflows support over 100,000 executions per second (bounded up to 5 minutes each) and bill by execution count and duration rather than individual state transitions, dramatically lowering cost at IoT scale.",
                "summary": "Step Functions Express Workflows provide cost-effective, high-rate (>100k/sec) serverless orchestration for flows under 5 minutes.",
                "doc": "https://docs.aws.amazon.com/step-functions/latest/dg/concepts-standard-vs-express.html",
                "cheat": ["Express Workflows: At-least-once (Async) or At-most-once (Sync), up to 5 min max, billed by duration/executions."]
            },
            {
                "examSet": "set-3",
                "title": "Massive Parallel S3 Fan-Out Using Step Functions Distributed Map",
                "scenario": "A media compliance pipeline must scan and watermark 2 million existing image files inside an Amazon S3 bucket simultaneously, fan out parallel worker processing up to 10,000 concurrent sub-executions, and aggregate failure manifests cleanly.",
                "question": "Which orchestration state coordinates massive concurrent fan-out over S3 objects natively?",
                "correct": "Configure an AWS Step Functions Distributed Map state targeting S3 bucket inventory with child parallel Lambda runs.",
                "distractors": [
                    ("Use an Inline Map state looping through a serialized JSON array of all 2 million S3 object keys inside state payload.", "Standard Inline Map states cap state payloads at 256 KB and max 40 concurrent iterations, failing immediately on millions of objects."),
                    ("Configure a single EC2 instance running multithreaded Python scripts iterating S3 ListObjectsV2 keys sequentially.", "Single-instance scripts create severe compute bottlenecks, memory crashes, and zero built-in checkpoint/retry isolation."),
                    ("Configure 2 million simultaneous S3 Event Notifications directly invoking unthrottled SQS redrive loops.", "Triggering batch backfills requires touching or copying all 2 million existing objects rather than scanning an existing bucket natively.")
                ],
                "why": "Step Functions Distributed Map natively iterates over millions of S3 objects (via ListObjectsV2 or S3 Inventory CSV/Parquet) at up to 10,000 concurrent child executions, writing execution manifests automatically back to S3.",
                "summary": "Step Functions Distributed Map orchestrates massive parallel batch fan-out (up to 10,000 concurrency) over millions of S3 objects.",
                "doc": "https://docs.aws.amazon.com/step-functions/latest/dg/use-dist-map-orchestrate-large-scale-parallel-workloads.html",
                "cheat": ["Inline Map: <= 40 concurrent iterations, 256 KB state limit.", "Distributed Map: <= 10,000 concurrent iterations over millions of S3 objects."]
            },
            {
                "examSet": "set-4",
                "title": "Distributed Saga Compensation Rollbacks in Step Functions",
                "scenario": "A travel booking platform orchestrates flights, hotel holds, and credit card authorization across separate microservices. If airline ticketing fails after the hotel reservation succeeds, the workflow must automatically execute compensating cancellation APIs in reverse order.",
                "question": "How should the solutions architect implement this distributed Saga rollback pattern serverlessly?",
                "correct": "Configure Step Functions Catch blocks branching to compensating cancellation states upon workflow failures.",
                "distractors": [
                    ("Deploy a distributed two-phase XA database lock hosted on RDS across all three separate microservice REST calls.", "Distributed XA locks across independent microservices introduce blocking contention, poor availability, and fail modern microservice decoupling."),
                    ("Configure each booking Lambda function to invoke the next booking Lambda synchronously while tracking rollback locally.", "Deeply chained synchronous Lambdas time out on downstream stalls and lose global rollback state on mid-chain crashes."),
                    ("Route failed airline errors into an Amazon SQS Dead-Letter Queue requiring support staff to issue hotel refunds manually.", "DLQ manual triage fails automated real-time Saga rollback requirements during high booking checkout rates.")
                ],
                "why": "Step Functions Catch blocks capture task failures reliably and transition directly into sequential compensating transaction states (e.g., `CancelHotel -> RefundPayment`), making it the canonical serverless Saga orchestrator.",
                "summary": "Use Step Functions Retry and Catch blocks to execute reverse compensating transactions cleanly under the Saga pattern.",
                "doc": "https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/saga-pattern.html",
                "cheat": ["Saga Pattern in Step Functions: Task -> Catch Error -> Compensation Rollback Steps -> Fail cleanly."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 26. Auto Scaling Groups (Target Tracking, ALBRequestCount, Hooks, Scheduled)
    # -------------------------------------------------------------------------
    {
        "id": 26,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["EC2 Auto Scaling", "Amazon CloudWatch", "Elastic Load Balancing"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Target Tracking Scaling on Fleet CPU Utilization",
                "scenario": "A web portal experiences fluctuating customer logins throughout business days. The platform team wants EC2 Auto Scaling groups to automatically scale out during spikes and scale in gracefully overnight, targeting 50% average CPU utilization with minimal alarm management.",
                "question": "Which EC2 Auto Scaling policy achieves proportional elasticity with the least manual alarm setup?",
                "correct": "Create a Target Tracking scaling policy configured with the ASGAverageCPUUtilization metric targeting 50% CPU.",
                "distractors": [
                    ("Configure a Simple Scaling policy adding 2 EC2 instances whenever CloudWatch CPU exceeds 50% with manual cooldowns.", "Simple scaling adds fixed static increments rather than sizing smoothly to demand, requires manual alarms, and lags during cooldown locks."),
                    ("Schedule an AWS Lambda cron job every 5 minutes polling CloudWatch CPU averages and adjusting desired capacity via API.", "Custom cron Lambda scaling creates maintenance risks and misses native ASG predictive/proportional scale-in safety guards."),
                    ("Deploy oversized EC2 instances permanently to c6i.4xlarge to absorb every peak traffic wave without scaling.", "Running oversized static instances 24/7 incurs continuous wasted spend when average daytime utilization drops.")
                ],
                "why": "Target Tracking automatically creates and manages CloudWatch high/low alarms like a thermostat, scaling capacity out or in proportionally to keep `ASGAverageCPUUtilization` close to 50%.",
                "summary": "Target Tracking automatically manages CloudWatch alarms and proportionally scales EC2 capacity to hold target utilization.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html",
                "cheat": ["Target Tracking = AWS recommended default scaling policy ('set it and forget it thermostat').", "Scales out aggressively, scales in conservatively."]
            },
            {
                "examSet": "set-2",
                "title": "Scaling Dynamically Based on ALB Request Volume Per Instance",
                "scenario": "An online checkout microservice operates behind an Application Load Balancer. CPU remains modest while open TLS/HTTP connections saturate thread pools. Engineers want Auto Scaling to add or remove EC2 instances linearly so each server handles roughly 1,000 requests per minute.",
                "question": "Which Target Tracking metric tracks exact HTTP traffic volume across the ALB target group?",
                "correct": "Configure a Target Tracking policy using the predefined ALBRequestCountPerTarget metric at a target of 1,000.",
                "distractors": [
                    ("Switch scaling metrics to ASGAverageNetworkIn so new instances spin up solely when total network payload bytes grow.", "Network byte throughput fluctuates unpredictably with response image size rather than isolating per-target concurrent HTTP request rate."),
                    ("Replace Target Tracking with a Step Scaling policy monitoring HTTP 5xx error counts returned by the target group.", "Scaling only after HTTP 5xx errors occur reacts too late—degrading live customer checkouts before instances finish booting."),
                    ("Enable Elastic Load Balancer Sticky Sessions to keep existing connections evenly pinned on fewer EC2 hosts.", "Sticky sessions pin repeat clients to single backends, creating uneven load imbalances rather than scaling fleet capacity.")
                ],
                "why": "The built-in `ALBRequestCountPerTarget` predefined metric correlates incoming HTTP/HTTPS requests directly to target instance capacity without waiting on CPU lag.",
                "summary": "Use Target Tracking with ALBRequestCountPerTarget when per-instance request throughput saturates before CPU.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html",
                "cheat": ["4 predefined Target Tracking metrics: ASGAverageCPUUtilization, ASGAverageNetworkIn, ASGAverageNetworkOut, ALBRequestCountPerTarget."]
            },
            {
                "examSet": "set-3",
                "title": "Flushing Application Logs Before Scale-In via Lifecycle Hooks",
                "scenario": "A fleet of EC2 worker nodes buffers security audit logs locally on disk for up to 3 minutes before flushing to S3. During Auto Scaling scale-in events, instances terminate abruptly and lose the unuploaded buffered logs.",
                "question": "Which Auto Scaling mechanism pauses instance termination until log upload scripts finish?",
                "correct": "Create an Auto Scaling Lifecycle Hook keeping terminating instances in Terminating:Wait for log upload.",
                "distractors": [
                    ("Set the Auto Scaling Group default cooldown to 600 seconds across all dynamic Target Tracking rules.", "Cooldown delays subsequent scaling evaluations; once ASG chooses to terminate a specific instance, it shuts down immediately without waiting."),
                    ("Switch EC2 Shutdown Behavior on Launch Templates from Terminate to Stop so logs remain on EBS volumes.", "Stopping instances still ejects them from the scaling group and stops automated ephemeral cleanups unless lifecycle scripts extract state cleanly."),
                    ("Configure scale-in disabled completely across all dynamic Target Tracking policies to preserve instances.", "Disabling scale-in keeps idle instances running forever at high cost rather than handling graceful termination cleanly.")
                ],
                "why": "An Auto Scaling Lifecycle Hook on `EC2_INSTANCE_TERMINATING` pauses termination in the `Terminating:Wait` state (default 60 min timeout), emitting an EventBridge/SNS event so scripts upload final logs before calling `CompleteLifecycleAction`.",
                "summary": "Use Auto Scaling Lifecycle Hooks (`EC2_INSTANCE_TERMINATING`) to execute graceful drain/upload tasks before termination.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html",
                "cheat": ["Lifecycle Hooks put instances in Pending:Wait (launch) or Terminating:Wait (terminate) -> call CompleteLifecycleAction when ready."]
            },
            {
                "examSet": "set-4",
                "title": "Pre-Warming Capacity Before Predictable Sunday Broadcast Spikes",
                "scenario": "A live streaming portal sees traffic jump 10x every Sunday promptly at 8:00 PM EST when prime-time programming airs. Reactive CPU Target Tracking launches instances only after requests spike, leaving early viewers facing HTTP 504 timeouts for 8 minutes.",
                "question": "Which scaling configuration pre-provisions EC2 capacity before predictable broadcast surges?",
                "correct": "Configure an Auto Scaling Scheduled Action scaling desired and minimum capacity out at 7:30 PM UTC every Sunday.",
                "distractors": [
                    ("Switch dynamic scaling exclusively to Step Scaling with zero warmup cooldown period so alarms react instantaneously.", "Step Scaling still waits for traffic to arrive, trigger metrics, and boot new AMIs—never launching capacity ahead of 8:00 PM."),
                    ("Configure fixed Sunday peak EC2 count 24/7/365 as Minimum Capacity inside the Auto Scaling Group.", "Holding 10x Sunday peak server counts idle Monday through Saturday creates massive unnecessary cloud compute waste."),
                    ("Configure the ALB Health Check timeout threshold to 2 seconds so existing slow instances restart faster during floods.", "Lowering ALB timeouts marks busy healthy servers unhealthy prematurely, accelerating cascading fleet collapse.")
                ],
                "why": "When traffic spikes occur on known recurring schedules, EC2 Auto Scaling Scheduled Actions pre-provision desired/min capacity 15–30 minutes early so instances pass health checks before the event begins (paired with dynamic Target Tracking for unexpected peaks).",
                "summary": "Configure Scheduled Scaling actions (or Predictive Scaling) to pre-warm capacity ahead of known recurring surges.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/schedule_time.html",
                "cheat": ["Scheduled Scaling: Known recurring timestamps.", "Predictive Scaling: ML forecasts repeating daily/weekly historical patterns cleanly."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 27. Auto Scaling Mixed Instances Policy & Spot Diversification
    # -------------------------------------------------------------------------
    {
        "id": 27,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["EC2 Auto Scaling", "EC2 Spot Instances", "Cost Optimization"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Hybrid On-Demand Base + Spot Scaling in Mixed Instances Groups",
                "scenario": "A distributed analytics worker fleet must retain at least 4 On-Demand EC2 instances running reliably at all times for baseline queue control, while dynamically scaling excess burst capacity using EC2 Spot Instances across multiple instance types to save up to 70%.",
                "question": "Which Auto Scaling configuration fulfills this baseline-plus-burst procurement strategy in one group?",
                "correct": "Set a Mixed Instances Policy with OnDemandBaseCapacity of 4 and OnDemandPercentageAboveBaseCapacity set to 0.",
                "distractors": [
                    ("Deploy two separate Auto Scaling Groups behind the ALB: one solely On-Demand fixed at 4, another 100% Spot above it.", "Splitting across two ASGs complicates coordinated scaling metrics, capacity balancing, and Target Tracking thresholds unnecessarily."),
                    ("Purchase 3-Year All Upfront Convertible Reserved Instances covering 100% of peak scaling bursts throughout the year.", "Reserved Instances require paying continuously for rare peak capacity bursts rather than leveraging cheap elastic Spot rates."),
                    ("Set OnDemandPercentageAboveBaseCapacity to 100 and trigger Lambda to swap instances manually when Spot prices dip.", "Setting percentage above base to 100 launches 100% On-Demand everywhere, failing any Spot burst cost savings.")
                ],
                "why": "Within a single Auto Scaling Group, a Mixed Instances Policy guarantees the first `OnDemandBaseCapacity` (4) instances are On-Demand and allocates 100% of excess capacity above base to Spot when `OnDemandPercentageAboveBaseCapacity` equals 0.",
                "summary": "Use Mixed Instances Policies (`OnDemandBaseCapacity` + `OnDemandPercentageAboveBaseCapacity`) to blend baseline On-Demand with Spot capacity.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html",
                "cheat": ["OnDemandBaseCapacity = fixed minimum On-Demand count.", "OnDemandPercentageAboveBaseCapacity = % split above base."]
            },
            {
                "examSet": "set-2",
                "title": "Diversifying Spot Pools Across Instance Types in Mixed Groups",
                "scenario": "A batch transcoding cluster launches EC2 Spot Instances restricted strictly to `c5.xlarge`. Frequent Spot capacity reclaims in that single instance pool slow rendering pipelines overnight. Engineers want Auto Scaling to tap deeper capacity pools effortlessly.",
                "question": "Which Launch Template / Auto Scaling update improves Spot capacity resilience across multiple families?",
                "correct": "Configure Mixed Instances overrides specifying families c5.xlarge, c6i, and m5 with Capacity Rebalancing on.",
                "distractors": [
                    ("Convert the entire rendering cluster exclusively to On-Demand c5.xlarge instances with Predictive Scaling.", "Eliminating Spot altogether sacrifices up to 70–90% compute savings when instance-type diversification solves reclaim shortages."),
                    ("Launch three independent Auto Scaling Groups restricted individually to c5.xlarge, c6i.xlarge, and m5.xlarge.", "Splitting instance families across separate ASGs prevents Auto Scaling from drawing flexibly from the deepest pool under one scaling policy."),
                    ("Provision Dedicated Hosts inside one Availability Zone guaranteeing c5.xlarge hardware isolation indefinitely.", "Dedicated Hosts charge full physical host rates 24/7, defeating Spot pricing and still limiting capacity to static hardware.")
                ],
                "why": "Specifying multiple compatible instance type overrides (plus enabling Auto Scaling Capacity Rebalancing) allows EC2 Auto Scaling to launch replacements from deeper Spot pools across families and Availability Zones automatically.",
                "summary": "Diversify Mixed Instances Groups across compatible EC2 instance families (e.g., c5, c6i, m5) and enable Capacity Rebalancing to avoid Spot shortages.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html",
                "cheat": ["Spot best practice: Never rely on 1 instance type in 1 AZ—diversify across multiple sizes/families/AZs!"]
            },
            {
                "examSet": "set-3",
                "title": "Choosing the Optimal Spot Allocation Strategy for Fewer Interruptions",
                "scenario": "A stateless container fleet runs inside an EC2 Auto Scaling group using a Mixed Instances Policy spanning 8 instance families. The architect wants AWS to minimize Spot interruption frequency first while also favoring lower Spot pricing across deep pools.",
                "question": "Which Spot allocation strategy balances deepest pool capacity availability alongside Spot pricing?",
                "correct": "Set the Spot allocation strategy inside the Mixed Instances Policy to price-capacity-optimized.",
                "distractors": [
                    ("Configure the Spot allocation strategy to lowest-price prioritizing solely the single cheapest available hourly pool.", "Lowest-price allocation concentrates instances in volatile pools experiencing frequent price spikes and aggressive Spot terminations."),
                    ("Set On-Demand allocation strategy strictly to prioritized while keeping Spot disabled completely.", "Disabling Spot sacrifices Spot discounts while prioritized On-Demand order ignores Spot allocation optimization entirely."),
                    ("Use capacity-optimized exclusively without considering pricing across pools costing double standard Spot benchmarks.", "Pure capacity-optimized ignores Spot price differences, whereas price-capacity-optimized is AWS's default recommendation balancing low interruption and low cost.")
                ],
                "why": "AWS recommends `price-capacity-optimized` because it inspects capacity pools most unlikely to face interruption and selects the lowest-priced options among them, reducing reclaims while preserving deep discounts.",
                "summary": "Select the price-capacity-optimized Spot allocation strategy to minimize interruptions while capturing competitive pricing.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html",
                "cheat": ["price-capacity-optimized = Best overall AWS default for Mixed Instances Groups.", "lowest-price = Highest reclaim churn (avoid in prod)."]
            },
            {
                "examSet": "set-4",
                "title": "Configuring 20/80 On-Demand-to-Spot Percentage Splits Dynamically",
                "scenario": "As an enterprise microservice fleet scales from 10 up to 100 instances under load, compliance guidelines require maintaining a steady 20% On-Demand cushion with the remaining 80% fulfilled by diversified EC2 Spot capacity without manual adjustments.",
                "question": "Which Mixed Instances Policy setting maintains a dynamic 20% On-Demand / 80% Spot ratio during scaling?",
                "correct": "Configure OnDemandBaseCapacity to 0 and set OnDemandPercentageAboveBaseCapacity to 20 inside the policy.",
                "distractors": [
                    ("Set OnDemandBaseCapacity to 20 and OnDemandPercentageAboveBaseCapacity to 0 so initial launches stay On-Demand.", "Setting Base=20 and Percentage=0 keeps On-Demand fixed at 20 absolute instances regardless of scale (20% at 100 nodes, 100% at 20 nodes)."),
                    ("Configure OnDemandPercentageAboveBaseCapacity to 80 and select lowest-price Spot allocation.", "Setting 80 allocates 80% On-Demand and only 20% Spot, inverting the enterprise target ratio."),
                    ("Deploy two separate Target Tracking scaling policies fighting over a shared Launch Template Spot Weight map.", "Target Tracking policies scale desired instance count globally rather than deciding On-Demand vs Spot proportions.")
                ],
                "why": "Setting `OnDemandBaseCapacity=0` and `OnDemandPercentageAboveBaseCapacity=20` guarantees every capacity adjustment maintains an approximate 20% On-Demand to 80% Spot distribution dynamically.",
                "summary": "Use OnDemandPercentageAboveBaseCapacity=20 with OnDemandBaseCapacity=0 to enforce a proportional 20/80 On-Demand/Spot mix at any scale.",
                "doc": "https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html",
                "cheat": ["Want an exact % across ALL sizes? Set OnDemandBaseCapacity=0 and OnDemandPercentageAboveBaseCapacity=<target %>."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 28. Amazon ECS on AWS Fargate Serverless Containers (from enrich_missing_services)
    # -------------------------------------------------------------------------
    {
        "id": 28,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon ECS", "AWS Fargate", "AWS App Runner", "Application Load Balancer"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Serverless Multi-AZ Container Microservices on ECS Fargate",
                "scenario": "A retail firm is refactoring its monolith into Docker microservices. The team needs multi-AZ high availability, automated horizontal task scaling, zero EC2 host OS patching or Docker daemon maintenance, and isolated private ENI IPs per task.",
                "question": "Which container architecture satisfies these microservices goals with the least operational overhead?",
                "correct": "Run an Amazon ECS service on AWS Fargate using awsvpc network mode behind an ALB with Service Auto Scaling rules.",
                "distractors": [
                    ("Deploy an Amazon ECS cluster using EC2 launch type across three AZs managed by Auto Scaling Groups and custom AMIs.", "ECS EC2 launch type requires provisioning, patching, and right-sizing underlying EC2 virtual machines and Docker agents."),
                    ("Launch Docker containers inside AWS Elastic Beanstalk single-instance worker environments running EC2 Spot hosts.", "Single-instance environments create a single point of failure, and un-diversified Spot nodes risk service termination."),
                    ("Deploy long-running API web servers inside AWS Lambda container images without an ALB behind public subnets.", "Lambda containers cap executions at 15 minutes and don't keep persistent listening daemon sockets directly inside public subnets.")
                ],
                "why": "AWS Fargate runs Amazon ECS tasks serverlessly without EC2 instance patching, while `awsvpc` assigns each task a dedicated ENI/private IP behind an ALB with multi-AZ target-group health routing.",
                "summary": "Amazon ECS with AWS Fargate and awsvpc networking eliminates EC2 host administration while scaling containers seamlessly across AZs.",
                "doc": "https://docs.aws.amazon.com/AmazonECS/latest/developerguide/getting-started-fargate.html",
                "cheat": ["ECS Fargate requires `awsvpc` network mode (each task gets its own private ENI).", "Target type in ALB must be `ip`, not `instance`!"]
            },
            {
                "examSet": "set-2",
                "title": "Request-Driven Fargate Scaling Behind Application Load Balancers",
                "scenario": "A ride-hailing Docker API hosted on Amazon ECS Fargate sees sudden 5x rush-hour request surges across three Availability Zones. CPU metrics lag request queues, so engineers want task counts to scale smoothly based strictly on live incoming HTTP traffic per running task.",
                "question": "Which ECS Service Auto Scaling configuration reacts fastest to traffic spikes?",
                "correct": "Configure ECS Target Tracking scaling on the Fargate service monitoring the ALBRequestCountPerTarget metric.",
                "distractors": [
                    ("Configure a step scaling policy based on EC2 host CPU alarms to launch additional m5.large container hosts.", "AWS Fargate tasks do not expose underlying EC2 host CPU alarms, and booting new VMs lags rapid task scaling."),
                    ("Schedule ECS desired task doubling daily at 8:00 AM and 5:00 PM regardless of live ride-hailing demand.", "Static time schedules miss unscheduled storm or event surges and leave over-provisioned containers idle on quiet afternoons."),
                    ("Deploy Route 53 Geolocation routing to distribute riders evenly across unconnected fixed-size regional ECS clusters.", "Route 53 steers users geographically; it never launches or terminates container tasks when rush-hour load rises.")
                ],
                "why": "ECS Service Auto Scaling with `ALBRequestCountPerTarget` Target Tracking scales Fargate tasks proportionally to incoming request pressure across AZs without touching host VMs.",
                "summary": "Combine ECS Service Auto Scaling (`ALBRequestCountPerTarget`) with AWS Fargate for responsive traffic-driven elasticity.",
                "doc": "https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-auto-scaling.html",
                "cheat": ["Fargate Target Tracking metrics: ECSServiceAverageCPUUtilization, ECSServiceAverageMemoryUtilization, ALBRequestCountPerTarget."]
            },
            {
                "examSet": "set-3",
                "title": "Injecting Rotated DB Secrets Securely into Fargate Tasks",
                "scenario": "A banking team deploys containerized APIs on AWS Fargate querying Amazon Aurora PostgreSQL. PCI-DSS mandates zero plaintext credentials inside container images or task JSON definitions while rotating database passwords every 30 days.",
                "question": "How should database credentials be injected securely into ECS Fargate task containers?",
                "correct": "Store credentials in AWS Secrets Manager with rotation and map secret ARNs via the task definition secrets field using an execution role.",
                "distractors": [
                    ("Configure database connection strings as static environment variables baked inside the Dockerfile build layer.", "Hardcoding secrets inside Dockerfiles exposes plaintext passwords in ECR image histories and violates PCI-DSS security rules."),
                    ("Store connection credentials inside an unencrypted S3 bucket downloaded by curl inside container startup scripts.", "Polling raw S3 files requires custom application download logic and lacks automated 30-day multi-user database password rotation."),
                    ("Attach IAM user access keys into EC2 instance user-data scripts shared across Fargate tasks.", "Fargate serverless tasks have no EC2 host user-data lifecycle, and long-term IAM access keys violate least-privilege temporary role practices.")
                ],
                "why": "Using the `secrets` attribute in an ECS task definition lets Fargate (via the ECS Task Execution Role calling `secretsmanager:GetSecretValue`) inject Secrets Manager values securely at launch without exposing plaintext inside images or task JSON.",
                "summary": "Reference Secrets Manager ARNs inside ECS task definition `secrets` arrays via the Task Execution Role rather than hardcoding env vars.",
                "doc": "https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data-secrets.html",
                "cheat": ["Task Execution Role = Fargate infrastructure permissions (pull ECR, fetch Secrets Manager at launch, send logs).", "Task Role = Permissions used by application code itself."]
            },
            {
                "examSet": "set-4",
                "title": "Managed Container Web APIs via AWS App Runner and VPC Connector",
                "scenario": "A product team builds a containerized REST API pushed to Amazon ECR that must scale automatically on HTTP concurrency, expose managed HTTPS with TLS certificates, and query a private Amazon RDS PostgreSQL database inside a VPC—with the absolute least infrastructure or load balancer configuration.",
                "question": "Which AWS container service meets all connectivity, scaling, and HTTPS requirements with the least operational overhead?",
                "correct": "Host the container on AWS App Runner with a VPC connector targeting private RDS subnets.",
                "distractors": [
                    ("Provision an Amazon EKS cluster with managed node groups, AWS Load Balancer Controller, and ExternalDNS ingress pods.", "Operating EKS control planes, CNI networking, ingress controllers, and ACM cert annotations requires far more operational complexity than App Runner."),
                    ("Configure Amazon ECS on EC2 Auto Scaling Groups behind an internet-facing ALB with manual target group health scripts.", "ECS on EC2 requires patching OS hosts, tuning ASG capacity providers, and configuring ALB listeners and ACM certificates manually."),
                    ("Host the persistent API inside AWS Lambda with Provisioned Concurrency and expose an unauthenticated S3 static endpoint.", "S3 static endpoints cannot proxy dynamic containerized APIs, and Lambda requires API Gateway/Function URL wiring for HTTP routing.")
                ],
                "why": "AWS App Runner builds/deploys web apps directly from ECR or source code with built-in HTTPS TLS, request-concurrency auto scaling, and zero load balancer management—while an App Runner VPC Connector routes outbound database queries privately into VPC RDS subnets.",
                "summary": "AWS App Runner with a VPC Connector runs containerized web APIs with automatic HTTPS, scaling, and private VPC access at minimal operational overhead.",
                "doc": "https://docs.aws.amazon.com/apprunner/latest/dg/network-vpc.html",
                "cheat": ["AWS App Runner = Simplest managed container web service (built-in TLS, auto-scaling, zero ALB/ECS cluster setup).", "Use a VPC Connector when App Runner needs outbound access to private RDS/ElastiCache."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 29. Network Load Balancer (UDP, Static EIPs, Client IP Preservation, PrivateLink)
    # -------------------------------------------------------------------------
    {
        "id": 29,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Elastic Load Balancing", "Network Load Balancer", "Gateway Load Balancer"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Ultra-Low-Latency UDP Game Ingress via Network Load Balancer",
                "scenario": "A multiplayer gaming studio operates real-time match servers communicating over raw UDP packets. The front end must sustain millions of packets per second at sub-millisecond load-balancer latency while exposing fixed Elastic IP addresses per Availability Zone.",
                "question": "Which AWS load balancer meets these raw UDP and ultra-low-latency performance demands?",
                "correct": "Provision an internet-facing Network Load Balancer using UDP listeners with an Elastic IP assigned per Availability Zone.",
                "distractors": [
                    ("Configure an Application Load Balancer across three public subnets with HTTP/2 and cross-zone balancing enabled.", "ALBs operate exclusively at Layer 7 (HTTP/HTTPS/gRPC), cannot ingest raw UDP sockets, and lack static Elastic IP support."),
                    ("Provision a Gateway Load Balancer inside public subnets sending GENEVE packets directly to public gaming clients.", "Gateway Load Balancers deploy transparent virtual inspection appliances (firewalls/IDS) inside VPC routing, not external client ingress."),
                    ("Route auto-scaling EC2 public EIPs directly inside a Route 53 Multivalue Answer record with 10-second health checks.", "Exposing auto-scaling instance EIPs directly leaks backend servers, limits to 8 records, and drops connections during scaling.")
                ],
                "why": "Network Load Balancers operate at Layer 4 handling TCP, UDP, and TCP_UDP at millions of requests per second with ~100 microsecond overhead and support one static Elastic IP (or BYOIP) per Availability Zone.",
                "summary": "Use Network Load Balancers (Layer 4) for raw UDP/TCP traffic, millions of requests/sec, sub-ms latency, and static AZ Elastic IPs.",
                "doc": "https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html",
                "cheat": ["NLB = Layer 4 (TCP, UDP, TLS), millions req/s, ultra-low latency, 1 static Elastic IP per AZ."]
            },
            {
                "examSet": "set-2",
                "title": "Whitelisting Static Partner API IPs with Network Load Balancer",
                "scenario": "A payment gateway exposes APIs to enterprise banks whose corporate outbound firewalls only allow traffic destined for pre-approved static public IP addresses. Backend targets autoscale continuously across three Availability Zones inside private subnets.",
                "question": "Which load-balancing setup gives corporate firewalls stable public IPs while scaling backend EC2 targets?",
                "correct": "Deploy a Network Load Balancer with dedicated static Elastic IPs allocated per AZ.",
                "distractors": [
                    ("Deploy a standalone internet-facing Application Load Balancer relying strictly on its dynamic regional AWS DNS hostname.", "ALB underlying node IP addresses scale dynamically and rotate periodically, breaking static IP firewall allowlists."),
                    ("Attach Elastic IP addresses dynamically to EC2 backend workers inside Auto Scaling lifecycle hooks.", "Binding backend Elastic IPs removes load balancer high-availability health routing and exposes private workers directly to internet scans."),
                    ("Deploy an AWS Transit Gateway Internet Egress subnet in front of the ALB to stabilize incoming public request IPs.", "Transit Gateway handles private VPC routing and egress rather than providing inbound static public listener IPs for external partners.")
                ],
                "why": "Every NLB node exposes a permanent static public Elastic IP per enabled Availability Zone (or fronts an ALB via NLB-to-ALB targeting / Global Accelerator for global Anycast IPs), letting partners whitelist permanent IPs reliably.",
                "summary": "Assign static Elastic IPs per AZ on a Network Load Balancer when external partner firewalls require fixed IP allowlisting.",
                "doc": "https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html",
                "cheat": ["Static public IP solutions on AWS: NLB (1 EIP per AZ) or AWS Global Accelerator (2 static Anycast IPs)."]
            },
            {
                "examSet": "set-3",
                "title": "Preserving Original Client Source IPs at Layer 4",
                "scenario": "A security logging cluster ingests TCP syslog streams over port 514 from partner branch routers. Compliance engines running on backend EC2 targets must inspect the genuine originating partner IP directly inside TCP headers without HTTP X-Forwarded-For headers.",
                "question": "Which load-balancing option preserves client source IP addresses natively in raw TCP packets?",
                "correct": "Deploy a Network Load Balancer using instance targets with client IP preservation enabled.",
                "distractors": [
                    ("Use an Application Load Balancer passing custom X-Forwarded-For headers inside non-HTTP raw TCP syslog payloads.", "Application Load Balancers terminate client TCP connections at Layer 7 and cannot parse or rewrite raw non-HTTP syslog streams."),
                    ("Deploy AWS PrivateLink consumer endpoints without NLB client IP preservation turned on across backend ENIs.", "By default, Cross-account PrivateLink Endpoint connections substitute NLB/endpoint private IPs unless Proxy Protocol v2 headers are parsed."),
                    ("Configure AWS Network Firewall in the VPC edge subnet to terminate and inspect TCP 514 syslog TLS sessions.", "AWS Network Firewall inspects/filters packets inline rather than acting as a Layer 4 load balancer distributing syslog targets with client IP preservation."),
                ],
                "why": "When registering targets by Instance ID (or by IP with Client IP Preservation enabled), Network Load Balancers forward TCP/UDP traffic transparently with the original client source IP intact in packet headers.",
                "summary": "Network Load Balancers natively preserve client source IP addresses in TCP/UDP packet headers for security and logging apps.",
                "doc": "https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-target-groups.html#client-ip-preservation",
                "cheat": ["NLB preserves client source IP automatically (Note: when targeting by Instance ID or EIPs/NLB preservation)."]
            },
            {
                "examSet": "set-4",
                "title": "Inline Third-Party Firewall Inspection with Gateway Load Balancer",
                "scenario": "A security architecture team must route all ingress and egress traffic from multiple application VPCs transparently through an auto-scaling fleet of third-party virtual deep-packet-inspection (DPI) firewall appliances in a central Inspection VPC without breaking Layer 3 source/destination packet headers.",
                "question": "Which AWS load-balancing architecture enables scalable, transparent inline traffic inspection across VPCs?",
                "correct": "Deploy an AWS Gateway Load Balancer (GWLB) in front of the firewall fleet paired with Gateway Load Balancer Endpoints (GWLBE).",
                "distractors": [
                    ("Place an internal Network Load Balancer in front of the firewall appliances across private subnets via VPC Peering.", "Network Load Balancers forward single-port TCP/UDP sessions rather than encapsulating all Layer 3 IP traffic transparently via GENEVE."),
                    ("Deploy an Application Load Balancer inside the Inspection VPC routing raw VPC packets over HTTPS target groups.", "Application Load Balancers terminate HTTP/HTTPS at Layer 7 and cannot inspect arbitrary L3/L4 enterprise packet flows transparently."),
                    ("Configure direct full-mesh VPC Peering links routing traffic sequentially through single static EC2 firewall instances.", "Routing through a single EC2 instance creates a single point of failure and lacks automated health-checked appliance scaling.")
                ],
                "why": "AWS Gateway Load Balancer (GWLB) operates at Layer 3 (IP) using the GENEVE protocol (port 6081) to scale third-party firewall/IDS appliances horizontally while Gateway Load Balancer Endpoints (`GWLBE`) inject inspection transparently into VPC route tables.",
                "summary": "Use Gateway Load Balancer (GWLB) with GENEVE encapsulation and GWLBE endpoints for scalable transparent inline virtual appliance inspection.",
                "doc": "https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/introduction.html",
                "cheat": ["GWLB = Layer 3 gateway + Layer 4 load balancer using GENEVE (UDP 6081) for inline 3rd-party firewalls/IDS.", "Traffic enters/exits transparently via Gateway Load Balancer Endpoints (GWLBE)."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 30. Route 53 Failover Routing & Health Checks (Active-Passive DR)
    # -------------------------------------------------------------------------
    {
        "id": 30,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon Route 53", "Disaster Recovery", "Warm Standby", "High Availability"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Active-Passive Cross-Region DNS Failover with Route 53",
                "scenario": "An enterprise operates an active production stack in us-east-1 behind an Application Load Balancer alongside a warm standby stack in us-west-2. During normal operation, 100% of users must route to us-east-1, shifting automatically to us-west-2 only if us-east-1 fails health checks.",
                "question": "Which Amazon Route 53 policy enforces automated Active-Passive regional failover?",
                "correct": "Set Route 53 Failover routing records naming us-east-1 as Primary (with Health Check attached) and us-west-2 as Secondary.",
                "distractors": [
                    ("Configure Route 53 Weighted routing giving weight 50 to us-east-1 and weight 50 to us-west-2 with health checks.", "Weighted 50/50 sends half of live traffic to standby continuously (Active-Active), violating the 100% primary active-passive rule."),
                    ("Use Route 53 Multivalue Answer routing returning healthy IP addresses from both us-east-1 and us-west-2 randomly.", "Multivalue Answer spreads active load across up to 8 healthy endpoints rather than designating a standby backup target."),
                    ("Deploy AWS Global Accelerator relying on AWS Lambda functions to rewrite static Anycast IP pairs during regional incidents.", "Global Accelerator Anycast IP pairs are fixed; failover uses endpoint group traffic dials/weights rather than Lambda Anycast rewrites.")
                ],
                "why": "Route 53 Failover routing directs 100% of queries to the Primary record while its associated Health Check remains healthy, shifting DNS answers transparently to the Secondary record whenever the Primary fails.",
                "summary": "Use Route 53 Failover routing (Primary + Secondary records + Health Checks) for Active-Passive disaster recovery.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html",
                "cheat": ["Failover Routing = Active-Passive DR.", "Health Check must be associated with the Primary record (or Evaluate Target Health on Alias)."]
            },
            {
                "examSet": "set-2",
                "title": "Balancing Sub-15-Minute RTO & Cost via Warm Standby DR",
                "scenario": "An e-commerce company hosts its production storefront on Amazon EC2 Auto Scaling Groups and Amazon Aurora across `us-east-1`. Business continuity rules mandate cross-Region disaster recovery into `us-west-2` achieving an RTO under 15 minutes and RPO under 1 minute, without paying full 100% duplicate active-active compute capacity in `us-west-2`.",
                "question": "Which AWS disaster recovery architecture meets the sub-15-minute RTO and sub-minute RPO goals most cost-effectively?",
                "correct": "Maintain a scaled-down Warm Standby stack in us-west-2 backed by Aurora Global Database and scale out via Route 53 failover.",
                "distractors": [
                    ("Run a Pilot Light deployment keeping only the Aurora secondary cluster live with zero compute instances launched until a disaster hits.", "Pilot Light requires provisioning and bootstrapping application tiers from AMIs during failover, risking exceeding a strict <15-minute RTO under surge."),
                    ("Run a Backup and Restore strategy copying daily encrypted RDS and EBS snapshots to us-west-2 via AWS Backup.", "Backup and Restore exhibits hours-long RTO and RPO, violating both the <1-minute RPO and <15-minute RTO mandates."),
                    ("Deploy a full-capacity Multi-Site Active-Active architecture serving 50% of production traffic continuously from us-west-2.", "Multi-Site Active-Active keeps 100% duplicate compute running 24/7 across both Regions, violating the cost-efficiency constraint.")
                ],
                "why": "A **Warm Standby** DR architecture runs a live, minimal scaled-down copy of the full application stack in the DR Region alongside continuously replicated data (Aurora Global Database <1s RPO), allowing Route 53 health-check failover and Auto Scaling scale-out within minutes (<15m RTO) at far lower cost than Multi-Site Active-Active.",
                "summary": "Use Warm Standby DR (scaled-down running app stack + live replicated DB) to meet minutes-scale RTO/RPO at lower cost than Active-Active.",
                "doc": "https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html",
                "cheat": ["DR Spectrum (Cost & Speed): Backup & Restore (hrs) < Pilot Light (10s of mins) < Warm Standby (mins, scaled-down running app) < Multi-Site Active-Active (near-zero, full scale)."]
            },
            {
                "examSet": "set-3",
                "title": "Failing Over Route 53 Using Internal CloudWatch Alarms",
                "scenario": "A trading backend sits inside a completely private VPC isolated from public endpoints. Operations wants Route 53 to fail DNS over automatically whenever a CloudWatch Alarm detects internal database connection queues backing up above critical thresholds.",
                "question": "How can Route 53 trigger failover from internal VPC CloudWatch metrics without exposing public probe routes?",
                "correct": "Create a Route 53 Health Check monitoring the state of the Amazon CloudWatch Alarm directly.",
                "distractors": [
                    ("Configure Internet Gateway port 80 routing inside private database subnets for Route 53 external health checkers.", "Opening public internet routes into private database subnets compromises security isolation and fails firewall rules."),
                    ("Route CloudWatch alarms to Amazon SQS queues invoking Lambda to modify Route 53 CNAME records via SDK calls.", "Writing custom Lambda DNS updaters duplicates native Route 53 CloudWatch Alarm health checks with slower maintenance overhead."),
                    ("Configure Route 53 Geoproximity traffic biases to reduce traffic dynamically when internal database metrics rise.", "Geoproximity routing applies fixed static geographic bias offsets rather than inspecting live CloudWatch Alarm states.")
                ],
                "why": "Route 53 Health Checks can track CloudWatch Alarm states directly (in the AWS cloud without hitting any VPC endpoint externally), turning unhealthy immediately whenever the CloudWatch Alarm enters `ALARM` state.",
                "summary": "Associate a Route 53 Health Check with a CloudWatch Alarm to fail over based on private internal metrics without public internet exposure.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-updating.html",
                "cheat": ["3 Health Check types: (1) Endpoint monitor, (2) Calculated (combines multiple checks), (3) CloudWatch Alarm monitor (for private VPC workloads!)."]
            },
            {
                "examSet": "set-4",
                "title": "Failing Over Outages to a Static S3 Maintenance Website",
                "scenario": "A media site hosts dynamic pages behind an Application Load Balancer on EC2. If the dynamic EC2 infrastructure suffers a catastrophic failure, visitors must fail over seamlessly to a static 'Under Maintenance' webpage hosted cheaply in Amazon S3.",
                "question": "Which Route 53 configuration fails visitors over automatically to the static S3 page?",
                "correct": "Set Route 53 Failover records with an ALB Primary (Evaluate Target Health) and an S3 website Alias Secondary.",
                "distractors": [
                    ("Create a standard CNAME record from the zone apex example.com toward the S3 website endpoint during emergencies.", "DNS standards forbid CNAME records on a zone apex (root domain), whereas Route 53 Alias records support apex domains natively."),
                    ("Launch an always-on secondary EC2 web fleet solely to serve static maintenance HTML files during outages.", "Paying 24/7 for standby EC2 instances simply to display static HTML incurs unnecessary cost compared to serverless S3 static hosting."),
                    ("Configure an S3 Bucket Policy granting Route 53 health checkers write permission to update HTML pages dynamically.", "Route 53 routes DNS resolution queries; it never edits HTML files inside S3 buckets.")
                ],
                "why": "Pairing Route 53 Failover routing (Primary = ALB Alias with Evaluate Target Health; Secondary = S3 website endpoint Alias matching the bucket/domain name) displays the serverless S3 backup site automatically during outages.",
                "summary": "Configure Route 53 Failover Secondary Alias records targeting a static website S3 bucket for ultra-cheap disaster fallback.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/RoutingToS3Bucket.html",
                "cheat": ["S3 static fallback pattern: S3 bucket name MUST match domain name; Route 53 Failover Secondary -> Alias to S3 website endpoint."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 31. Route 53 Latency-Based Routing
    # -------------------------------------------------------------------------
    {
        "id": 31,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon Route 53", "Global Performance", "High Availability"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Minimizing Global User Latency via Route 53 Latency Routing",
                "scenario": "A SaaS platform deploys identical active-active production stacks in us-east-1, eu-west-1, and ap-southeast-1. Global users must resolve to the AWS Region offering the lowest network round-trip time from their location, with automatic failover if a Region fails.",
                "question": "Which Route 53 routing strategy satisfies both lowest-latency steering and regional resiliency?",
                "correct": "Create Route 53 Latency resource record sets for each Region and attach Health Checks to every regional record.",
                "distractors": [
                    ("Configure Route 53 Geolocation policies mapping entire continents statically to fixed AWS Regions with no fallbacks.", "Physical continents do not guarantee fastest internet ISP peering paths, and unmapped clients fail if no Default record exists."),
                    ("Deploy Route 53 Multivalue Answer routing returning random healthy load balancer IPs across all three Regions.", "Multivalue Answer ignores network distance completely, frequently routing Asian users slowly to Europe or Virginia."),
                    ("Route every user DNS request over AWS Transit Gateway Inter-Region peering into a centralized us-east-1 corporate resolver.", "Centralizing client DNS queries over cross-region backbones adds unnecessary round-trip latency and single points of failure.")
                ],
                "why": "Route 53 Latency-based routing tracks ongoing latency measurements between internet ISPs worldwide and AWS Regions, resolving clients automatically to the fastest healthy Region while bypassing failed endpoints.",
                "summary": "Use Route 53 Latency-based routing with attached Health Checks to steer global clients to the lowest-latency healthy AWS Region.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html",
                "cheat": ["Latency Routing = Fastest measured RTT to AWS Region.", "Pair with Health Checks so failed regions drop out cleanly."]
            },
            {
                "examSet": "set-2",
                "title": "Auto-Optimizing Cross-Continent Latency Without Geo Maps",
                "scenario": "An analytics game server cluster operates in us-east-1 and ap-northeast-1. Players across South America currently suffer poor peering links into Tokyo. The team wants DNS to resolve users automatically to whichever deployment responds faster without hardcoding country tables.",
                "question": "Which Route 53 configuration routes players by live measured AWS network performance?",
                "correct": "Configure Route 53 Latency routing records pointing to the regional ALBs in us-east-1 and ap-northeast-1.",
                "distractors": [
                    ("Configure a static Route 53 Weighted policy assigning 50% of DNS queries uniformly to both Tokyo and Virginia.", "Weighted 50/50 sends half of South American traffic across the Pacific to Tokyo regardless of round-trip delay."),
                    ("Deploy a CloudFront distribution with Lambda@Edge redirecting raw TCP game sockets via HTTP 302 responses.", "CloudFront is HTTP/HTTPS only; custom Lambda@Edge cannot steer raw non-HTTP DNS resolutions by live regional latency tables."),
                    ("Use Route 53 Geoproximity biases tuned manually across every South American city ISP prefix weekly.", "Manual Geoproximity tuning ignores real internet submarine fiber latency shifts, whereas Latency routing updates automatically.")
                ],
                "why": "Latency-based routing selects records automatically from AWS's continuously measured latency matrix, routing South American players to us-east-1 cleanly without manually maintaining national routing tables.",
                "summary": "Route 53 Latency routing eliminates manual country mapping tables when the sole goal is fastest network response times.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html",
                "cheat": ["Latency Routing uses AWS-maintained ISP-to-Region RTT data automatically."]
            },
            {
                "examSet": "set-3",
                "title": "Enabling Regional Bypass on Active-Active Latency Records",
                "scenario": "An enterprise serves an active-active API across us-west-2 and eu-central-1 via Route 53 Latency-based records. During an unexpected outage in Frankfurt (eu-central-1), European users still keep resolving to broken Frankfurt endpoints instead of redirecting to Oregon.",
                "question": "Which missing Route 53 configuration enables automated regional bypass during outages?",
                "correct": "Attach Route 53 Health Checks to each Latency record to steer traffic away on failure.",
                "distractors": [
                    ("Set the DNS record TTL to 5 seconds without associating health checks onto the regional endpoint records.", "Lower TTL shortens resolver caching, yet Route 53 keeps answering with broken Frankfurt endpoints unless health evaluation is attached."),
                    ("Configure a Route 53 Geolocation Default record alongside existing Latency records in the zone.", "Route 53 forbids mixing different routing policy types on the exact same domain name and record type."),
                    ("Enable Cross-Zone Load Balancing inside each regional Application Load Balancer independently.", "Cross-Zone Load Balancing distributes traffic across healthy AZs within one Region; it cannot rescue complete regional failure.")
                ],
                "why": "Latency records by themselves do not inspect target uptime. You must attach a Route 53 Health Check (or enable Evaluate Target Health for Alias targets) so Route 53 stops returning an unhealthy Region.",
                "summary": "Always attach Route 53 Health Checks (or Evaluate Target Health) to Latency records so outages fail over automatically.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-configuring.html",
                "cheat": ["Latency record without Health Check = sends traffic into a dead region!", "Never mix routing policies for the same name/type."]
            },
            {
                "examSet": "set-4",
                "title": "Comparing Latency-Based vs Geolocation Routing for Speed KPIs",
                "scenario": "A streaming provider has no regional licensing or data sovereignty restrictions and wants minimal round-trip latency across active-active clusters in Tokyo, Dublin, and Ohio. Management debates whether to implement Latency-based routing or Geolocation routing.",
                "question": "Which Route 53 routing configuration meets the lowest global round-trip latency requirement?",
                "correct": "Configure Route 53 Latency-based routing records pointing to Tokyo, Dublin, and Ohio to minimize network round-trip time.",
                "distractors": [
                    ("Configure Route 53 Geolocation records via Route 53 Traffic Flow pointing each continent directly to the nearest AWS Region.", "Geolocation maps users strictly by political borders rather than real-time network latency, risking slower paths over congested ISP links."),
                    ("Deploy Route 53 Geoproximity routing with a +50 bias on Ohio so global viewers prefer the largest regional cluster.", "Geoproximity routes by geographic distance and manual bias rather than measured network round-trip latency."),
                    ("Configure Route 53 Multivalue Answer routing returning healthy IP addresses from Tokyo, Dublin, and Ohio in round-robin order.", "Multivalue Answer distributes healthy endpoints randomly without measuring or optimizing client round-trip latency.")
                ],
                "why": "Geolocation routes strictly by political/geographic borders—meaning congested submarine links can give slower service than another Region. Latency routing picks whichever Region yields faster measured network round-trip latency.",
                "summary": "Pick Latency routing when speed is priority #1; pick Geolocation only for licensing, compliance, or localization.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html",
                "cheat": ["Speed/Performance -> Latency Routing.", "Compliance/Licensing/Language -> Geolocation Routing."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 32. Route 53 Geolocation vs Geoproximity Routing
    # -------------------------------------------------------------------------
    {
        "id": 32,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon Route 53", "Route 53 Resolver", "DNS Routing", "Hybrid Networking"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Enforcing Content Licensing Borders via Route 53 Geolocation",
                "scenario": "A video streaming platform holds strict national licensing rights: UK viewers must hit London servers, French viewers must hit Paris servers, and viewers in unlicensed countries must land on a static notice page rather than receiving content.",
                "question": "Which Route 53 policy enforces country-exact content boundaries with a fallback notice?",
                "correct": "Configure Route 53 Geolocation records matching country codes (GB, FR) plus a Default record pointing to the notice page.",
                "distractors": [
                    ("Configure Route 53 Weighted routing split proportionally to UK and French national population totals.", "Weighted splits distribute DNS randomly worldwide, sending French users to London or unlicensed users to paid streams."),
                    ("Deploy CloudFront Lambda@Edge viewer functions parsing browser HTML5 GPS coordinates per request.", "Clients do not transmit GPS coordinates in standard HTTP headers, and Route 53 Geolocation handles country lookup natively."),
                    ("Use Route 53 Latency routing records pointing to London, Paris, and a notice page S3 bucket.", "Latency routing directs traffic strictly by network speed rather than enforcing political borders, violating licensing agreements.")
                ],
                "why": "Route 53 Geolocation routes DNS queries strictly by continent, country, or US state, and evaluates a wildcard `Default` record whenever a viewer falls outside explicitly configured countries.",
                "summary": "Use Route 53 Geolocation with country codes and a Default fallback record for strict licensing or localization boundaries.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geolocation.html",
                "cheat": ["Geolocation supports: Continent, Country, US State + Default fallback (essential so unmapped IPs still resolve!)."]
            },
            {
                "examSet": "set-2",
                "title": "Shifting Regional Footprint Size Using Route 53 Geoproximity Bias",
                "scenario": "A dispatch API runs in us-east-1 and us-west-2. As us-east-1 approaches capacity during peak hours, operations wants to shift central-US user traffic gradually toward us-west-2 by expanding us-west-2's effective geographic pull dynamically.",
                "question": "Which Route 53 capability adjusts regional reach using a configurable bias offset?",
                "correct": "Deploy Route 53 Geoproximity routing inside Traffic Flow and apply a positive bias (+1 to +99) toward us-west-2.",
                "distractors": [
                    ("Set TTL expiration values unevenly across standard Route 53 Geolocation records in Central US states.", "DNS TTL only tunes client caching lifetime; Geolocation itself lacks continuous distance-expansion bias sliders."),
                    ("Configure Route 53 Failover routing pointing Primary to us-east-1 and Secondary to us-west-2 for active-active shifts.", "Failover routing acts binary active-passive (100% or 0%), never shifting a tunable mid-continent percentage gradually."),
                    ("Configure Route 53 Latency metrics manually via CLI overrides inside central US ISPs.", "AWS automatically computes Latency routing tables globally and exposes no manual per-region bias tuning parameter.")
                ],
                "why": "Route 53 Geoproximity routing steers clients to the nearest geographical resource and lets architects expand (positive bias +1..+99) or shrink (negative bias -1..-99) a region's geographic catchment area smoothly inside Route 53 Traffic Flow.",
                "summary": "Use Route 53 Geoproximity routing with Bias (+99 to -99) in Traffic Flow to expand or shrink regional geographic reach smoothly.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geoproximity.html",
                "cheat": ["Geoproximity = Distance + Bias (-99 to +99).", "Configured via Route 53 Traffic Flow (or API/SDK)."]
            },
            {
                "examSet": "set-3",
                "title": "Preventing NXDOMAIN Failures on Unmapped Geolocation IPs",
                "scenario": "A government citizen portal configures Route 53 Geolocation records exclusively for Germany (DE) and Ireland (IE). Citizens traveling abroad or resolving via anonymized VPNs whose IP geolocation cannot be identified receive DNS NXDOMAIN failures.",
                "question": "How should the Route 53 Geolocation zone be updated to prevent lookup failures?",
                "correct": "Create a Default Geolocation record mapping unlocated queries to an authorized fallback endpoint.",
                "distractors": [
                    ("Create a duplicate Weighted record sharing the identical DNS hostname to catch unmapped locations.", "Route 53 prohibits combining different routing policies on the identical record name and type."),
                    ("Set DNS record TTL to 60 seconds so international DNS resolvers retry geolocation lookup paths repeatedly.", "Lowering TTL leaves unknown IP prefixes unresolved, causing continuous NXDOMAIN failures every 60 seconds."),
                    ("Configure Europe continent fallback inside Security Group inbound rules on backend EC2 targets.", "Security Groups inspect packets after DNS resolves and cannot answer unmapped DNS hostname lookups.")
                ],
                "why": "If a query arrives from an unmapped location or unrecognized IP block and no `Default` Geolocation record exists, Route 53 returns NXDOMAIN (No Answer). Adding a `Default` record guarantees deterministic resolution.",
                "summary": "Always define a Default Geolocation record alongside specific countries/states to avoid returning NXDOMAIN for unmapped client IPs.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geolocation.html",
                "cheat": ["No Default record in Geolocation = Unmapped queries return empty / no answer!"]
            },
            {
                "examSet": "set-4",
                "title": "Bidirectional Hybrid DNS Over Direct Connect via Route 53 Resolver",
                "scenario": "A hybrid enterprise connects corporate data centers to AWS VPCs over AWS Direct Connect and AWS Transit Gateway. On-premises servers must resolve `*.internal.aws` records inside Route 53 Private Hosted Zones, while VPC EC2 workloads must resolve `*.corp.local` hosted on corporate on-premises Active Directory DNS servers—without running self-managed BIND EC2 forwarders.",
                "question": "Which managed AWS DNS configuration enables bidirectional hybrid name resolution with the least operational overhead?",
                "correct": "Deploy Route 53 Resolver Inbound and Outbound Endpoints with forwarding rules targeting corporate DNS servers.",
                "distractors": [
                    ("Deploy EC2 instances running BIND forwarders across two Availability Zones inside a shared-services VPC.", "Operating self-managed BIND EC2 clusters introduces OS patching, scaling, and high-availability management toil."),
                    ("Associate a Route 53 Public Hosted Zone containing internal private VPC IPs and query it over public internet DNS.", "Exposing private internal hostnames and topology inside Public Hosted Zones leaks internal architecture and fails private Direct Connect routing."),
                    ("Configure VPC DHCP option sets pointing directly to on-premises DNS IPs without any Route 53 Resolver endpoints.", "Directing VPC DHCP entirely on-premises breaks local resolution of Route 53 Private Hosted Zones and AWS private VPC endpoints.")
                ],
                "why": "A **Route 53 Resolver Inbound Endpoint** allocates VPC ENI IPs so on-premises DNS servers can forward AWS private zone queries over Direct Connect/VPN, while an **Outbound Endpoint** with Forwarding Rules sends specific corporate domains (`corp.local`) back to on-premises DNS.",
                "summary": "Use Route 53 Resolver Inbound Endpoints (on-prem -> AWS) and Outbound Endpoints + Forwarding Rules (AWS -> on-prem) for managed hybrid DNS.",
                "doc": "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html",
                "cheat": ["Route 53 Resolver Inbound Endpoint = On-prem resolves AWS Private Hosted Zones.", "Route 53 Resolver Outbound Endpoint + Rule = AWS VPC resolves On-prem domains."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 33. AWS Global Accelerator (Anycast IPs, Sub-30s Failover, UDP)
    # -------------------------------------------------------------------------
    {
        "id": 33,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["AWS Global Accelerator", "Network Load Balancer", "Networking"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Instant Cross-Region Failover & Static Anycast IPs",
                "scenario": "A high-frequency trading platform transmits raw TCP and UDP packets between global institutional clients and Network Load Balancers in us-east-1 and eu-west-1. Client networks disallow dynamic DNS switches and demand automatic regional failover in under 30 seconds.",
                "question": "Which AWS networking service fulfills non-HTTP routing, static IPs, and sub-30-second regional failover?",
                "correct": "Deploy AWS Global Accelerator with two static Anycast IPs backed by endpoint groups in us-east-1 and eu-west-1.",
                "distractors": [
                    ("Configure Amazon CloudFront Origin Groups with HTTP 500 origin failover fronting both regional Network Load Balancers.", "Amazon CloudFront distributes HTTP/HTTPS web requests solely and does not transport arbitrary non-HTTP TCP/UDP trading streams."),
                    ("Configure Route 53 Failover DNS records with a 1-second TTL targeting the regional Network Load Balancers.", "Corporate and ISP resolvers routinely ignore sub-minute DNS TTLs and hold stale cached IPs, violating sub-30-second failover."),
                    ("Deploy AWS Transit Gateway Inter-Region peering to route client UDP traffic across regional private subnets.", "Transit Gateway peers internal VPCs over the AWS backbone; it never issues global Anycast ingress IPs to external public internet clients.")
                ],
                "why": "AWS Global Accelerator issues two static Anycast IP addresses globally routed at the network edge directly across AWS's private backbone, automatically shifting unhealthy endpoint groups within 30 seconds without waiting on DNS TTL caches.",
                "summary": "AWS Global Accelerator provides two static Anycast IPs with AWS backbone routing and deterministic <30s failover for TCP/UDP.",
                "doc": "https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html",
                "cheat": ["Global Accelerator: 2 static Anycast IPs, TCP/UDP/HTTP, instant failover (<30s, bypasses DNS TTL caching)."]
            },
            {
                "examSet": "set-2",
                "title": "Improving Global UDP VoIP Jitter Over the AWS Backbone",
                "scenario": "A mobile VoIP provider streams real-time UDP audio between international callers and regional NLB clusters. Users traversing congested public internet ISP hops suffer jitter and packet loss, needing traffic ingested at the nearest AWS POP immediately.",
                "question": "Which service boards mobile UDP traffic onto the AWS private fiber backbone closest to callers?",
                "correct": "Configure AWS Global Accelerator endpoint groups routing UDP traffic from AWS edge POPs.",
                "distractors": [
                    ("Attach Amazon CloudFront in front of the UDP NLBs using UDP-over-HTTP WebSocket proxy containers.", "Wrapping latency-sensitive VoIP UDP audio inside TCP WebSockets through CloudFront adds head-of-line blocking jitter."),
                    ("Route regional EC2 Elastic IPs inside Route 53 Latency records so clients connect across public internet transit.", "Route 53 points clients straight to regional IPs over unpredictable public internet ISP hops rather than boarding AWS's private network early."),
                    ("Deploy AWS Client VPN endpoints across every country connecting public users into VPC Transit Gateways.", "Client VPN forces full IPSec client onboarding overhead unsuitable for seamless zero-config consumer mobile VoIP calls.")
                ],
                "why": "Global Accelerator terminates or ingests UDP/TCP connections at the nearest AWS global edge POP via Anycast, traversing AWS's low-jitter congestion-free private backbone to the optimal healthy Region.",
                "summary": "Global Accelerator reduces packet loss and jitter on non-HTTP global TCP/UDP apps by boarding traffic at the nearest edge POP.",
                "doc": "https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html",
                "cheat": ["Edge POP ingestion for HTTP caching = CloudFront.", "Edge POP ingestion for TCP/UDP / static IPs = Global Accelerator."]
            },
            {
                "examSet": "set-3",
                "title": "Permanent Global Anycast Firewall Allowlisting Across Regions",
                "scenario": "An enterprise integrates APIs with strict banking partners whose perimeter firewalls permit hardcoding just two permanent IPv4 addresses total across all active AWS Regions, while requiring active-active failback between North America and Europe.",
                "question": "Which service supplies two immutable global IPv4 addresses spanning multiple active AWS Regions?",
                "correct": "Deploy AWS Global Accelerator in front of regional ALBs, giving partners its two static Anycast IP addresses to allowlist.",
                "distractors": [
                    ("Attach Elastic IPs directly on regional Network Load Balancers and ask partners to whitelist every AZ IP across all Regions.", "Dual-AZ NLBs across two Regions allocate 4+ separate regional EIPs that cannot automatically shift traffic between Regions upon failure."),
                    ("Use Amazon CloudFront distributions without static IP support and share regional AWS edge JSON IP lists daily.", "CloudFront edge IP ranges rotate dynamically globally, breaking strict two-IP banking perimeter allowlists."),
                    ("Deploy Amazon API Gateway Regional endpoints backed by Route 53 Weighted DNS aliasing without static IPs.", "Regional API Gateway endpoints dynamically adjust backing CloudFront/NLB IPs without guaranteed fixed Anycast IP addresses.")
                ],
                "why": "Global Accelerator allocates two immutable static Anycast IPv4 addresses (optionally BYOIP) that seamlessly front regional ALBs, NLBs, or EC2 across multiple Regions behind one static firewall entry.",
                "summary": "Use AWS Global Accelerator to expose exactly two static Anycast IPs globally across multi-Region ALBs/NLBs.",
                "doc": "https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing.html",
                "cheat": ["2 immutable global IPs across Regions = Global Accelerator (NLB EIPs are regional only!)."]
            },
            {
                "examSet": "set-4",
                "title": "Bypassing Sticky Client DNS Resolver Caching During Failover",
                "scenario": "A multiplayer gaming platform suffered a 15-minute outage when cellular ISPs ignored its 5-second Route 53 DNS TTL during a failover drill. Leadership requires deterministic cross-region failover within 30 seconds completely independent of ISP DNS caches.",
                "question": "Which routing mechanism allows AWS Global Accelerator to achieve faster failover than DNS-based Route 53?",
                "correct": "Global Accelerator reroutes edge Anycast traffic in seconds via fixed IPs independent of DNS caching.",
                "distractors": [
                    ("Global Accelerator forces remote cellular ISP DNS resolvers to flush local caches globally every 5 seconds via BGP.", "BGP Anycast steers raw IP packet routes; no service can forcibly clear downstream third-party ISP DNS resolver caches."),
                    ("Global Accelerator clones DynamoDB Global Tables across edge POPs so DNS records never need regional IP changes.", "Global Accelerator is a Layer 4 edge network routing layer unrelated to DynamoDB database table replication."),
                    ("Global Accelerator operates custom browser plugins disabling DNS caching entirely across end-user mobile handsets.", "Global Accelerator needs zero client software or plugins—Anycast IP routing occurs purely on AWS edge network routers.")
                ],
                "why": "Because clients always connect to the exact same two Anycast IPs, regional failover requires zero DNS record modifications—AWS edge routers instantly divert packets to the surviving endpoint group in under 30 seconds.",
                "summary": "Global Accelerator removes DNS propagation lag completely because its static Anycast IPs never change during failover.",
                "doc": "https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html",
                "cheat": ["Zero DNS TTL delay because Anycast IPs remain constant—routing happens at BGP edge level!"]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 35. RDS Read Replicas, Aurora Global DB & RDS Proxy Read-Only Endpoints
    # -------------------------------------------------------------------------
    {
        "id": 35,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon RDS", "Amazon Aurora", "AWS DMS", "Amazon RDS Proxy"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Offloading Heavy Read Traffic Using RDS Read Replicas",
                "scenario": "An e-commerce portal runs on Amazon RDS for MySQL. During peak marketing launches, 95% of database load comes from catalog search SELECT queries pushing primary CPU to 95%, starving checkout writes.",
                "question": "Which architecture relieves primary CPU load cleanly with minimal application changes?",
                "correct": "Provision Amazon RDS Read Replicas and point catalog search services to the Read Replica endpoints.",
                "distractors": [
                    ("Convert RDS to Multi-AZ synchronous standby mode and redirect catalog reporting queries toward the standby node.", "Standard RDS Multi-AZ standby nodes remain strictly passive and reject incoming read connections."),
                    ("Replace the primary DB instance vertically with db.m5.24xlarge under a 3-year All Upfront Reserved DB contract.", "Vertical scaling forces downtime during instance modification and wastes heavy cost without horizontally scaling read capacity."),
                    ("Deploy ElastiCache for Redis in Write-Through caching mode synchronously replicating entire normalized SQL join tables.", "ElastiCache lacks native relational SQL query engines and demands re-engineering complex multi-table catalog joins.")
                ],
                "why": "RDS Read Replicas use asynchronous engine replication to maintain readable copies with dedicated DNS endpoints, cleanly offloading read-heavy SELECT traffic from the transactional writer.",
                "summary": "Use Amazon RDS Read Replicas to horizontally offload read-only traffic from a heavily loaded primary database.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html",
                "cheat": ["Multi-AZ Standby (standard RDS) = High availability, passive (cannot serve reads).", "Read Replica = Asynchronous read scaling + cross-region promotion capability."]
            },
            {
                "examSet": "set-2",
                "title": "Sub-Second Global Disaster Recovery via Aurora Global Database",
                "scenario": "An investment bank hosts core transaction ledgers on Amazon Aurora PostgreSQL in us-east-1. Regulators mandate cross-region disaster recovery into us-west-2 achieving RPO under 1 second and RTO under 1 minute, plus local low-latency reads on the West Coast.",
                "question": "Which cross-region database deployment meets sub-second RPO and sub-minute RTO mandates?",
                "correct": "Convert to an Amazon Aurora Global Database adding a secondary Aurora cluster in us-west-2 for sub-second storage replication.",
                "distractors": [
                    ("Provision standard RDS for PostgreSQL Cross-Region Read Replicas replicating over logical/WAL streaming across oceans.", "Standard RDS cross-region replicas incur higher lag and multi-minute promotion times compared to Aurora storage-level replication."),
                    ("Configure Amazon RDS Multi-AZ spanning us-east-1 and us-west-2 synchronously across AWS Regions.", "RDS Multi-AZ replicates synchronously across Availability Zones within a single Region only—it never spans two AWS Regions."),
                    ("Run AWS DMS CDC continuous replication instances streaming primary Aurora changes into an EC2 PostgreSQL standby.", "Managing AWS DMS instances introduces operational maintenance, schema drift risks, and seconds-to-minutes lag.")
                ],
                "why": "Amazon Aurora Global Database performs dedicated storage-layer replication across Regions (typically <1s RPO lag with zero primary compute hit) and supports managed failover promotion in under 1 minute.",
                "summary": "Aurora Global Database delivers sub-second storage-layer cross-region replication, <1m RTO failover, and fast local regional reads.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html",
                "cheat": ["Aurora Global DB: Dedicated storage replication, typical <1s lag, RTO <1 min, up to 10 secondary Regions."]
            },
            {
                "examSet": "set-3",
                "title": "Zero-Downtime Heterogeneous Oracle-to-Aurora Migration via DMS & SCT",
                "scenario": "An insurance carrier is migrating a 12 TB on-premises Oracle Enterprise database to Amazon Aurora PostgreSQL to eliminate commercial licensing costs. The migration requires converting Oracle PL/SQL stored procedures and views automatically, followed by continuous replication so weekend cutover takes under 5 minutes.",
                "question": "Which AWS migration toolset accomplishes schema conversion and near-zero-downtime heterogeneous data migration?",
                "correct": "Run AWS Schema Conversion Tool (SCT) for DDL conversion followed by AWS DMS with Full Load plus CDC replication.",
                "distractors": [
                    ("Export Oracle Data Pump dump files onto an AWS Snowball Edge device and restore directly into Aurora PostgreSQL.", "Oracle Data Pump binary formats are incompatible with PostgreSQL, and physical shipment cannot deliver continuous CDC for a <5-minute cutover."),
                    ("Configure an Amazon RDS Cross-Region Read Replica directly attached to the on-premises Oracle primary database.", "RDS Read Replicas support homogeneous managed AWS engine replication only and cannot replicate between Oracle and Aurora PostgreSQL."),
                    ("Run AWS DataSync agents to copy raw Oracle `.dbf` datafile blocks continuously into Amazon EFS mounted on Aurora.", "Aurora PostgreSQL uses distributed storage and PostgreSQL formats; it cannot mount or parse raw binary Oracle `.dbf` files.")
                ],
                "why": "Heterogeneous migrations (Oracle -> Aurora PostgreSQL) require **AWS Schema Conversion Tool (SCT)** to convert schemas, views, and PL/SQL code first, followed by **AWS Database Migration Service (DMS)** using Full Load + Change Data Capture (CDC) for minimal-downtime cutover.",
                "summary": "Pair AWS SCT (schema/code conversion) with AWS DMS Full Load + CDC for near-zero-downtime heterogeneous database migrations.",
                "doc": "https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Introduction.html",
                "cheat": ["Heterogeneous DB migration (Oracle/SQL Server -> Aurora PostgreSQL/MySQL) = AWS SCT + AWS DMS (Full Load + CDC)."]
            },
            {
                "examSet": "set-4",
                "title": "Connection Pooling & Read Load Balancing with Aurora RDS Proxy",
                "scenario": "A bursty AWS Lambda API backend queries an Amazon Aurora PostgreSQL cluster configured with 5 Aurora Replicas. Serverless Lambda spikes exhaust max database connections, and engineers need pooled connection multiplexing across all 5 Aurora Replicas without custom pooling logic.",
                "question": "Which managed database proxy handles serverless connection pooling and balanced read-only replica routing?",
                "correct": "Deploy Amazon RDS Proxy for Aurora clusters and create a Proxy Read-Only endpoint targeting Aurora Read Replicas.",
                "distractors": [
                    ("Route every Lambda invocation directly to the native Aurora Cluster Writer endpoint with max_connections set to 50,000.", "Raising PostgreSQL max_connections consumes severe RAM per connection and leaves read traffic bottlenecked onto the single writer."),
                    ("Place an Application Load Balancer on TCP port 5432 in front of the Aurora Replicas to multiplex Postgres sessions.", "ALBs inspect Layer 7 HTTP/HTTPS traffic only; they never understand TCP 5432 PostgreSQL wire protocols or connection pooling."),
                    ("Store live connection pools inside AWS Lambda /tmp disks shared across concurrent warm execution sandboxes.", "Each concurrent Lambda execution environment runs isolated without sharing TCP socket pools cleanly across workers.")
                ],
                "why": "Amazon RDS Proxy maintains warm database connection pools reducing connection overhead during Lambda bursts, and RDS Proxy read-only endpoints automatically pool and route read queries evenly across healthy Aurora Replicas.",
                "summary": "Use Amazon RDS Proxy with a Read-Only Proxy Endpoint to pool serverless connections and balance queries across Aurora Replicas.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-proxy.howitworks.html",
                "cheat": ["RDS Proxy: Multiplexes bursty Lambda connections + preserves fast failover.", "RDS Proxy Read-Only Endpoints distribute pooled reads across Aurora Replicas."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 37. AWS Direct Connect + VPN Failover, Transit Gateway & BGP Tuning
    # -------------------------------------------------------------------------
    {
        "id": 37,
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["AWS Direct Connect", "AWS Site-to-Site VPN", "AWS Transit Gateway"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Cost-Effective VPN Backup for Dedicated Direct Connect",
                "scenario": "An enterprise links its data center to AWS Transit Gateway over a single 1 Gbps AWS Direct Connect circuit. Network engineers need an automated failover link if the fiber circuit gets cut, prioritizing the lowest ongoing monthly backup expense.",
                "question": "Which backup connectivity pattern provides automated failover at minimal recurring monthly cost?",
                "correct": "Configure an AWS Site-to-Site VPN over the internet terminating on Transit Gateway with BGP preferring Direct Connect.",
                "distractors": [
                    ("Provision a second 1 Gbps Direct Connect dedicated line terminating into a separate regional colocation facility.", "A secondary physical Direct Connect line adds expensive carrier circuit and AWS hourly port charges unnecessary for an idle backup requirement."),
                    ("Run OpenVPN software appliances on EC2 instances across every VPC peered onto the corporate transit cluster.", "Self-hosting EC2 software VPN gateways introduces manual HA clustering, OS patching, and no native Transit Gateway BGP failover."),
                    ("Provision an AWS Storage Gateway Tape Gateway caching active subnet traffic locally during Direct Connect fiber cuts.", "Storage Gateway bridges backup data (S3/NFS/iSCSI); it cannot carry arbitrary corporate TCP/IP network routing traffic.")
                ],
                "why": "An AWS Site-to-Site VPN (~$0.05/hr) paired with BGP dynamic routing over Direct Connect delivers low-cost automated IPsec failover immediately whenever Direct Connect BGP peers drop.",
                "summary": "Pair AWS Direct Connect with a BGP-enabled AWS Site-to-Site VPN over the internet for cost-effective automated hybrid failover.",
                "doc": "https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/aws-direct-connect-site-to-site-vpn.html",
                "cheat": ["Direct Connect + VPN Backup = Low cost (pay ~$0.05/hr for VPN).", "Use BGP dynamic routing so Direct Connect wins normally and VPN activates on cut."]
            },
            {
                "examSet": "set-2",
                "title": "High-Resiliency Encrypted Direct Connect Backup for Healthcare",
                "scenario": "A hospital relies on 10 Gbps AWS Direct Connect circuits for EHR replication. Policy mandates encrypted automated failover across the public internet if Direct Connect fails, with zero manual route-table interventions during emergency incidents.",
                "question": "Which hybrid failover configuration delivers encrypted automated routing over public backup paths?",
                "correct": "Deploy an IPsec AWS Site-to-Site VPN onto Transit Gateway using dynamic BGP routing preferring Direct Connect as primary link.",
                "distractors": [
                    ("Create Static Routes inside VPC route tables pointing permanently toward the Site-to-Site VPN gateway above Direct Connect.", "Static VPN routes prevent automatic BGP health convergence—either forcing traffic onto VPN permanently or requiring manual edits."),
                    ("Configure an AWS Direct Connect Transit VIF without backup tunnels, trusting the carrier MPLS ring exclusively.", "Single-location carrier MPLS failures still drop Direct Connect access completely when no alternative physical or VPN path exists."),
                    ("Route private hospital EHR database traffic through public NAT Gateways over unencrypted HTTP proxies during outages.", "Sending clinical EHR database payloads unencrypted over public endpoints violates healthcare transport encryption rules.")
                ],
                "why": "Site-to-Site VPN establishes encrypted IPsec tunnels automatically; advertising identical VPC CIDRs over BGP ensures routers prefer Direct Connect routes normally and converge seamlessly onto IPsec VPN during outages.",
                "summary": "BGP over AWS Site-to-Site VPN creates encrypted IPsec backup paths that fail over automatically when Direct Connect drops.",
                "doc": "https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/aws-direct-connect-site-to-site-vpn.html",
                "cheat": ["Site-to-Site VPN = native IPsec encryption over the internet.", "Standard Direct Connect is unencrypted unless MACsec or VPN-over-DX is added."]
            },
            {
                "examSet": "set-3",
                "title": "IPsec Encryption End-to-End Over Direct Connect Circuits",
                "scenario": "A financial firm mandates a 10 Gbps dedicated private circuit (bypassing the public internet) AND end-to-end Layer 3 IPsec cryptographic encryption all the way from its on-premises edge router to the AWS Virtual Private Gateway or Transit Gateway.",
                "question": "Which AWS hybrid pattern provides dedicated private fiber combined with native AWS IPsec encryption?",
                "correct": "Provision a Direct Connect Public Virtual Interface and run a Site-to-Site IPsec VPN tunnel over the Direct Connect link.",
                "distractors": [
                    ("Deploy a Direct Connect Private Virtual Interface alone, which automatically encrypts every L3 frame with IPsec natively.", "Standard Direct Connect Private VIF traffic travels physically isolated yet unencrypted unless IPsec VPN or 10/100G MACsec is configured."),
                    ("Switch entirely to standard internet Site-to-Site VPN without Direct Connect to satisfy private-circuit mandates.", "Standard internet VPN routes packets across the public internet, violating the dedicated private physical circuit mandate."),
                    ("Configure an AWS Transit Gateway peering attachment using BGP route tables to encrypt all hybrid fiber packets automatically.", "Transit Gateway handles private inter-VPC/hybrid routing; standard Direct Connect fiber remains unencrypted unless IPsec VPN or MACsec is added.")
                ],
                "why": "Creating a Direct Connect Public VIF exposes AWS regional VPN endpoint IPs privately across the dedicated fiber circuit, letting the customer run IPsec Site-to-Site VPN directly across Direct Connect (an alternative on dedicated 10/100G ports is Layer 2 MACsec).",
                "summary": "Run AWS Site-to-Site VPN over a Direct Connect Public VIF (or MACsec at L2) when compliance requires encryption inside dedicated fiber.",
                "doc": "https://docs.aws.amazon.com/vpn/latest/s2svpn/vpn-over-direct-connect.html",
                "cheat": ["VPN over Direct Connect = Public VIF + Site-to-Site VPN -> end-to-end IPsec across private fiber!"]
            },
            {
                "examSet": "set-4",
                "title": "Prioritizing Direct Connect Over VPN Using BGP Attributes",
                "scenario": "A network architect links on-premises routers to AWS using both a Direct Connect connection and a backup Site-to-Site VPN over BGP. Outbound datacenter traffic toward AWS VPCs is asymmetrically taking the slower internet VPN path instead of Direct Connect.",
                "question": "Which BGP configuration across customer premises routers forces outbound traffic to prefer Direct Connect?",
                "correct": "Set higher BGP Local Preference on customer routers for Direct Connect paths.",
                "distractors": [
                    ("Set higher BGP Local Preference solely on the AWS Virtual Private Gateway without altering on-premises routers.", "Local Preference is non-transitive within iBGP; outbound traffic leaving customer routers requires tuning preference/MED on the on-premises router."),
                    ("Configure longer AS_PATH prepending on the Direct Connect BGP advertisements sent toward the customer router.", "Longer AS_PATH values make Direct Connect routes appear worse to BGP path selection, forcing even more traffic over the VPN!"),
                    ("Route identical CIDR summaries on Direct Connect while advertising more-specific /28 prefixes solely across VPN.", "Longest-prefix match always beats BGP path attributes—advertising more specific subnets on VPN guarantees VPN steals traffic permanently.")
                ],
                "why": "BGP selects longest-prefix match first and then highest `Local Preference` for outbound routing; raising Local Preference on routes learned over Direct Connect (and/or AS_PATH prepending on VPN) guarantees Direct Connect carries active outbound flows.",
                "summary": "Tune BGP Local Preference higher on Direct Connect (or longer AS_PATH on VPN) and keep prefixes matched so Direct Connect takes priority.",
                "doc": "https://docs.aws.amazon.com/directconnect/latest/UserGuide/routing-and-bgp.html",
                "cheat": ["BGP precedence: (1) Longest prefix match beats all -> (2) Highest Local Preference -> (3) Shortest AS_PATH."]
            }
        ]
    }
]

print(f"Domain 2 catalog loaded with {len(domain2_topics)} SC topics.")
