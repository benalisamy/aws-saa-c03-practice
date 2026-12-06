# scripts/multichoice_catalog.py
# 8 authentic "Select TWO" AWS SAA-C03 multi-choice topics (32 questions across 4 sets)
# Aligned with AWS Certified Solutions Architect - Associate (SAA-C03) psychometrics:
# - Exactly 5 options (A, B, C, D, E), exactly 2 correct answers
# - Balanced character lengths across all 5 options within every question
# - Diverse opening verbs/subjects with zero pattern tells or stem keyword leaks
# - Verified docs.aws.amazon.com links and tailored cheatSheet / incorrectReasons per set

MULTICHOICE_TOPICS = {
    # -------------------------------------------------------------------------
    # Topic 02: S3 Versioning & MFA Delete (Domain 1)
    # -------------------------------------------------------------------------
    2: {
        "set_variants": [
            {
                "title": "Protecting S3 Audit Archives via Versioning & MFA Delete",
                "scenario": "A bank stores audit logs and client statements in an Amazon S3 bucket. After an engineer accidentally deleted a production directory prefix, security policy mandates preventing accidental deletions and destructive overwrites while keeping continuous ingest intact.",
                "question": "Which combination of S3 controls protects objects from both accidental deletion and overwriting? (Select TWO.)",
                "options": [
                    ("Turn on Amazon S3 Versioning on the bucket so each upload or delete keeps recoverable versions.", True),
                    ("Attach an S3 bucket policy denying s3:DeleteObject only outside approved corporate NAT IP ranges.", False, "An S3 bucket policy can be edited or removed by privileged admins and still allows deletions from inside the corporate IPs."),
                    ("Enable Multi-Factor Authentication (MFA) Delete via AWS CLI using root account credentials.", True),
                    ("Configure S3 Intelligent-Tiering lifecycle rules so unaccessed versions move down to archive tiers.", False, "S3 Intelligent-Tiering reduces storage charges across access frequencies but does not stop deletions or overwrites."),
                    ("Associate an AWS WAF Web ACL directly with the S3 bucket blocking incoming HTTP DELETE calls.", False, "AWS WAF associates with CloudFront, Application Load Balancers, API Gateway, or AppSync—never directly with S3 buckets.")
                ],
                "summary": "S3 Versioning retains historical object versions upon overwrite or delete, while MFA Delete mandates root hardware MFA to purge versions permanently.",
                "why": "S3 Versioning turns overwrites into new Version IDs and standard deletes into reversible delete markers. Pairing it with MFA Delete forces physical MFA token validation using AWS account root credentials before permanently removing versions or suspending versioning.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/MFADelete.html",
                "cheat": [
                    "S3 Versioning: Converts overwrites into immutable Version IDs and deletes into reversible delete markers.",
                    "MFA Delete: Requires root account credentials + hardware/virtual MFA via CLI/API (`put-bucket-versioning --mfa`).",
                    "Cannot be enabled or turned off via the AWS Management Console UI."
                ]
            },
            {
                "title": "Defending SaaS Tenant Document Buckets Against Rogue Scripts",
                "scenario": "An enterprise SaaS platform ingests millions of revised tenant contracts into Amazon S3 daily. Management needs protection against faulty deployment scripts wiping or overwriting documents without interrupting write pipelines.",
                "question": "Which two Amazon S3 controls guard against destructive API overwrites and accidental purges? (Select TWO.)",
                "options": [
                    ("Apply an IAM permissions boundary across developer roles forbidding all Amazon S3 write actions.", False, "Revoking S3 write permissions breaks normal SaaS tenant document uploads across production."),
                    ("Activate Amazon S3 Versioning on the target bucket to maintain full revision history per key.", True),
                    ("Attach a Gateway VPC Endpoint to restrict bucket traffic strictly inside private VPC CIDR paths.", False, "Gateway VPC Endpoints isolate network paths internally yet still permit authorized API callers to delete objects."),
                    ("Configure MFA Delete on the versioned S3 bucket using root account multi-factor credentials.", True),
                    ("Turn on S3 Transfer Acceleration across edge endpoints to sync object copies faster externally.", False, "Transfer Acceleration optimizes client upload speed via CloudFront edges and provides zero deletion protection.")
                ],
                "summary": "Pairing S3 Versioning with MFA Delete protects live document repositories against erroneous API deletes without blocking writes.",
                "why": "S3 Versioning preserves every uploaded version automatically, while MFA Delete guarantees rogue IAM automation scripts cannot permanently purge object versions without physical MFA token authorization from the account root user.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html",
                "cheat": [
                    "Versioning preserves prior object versions seamlessly on continuous application PutObject uploads.",
                    "MFA Delete protects stored versions from programmatic Purge/DeleteVersion loops executed by compromised IAM roles."
                ]
            },
            {
                "title": "Anti-Tampering Safeguards for Healthcare S3 Scan Archives",
                "scenario": "A healthcare provider stores diagnostic scans in Amazon S3. Compliance auditors require proof that disgruntled staff or compromised IAM admin roles cannot permanently delete or silently overwrite existing scans while doctors append new revisions.",
                "question": "Which pair of S3 safeguards fulfills these anti-tampering and audit mandates? (Select TWO.)",
                "options": [
                    ("Enable MFA Delete via AWS CLI using root credentials to lock permanent version deletions.", True),
                    ("Apply default SSE-S3 server-side encryption across every healthcare storage bucket prefix.", False, "Server-side encryption guards confidential bytes at rest against unauthorized disk reads, not API object deletion."),
                    ("Turn on Amazon S3 Versioning so appended uploads create distinct recoverable version IDs.", True),
                    ("Schedule an AWS Config rule hourly to regenerate deleted S3 objects directly from log trails.", False, "AWS Config tracks resource configuration compliance and cannot restore overwritten object payload bytes."),
                    ("Store incoming diagnostic scans inside Glacier Flexible Retrieval via S3 Lifecycle rules.", False, "Glacier lifecycle rules lower cold storage pricing rather than preventing privileged IAM deletion or overwrite calls.")
                ],
                "summary": "S3 Versioning and MFA Delete isolate historical scan versions and stop compromised IAM admins from purging data.",
                "why": "S3 Versioning records immutable Version IDs for every scan uploaded by clinicians, and MFA Delete ensures even compromised IAM Administrators cannot purge versions or disable versioning without root MFA authentication.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/MFADelete.html",
                "cheat": [
                    "Compromised IAM AdministratorAccess users still cannot execute permanent S3 version deletions without root + MFA."
                ]
            },
            {
                "title": "Recoverable Master Media Storage with Versioning & MFA Delete",
                "scenario": "A digital studio collaborates globally on master media assets inside a central Amazon S3 bucket. Following an accidental CLI sync wipe, studio leadership needs immediate overwrite protection and strict guardrails on permanent deletion.",
                "question": "Which combination of S3 features protects the master studio bucket cleanly? (Select TWO.)",
                "options": [
                    ("Enable Amazon S3 Versioning on the bucket so deletes place reversible delete markers.", True),
                    ("Activate S3 Cross-Region Replication immediately without turning on Versioning at the source.", False, "S3 Cross-Region Replication strictly refuses activation unless S3 Versioning is already turned on."),
                    ("Enable MFA Delete through the AWS CLI using root credentials and an active MFA device.", True),
                    ("Use CloudFront with Origin Access Control (OAC) for edge asset bucket security.", False, "CloudFront OAC restricts public bucket reads cleanly but cannot stop S3 API writes or internal deletions."),
                    ("Attach IAM permission boundaries stopping studio engineers from provisioning new S3 buckets.", False, "Blocking new bucket creation does nothing to guard existing objects inside the master studio bucket.")
                ],
                "summary": "Enabling S3 Versioning and MFA Delete ensures studio deletes remain reversible and blocks unauthenticated permanent purges.",
                "why": "Versioning preserves every version of master studio files (with normal deletes writing reversible delete markers), while MFA Delete enforces hardware/virtual MFA validation from the root user for permanent deletion or versioning suspension.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html",
                "cheat": [
                    "Standard `s3:DeleteObject` without a VersionId inserts a reversible Delete Marker when Versioning is active.",
                    "Deleting a specific VersionId or disabling Versioning requires root + MFA when MFA Delete is set."
                ]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # Topic 14: AWS WAF Rate-Based Rules & Shield Advanced (Domain 1)
    # -------------------------------------------------------------------------
    14: {
        "set_variants": [
            {
                "title": "Mitigating Volumetric & HTTP Floods via CloudFront, WAF & Shield",
                "scenario": "A fintech brokerage serves an online trading portal behind an Application Load Balancer. Frequent volumetric UDP floods and rapid HTTP login bursts overwhelm origin servers and block legitimate traders.",
                "question": "Which combination of edge security controls mitigates both volumetric and Layer 7 floods? (Select TWO.)",
                "options": [
                    ("Deploy Amazon CloudFront ahead of the ALB and enable AWS Shield Advanced protection.", True),
                    ("Migrate all backend trading web servers onto Dedicated EC2 Instances in multiple AZs.", False, "Dedicated Instances isolate hypervisor tenancy for licensing compliance rather than filtering malicious network floods."),
                    ("Associate an AWS WAF Web ACL carrying rate-based rules directly onto CloudFront.", True),
                    ("Attach Elastic Fabric Adapters (EFAs) to trading hosts to expand network bandwidth.", False, "EFAs accelerate cluster MPI HPC communication inside VPCs and provide no public web DDoS filtering."),
                    ("Run an Amazon ElastiCache cluster inside public subnets ahead of web HTTP listeners.", False, "ElastiCache is a private in-memory store rather than an edge reverse proxy or HTTP flood firewall.")
                ],
                "summary": "CloudFront + AWS Shield Advanced absorbs network-layer floods globally while AWS WAF rate-based rules block abusive HTTP IPs.",
                "why": "CloudFront disperses Layer 3/4 floods across AWS edge locations with AWS Shield Advanced offering DDoS detection, cost protection, and 24/7 SRT access. AWS WAF rate-based rules automatically throttle IPs breaching 5-minute HTTP thresholds.",
                "doc": "https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-type-rate-based.html",
                "cheat": [
                    "AWS WAF Rate-Based Rules evaluate rolling 5-minute windows (min threshold 100 requests per IP/key).",
                    "AWS Shield Advanced protects CloudFront, ALB, NLB/Global Accelerator, Route 53 + adds auto-scaling cost protection."
                ]
            },
            {
                "title": "Defending Flash Sales Against Botnet Credential Stuffing",
                "scenario": "During retail flash sales, distributed botnets hit login endpoints with credential stuffing floods at Layer 7, causing legitimate checkout sessions to time out at backend Application Load Balancers.",
                "question": "Which pair of edge controls absorbs traffic spikes and blocks abusive bots? (Select TWO.)",
                "options": [
                    ("Attach an AWS WAF Web ACL with rate-based throttling rules targeting login endpoints.", True),
                    ("Set EC2 Auto Scaling group ceilings to 200 nodes to absorb incoming bot HTTP floods.", False, "Scaling compute to serve malicious bots multiplies cloud expenses without stopping credential stuffing attacks."),
                    ("Route traffic through Amazon CloudFront protected by AWS Shield Advanced at AWS edges.", True),
                    ("Deploy AWS Network Firewall gateways inside private subnets behind the web ALB.", False, "Private subnet Network Firewall sees traffic after the public ALB is already saturated at the edge."),
                    ("Provision an Amazon RDS Multi-AZ DB cluster with two readable standbys for login checks.", False, "Scaling SQL read capacity fails to protect front-end load balancers from HTTP request exhaustion.")
                ],
                "summary": "AWS WAF rate-based rules throttle credential-stuffing bots while CloudFront with Shield Advanced protects origin capacity.",
                "why": "AWS WAF rate-based statements inspect HTTP Layer 7 traffic and block aggressive client IPs before reaching origins. CloudFront paired with Shield Advanced terminates floods across global edge POPs and guards origin scaling spend.",
                "doc": "https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html",
                "cheat": [
                    "Always drop malicious Layer 7 bot bursts at CloudFront + AWS WAF instead of auto-scaling origin EC2/RDS capacity."
                ]
            },
            {
                "title": "High-Assurance Gov Portal DDoS Protection with SRT Support",
                "scenario": "A public citizen services portal requires automated Layer 7 abusive-IP throttling alongside 24/7 access to specialized AWS DDoS response engineers during active security incidents.",
                "question": "Which pair of AWS security services meets these strict public-portal protection mandates? (Select TWO.)",
                "options": [
                    ("Enable AWS Shield Advanced on edge endpoints for 24/7 Shield Response Team support.", True),
                    ("Attach an AWS WAF Web ACL configured with rate-based rules to throttle request surges.", True),
                    ("Run Amazon Inspector agentless EC2 vulnerability scans every hour to spot web floods.", False, "Amazon Inspector discovers OS CVEs and network exposure rather than blocking active incoming HTTP floods."),
                    ("Configure AWS Site-to-Site VPN IPsec tunnels from every public citizen web browser.", False, "Site-to-Site VPN bridges fixed corporate branch routers, not millions of ephemeral public internet browsers."),
                    ("Deploy public web tiers on EC2 Dedicated Hosts to block volumetric DDoS packets inline.", False, "Dedicated Hosts satisfy single-tenant hardware compliance rather than filtering volumetric DDoS floods.")
                ],
                "summary": "AWS Shield Advanced (with 24/7 SRT access) plus AWS WAF rate-based rules delivers high-assurance public DDoS protection.",
                "why": "AWS Shield Advanced includes 24/7 direct access to the AWS Shield Response Team (SRT) for custom attack mitigation alongside cost protection, while AWS WAF rate-based rules automate per-IP Layer 7 throttling.",
                "doc": "https://docs.aws.amazon.com/waf/latest/developerguide/shield-advanced-srt.html",
                "cheat": [
                    "Shield Response Team (SRT) escalation is a hallmark requirement pointing directly to AWS Shield Advanced."
                ]
            },
            {
                "title": "Low-Latency UDP Gaming Matchmaking Defense via Global Accelerator",
                "scenario": "A multiplayer gaming service communicates over custom UDP and TCP protocols globally. Rival actors launch SYN floods and UDP reflection attacks against regional game servers, driving severe player lag.",
                "question": "Which combination delivers low-latency global ingestion and edge DDoS defense for non-HTTP UDP/TCP?",
                "options": [
                    ("Deploy AWS Global Accelerator static anycast IPs ahead of regional game endpoints.", True),
                    ("Enable AWS Shield Advanced automatic mitigation on Global Accelerator endpoints.", True),
                    ("Use Amazon Aurora Global Database write forwarding to sync matchmaking tables globally.", False, "Aurora Global Database replicates SQL tables rather than defending public UDP/TCP gaming endpoints against SYN floods."),
                    ("Deploy standalone EC2 Auto Scaling groups inside every player country with simple scaling.", False, "Launching raw public EC2 fleets per country still exposes origin ports to volumetric UDP reflection attacks."),
                    ("Configure AWS Transit Gateways across consumer home broadband networks worldwide over fiber.", False, "Transit Gateway peers corporate VPCs and DX circuits, not unauthenticated public consumer home routers.")
                ],
                "summary": "AWS Global Accelerator with AWS Shield Advanced ingests global UDP/TCP traffic at the nearest edge POP while scrubbing DDoS.",
                "why": "Unlike HTTP/HTTPS-only CloudFront, AWS Global Accelerator supports raw TCP and UDP over two static anycast IPs routed across AWS's private backbone, while Shield Advanced mitigates Layer 3/4 floods at AWS edges.",
                "doc": "https://docs.aws.amazon.com/global-accelerator/latest/dg/about-shield.html",
                "cheat": [
                    "HTTP/HTTPS global edge + DDoS = CloudFront + WAF + Shield Advanced.",
                    "Non-HTTP TCP/UDP global edge + DDoS = AWS Global Accelerator + Shield Advanced."
                ]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # Topic 21: Amazon SQS Dead-Letter Queues (DLQ) & Redrive (Domain 2)
    # -------------------------------------------------------------------------
    21: {
        "set_variants": [
            {
                "title": "Isolating Poison-Pill SQS Messages & Alerting on DLQ Depth",
                "scenario": "An order fulfillment microservice polls messages from an Amazon SQS standard queue. Malformed payloads fail repeatedly, crashing consumers and stalling queue drain for healthy orders.",
                "question": "Which two configurations isolate malformed messages and alert engineers immediately? (Select TWO.)",
                "options": [
                    ("Attach an SQS dead-letter queue redrive policy specifying a maxReceiveCount threshold.", True),
                    ("Set the primary queue Visibility Timeout to 12 hours across consumer worker groups.", False, "Raising visibility timeout hides failed messages temporarily up to 12 hours without isolating poison payloads."),
                    ("Set a CloudWatch alarm on ApproximateNumberOfMessagesVisible for the dead-letter queue.", True),
                    ("Switch the standard queue directly to an Amazon SNS topic with raw message delivery on.", False, "SNS topics push ephemeral pub/sub alerts and lack persistent queue buffering or DLQ isolation for workers."),
                    ("Run an EventBridge cron job purging unconsumed primary queue messages every 15 minutes.", False, "Purging active queues destroys legitimate customer orders alongside corrupted poison-pill payloads.")
                ],
                "summary": "An SQS redrive policy (`maxReceiveCount`) isolates poison messages into a DLQ while a CloudWatch alarm on DLQ depth alerts operators.",
                "why": "Setting `maxReceiveCount` sends repeatedly failing messages cleanly to a same-type SQS DLQ so healthy orders keep flowing, while alerting on the DLQ's `ApproximateNumberOfMessagesVisible` metric notifies engineers on the first poison pill.",
                "doc": "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html",
                "cheat": [
                    "DLQ must match source queue type (Standard -> Standard, FIFO -> FIFO).",
                    "Monitor `ApproximateNumberOfMessagesVisible > 0` on the DLQ via CloudWatch Alarms."
                ]
            },
            {
                "title": "Unblocking SQS FIFO Message Groups with DLQ Redrive",
                "scenario": "A ledger service uses Amazon SQS FIFO queues to enforce strict per-account sequence. When one malformed payload crashes validation, every subsequent message in that MessageGroupId stalls behind it.",
                "question": "Which actions clear stalled FIFO message groups and replay fixed records afterward? (Select TWO.)",
                "options": [
                    ("Attach an SQS FIFO dead-letter queue with a maxReceiveCount limit onto the main queue.", True),
                    ("Configure a 60-second primary FIFO retention limit so stalled records drop automatically.", False, "Expiring records in 60 seconds causes silent financial data loss before engineers can inspect errors."),
                    ("Run an SQS DLQ Redrive task after fixing bugs to replay failed items back to the main queue.", True),
                    ("Update producer calls to omit MessageDeduplicationId fields during ledger event retries.", False, "Removing deduplication IDs breaks exactly-once semantics and does not unblock failing group heads."),
                    ("Route incoming ledger events through an Application Load Balancer directly across FIFO queues.", False, "ALBs route HTTP/HTTPS requests to compute targets rather than managing SQS queue delivery.")
                ],
                "summary": "Pairing a FIFO DLQ with SQS DLQ Redrive ejects head-of-line poison messages and replays them cleanly once patched.",
                "why": "In SQS FIFO, a repeating poison message blocks its entire MessageGroupId. Configuring a FIFO DLQ ejects the failing item after `maxReceiveCount` tries so later items proceed, and native SQS DLQ Redrive safely replays stored failures after schema fixes.",
                "doc": "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html",
                "cheat": [
                    "SQS FIFO DLQ eliminates head-of-line blocking per `MessageGroupId` after `maxReceiveCount`."
                ]
            },
            {
                "title": "Encrypting Audit DLQs with KMS CMK & Redrive Allow Policies",
                "scenario": "A regulated audit platform queues sensitive financial events asynchronously. Security rules mandate end-to-end KMS CMK encryption for isolated failed payloads and strict authorization over which queues may send items to the DLQ.",
                "question": "Which pair of SQS settings enforces compliance across failed audit messages? (Select TWO.)",
                "options": [
                    ("Enable server-side encryption on the dead-letter queue using an AWS KMS Customer Managed Key.", True),
                    ("Configure the dead-letter queue Redrive Allow Policy to approved source queue ARNs only.", True),
                    ("Attach a public wildcard Principal ('*') permission inside the SQS queue access policy.", False, "Granting wildcard Principal ('*') access in an SQS resource policy exposes queues publicly and violates least privilege."),
                    ("Set dead-letter queue message retention down to 1 hour to minimize stored audit footprint.", False, "A 1-hour retention ceiling risks permanently purging unreviewed audit payloads prior to responder triage."),
                    ("Apply S3 Object Lock Compliance Mode settings directly onto the SQS dead-letter queue.", False, "S3 Object Lock enforces bucket immutability strictly for Amazon S3 objects, never Amazon SQS queues.")
                ],
                "summary": "KMS CMK encryption protects failed payload confidentiality, while DLQ Redrive Allow Policies govern approved source queues.",
                "why": "Configuring KMS Customer Managed Keys encrypts message bodies inside SQS at rest under strict key governance, while `byQueue` Redrive Allow Policies authorize only designated source queue ARNs to route failed payloads into the sensitive DLQ.",
                "doc": "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html",
                "cheat": [
                    "Redrive Allow Policy options: `allowAll`, `denyAll`, or `byQueue` (recommended least privilege)."
                ]
            },
            {
                "title": "Automating Poison-Message Isolation and Triage Triggers",
                "scenario": "A global shipping pipeline connects producers and AWS Lambda consumers over Amazon SQS. Regional port outages occasionally inject invalid manifests that loop indefinitely, requiring automated payload isolation and automated incident triage.",
                "question": "Which combination isolates poison payloads and triggers automated Lambda diagnostics? (Select TWO.)",
                "options": [
                    ("Attach an SQS dead-letter queue redrive policy using a strict maxReceiveCount limit.", True),
                    ("Trigger an EventBridge rule from a CloudWatch alarm once DLQ depth exceeds zero.", True),
                    ("Place regional SQS poll calls behind AWS Global Accelerator static anycast IP endpoints.", False, "AWS Global Accelerator sits ahead of ALBs, NLBs, or EC2 instances—not regional AWS API queues."),
                    ("Configure Route 53 latency routing policies pointing directly between regional SQS endpoints.", False, "Route 53 latency DNS records cannot route queue polling state or isolate failing poison payloads."),
                    ("Attach EBS Multi-Attach storage volumes directly onto SQS queue partitions for recovery.", False, "Amazon SQS is a fully serverless managed queue service that does not attach customer EBS volumes.")
                ],
                "summary": "SQS DLQs isolate broken payloads automatically, and CloudWatch Alarm -> EventBridge invokes automated Lambda diagnostics.",
                "why": "Attaching a DLQ with `maxReceiveCount` stops poison messages from blocking Lambda concurrency. Creating a CloudWatch Alarm on `ApproximateNumberOfMessagesVisible > 0` emits an Alarm State Change event natively into Amazon EventBridge to invoke an automated diagnostic Lambda.",
                "doc": "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html",
                "cheat": [
                    "CloudWatch Alarm state-change -> EventBridge rule -> Lambda/SNS automates zero-polling DLQ triage."
                ]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # Topic 34: Amazon RDS Read Replicas & Multi-AZ (Domain 2)
    # -------------------------------------------------------------------------
    34: {
        "set_variants": [
            {
                "title": "Scaling E-Commerce Reporting Reads with Multi-AZ Resilience",
                "scenario": "An online retailer runs its transactional store on Amazon RDS for MySQL. Heavy reporting queries during flash sales spike primary CPU to 100%, stalling live customer checkouts while requiring automatic standby availability.",
                "question": "Which two RDS features offload reporting read queries and keep primary transactions resilient? (Select TWO.)",
                "options": [
                    ("Enable Amazon RDS Multi-AZ deployment for synchronous standby replication and auto-failover.", True),
                    ("Provision Amazon RDS Read Replicas and point BI reporting services to replica endpoints.", True),
                    ("Switch the RDS instance class vertically to db.m5.24xlarge daily via scheduled Lambda reboots.", False, "Modifying instance classes triggers downtime reboots during busy shopping hours and wastes idle compute."),
                    ("Migrate relational order tables onto Amazon DynamoDB provisioned at 100 read units.", False, "Rewriting transactional relational SQL joins onto DynamoDB requires heavy refactoring and breaks ACID schemas."),
                    ("Attach Amazon FSx for Windows File Server onto the MySQL instance to store live binlogs.", False, "RDS manages database storage internally and cannot attach external FSx SMB file shares.")
                ],
                "summary": "RDS Multi-AZ delivers synchronous automated failover while RDS Read Replicas offload read-only reporting load safely.",
                "why": "Multi-AZ maintains a synchronous standby in another AZ for sub-minute zero-data-loss failover, whereas Read Replicas asynchronously receive changes and expose separate read endpoints so BI reporting never saturates the primary writer.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html",
                "cheat": [
                    "Multi-AZ (1 Standby) = High Availability (synchronous, standby does NOT serve reads in standard RDS).",
                    "Read Replica = Read Scaling + DR (asynchronous, separate endpoint)."
                ]
            },
            {
                "title": "Separating SaaS Dashboard Reads & Zero-Touch Patch Failover",
                "scenario": "A SaaS analytics portal hits 95% CPU on Amazon RDS PostgreSQL from heavy customer search dashboards, and leadership mandates zero-interrupt failover across Availability Zones during hardware issues or maintenance.",
                "question": "Which combination of RDS features scales read throughput and protects availability? (Select TWO.)",
                "options": [
                    ("Create Amazon RDS Read Replicas across AZs and route search dashboards to replica endpoints.", True),
                    ("Run the primary PostgreSQL database in Multi-AZ mode for automated zone failover recovery.", True),
                    ("Configure automated RDS snapshots taken every 5 minutes as queryable analytics read endpoints.", False, "Automated snapshots reside as immutable backup objects on S3 and cannot execute live SQL queries."),
                    ("Enable AWS Transit Gateway inter-region peering to speed SQL TCP connection establishment.", False, "Transit Gateway reduces multi-VPC network hops rather than offloading heavy SQL CPU utilization."),
                    ("Replace transactional SaaS databases completely with Amazon Athena querying S3 Standard-IA.", False, "Amazon Athena is a serverless OLAP batch query engine unsuited for transactional SaaS portal updates.")
                ],
                "summary": "RDS Read Replicas offload search dashboard CPU while Multi-AZ automates failover during hardware faults or maintenance.",
                "why": "Separating read-heavy dashboard queries onto Read Replicas protects transactional writer CPU, while Multi-AZ automatically fails over DNS to a synchronous standby during planned minor patching or AZ failures.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html",
                "cheat": [
                    "RDS Multi-AZ maintenance performs upgrades on standby first, then promotes standby to minimize downtime."
                ]
            },
            {
                "title": "Encrypted Healthcare Audit Read Endpoints on Multi-AZ RDS",
                "scenario": "A hospital EHR runs on Amazon RDS. Auditors demand encrypted storage under Customer Managed Keys, automated Multi-AZ disaster recovery, and isolated read-only endpoints so external audit queries cannot degrade patient updates.",
                "question": "Which pair of RDS controls meets healthcare encryption, HA, and audit-isolation mandates? (Select TWO.)",
                "options": [
                    ("Deploy an encrypted Amazon RDS Multi-AZ instance backed by a KMS Customer Managed Key.", True),
                    ("Attach an encrypted RDS Read Replica dedicated to read-only compliance auditor queries.", True),
                    ("Configure Amazon RDS Proxy in front of the primary writer to route auditor SELECT queries to standby nodes.", False, "Standard RDS Multi-AZ standby instances are passive and cannot serve read-only queries even behind RDS Proxy."),
                    ("Deploy an AWS Network Firewall inline inside the database subnet to decrypt and audit SQL statements.", False, "Network Firewall filters VPC packet flows and does not provide encrypted read isolation or DB storage encryption."),
                    ("Enable Amazon CloudWatch Logs exports for PostgreSQL slow queries without encrypting the RDS volume.", False, "Exporting logs to CloudWatch does not satisfy storage encryption at rest or isolate heavy auditor reads.")
                ],
                "summary": "Multi-AZ RDS with KMS CMK protects core EHR availability and encryption, while a dedicated Read Replica isolates audit SQL load.",
                "why": "KMS CMK encryption on a Multi-AZ RDS cluster encrypts primary storage, automated snapshots, and the synchronous standby transparently, while an encrypted Read Replica lets auditors query safely without impacting clinical writes.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html",
                "cheat": [
                    "To encrypt an unencrypted RDS DB: snapshot -> copy snapshot with KMS enabled -> restore encrypted DB -> encrypt new replicas."
                ]
            },
            {
                "title": "Reducing European Catalog Latency with Cross-Region RDS Replicas",
                "scenario": "A streaming platform houses its primary RDS PostgreSQL database in `us-east-1`, yet European users in `eu-west-1` see sluggish catalog loads. Management wants fast European reads alongside regional DR capability and primary AZ HA.",
                "question": "Which two RDS architectural choices lower European read latency and strengthen disaster resilience? (Select TWO.)",
                "options": [
                    ("Create an Amazon RDS Cross-Region Read Replica in eu-west-1 for local European read queries.", True),
                    ("Run the primary us-east-1 RDS instance in Multi-AZ mode for local zone resilience.", True),
                    ("Establish AWS Direct Connect links from subscriber home fiber routers straight to us-east-1.", False, "Direct Connect links enterprise data centers and colocation cages to AWS, never millions of consumer homes."),
                    ("Migrate relational catalog tables onto a single-region DynamoDB cluster inside us-east-1.", False, "A single-region us-east-1 database still forces transatlantic round-trips from Europe."),
                    ("Attach Amazon FSx for Lustre inside eu-west-1 to serve RDS PostgreSQL files over SMB.", False, "FSx for Lustre is an HPC POSIX file system unable to serve live managed RDS PostgreSQL SQL endpoints.")
                ],
                "summary": "Cross-Region Read Replicas serve European reads locally while primary Multi-AZ guards against local `us-east-1` AZ outages.",
                "why": "Placing an RDS Read Replica in `eu-west-1` cuts transatlantic round-trip latency for catalog reads and provides a warm promotable regional DR copy, while Multi-AZ in `us-east-1` ensures automated AZ failover.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.XRTopology.html",
                "cheat": [
                    "Cross-Region RDS Read Replica = lower global read latency + Cross-Region DR (asynchronous replication)."
                ]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # Topic 36: AWS Direct Connect & Hybrid Redundancy (Domain 2)
    # -------------------------------------------------------------------------
    36: {
        "set_variants": [
            {
                "title": "Dedicated Direct Connect Primary with Low-Cost VPN Backup",
                "scenario": "A financial firm links its corporate data center to multiple VPCs through AWS Transit Gateway. Architects need predictable dedicated fiber throughput normally plus automated, economical failover if the single Direct Connect circuit breaks.",
                "question": "Which combination delivers dedicated bandwidth alongside cost-effective automated backup? (Select TWO.)",
                "options": [
                    ("Provision an AWS Direct Connect connection with a Transit Virtual Interface to Transit Gateway.", True),
                    ("Configure an IPsec AWS Site-to-Site VPN using dynamic BGP routing over internet as failover.", True),
                    ("Deploy EC2 software routers across three subnets to manage a custom Transit VPC overlay.", False, "Self-managed EC2 Transit VPC overlays add patching, throughput caps, and operational overhead over Transit Gateway."),
                    ("Point AWS Global Accelerator static anycast IPs back to internal private subnet CIDRs.", False, "Global Accelerator serves public internet ingress via anycast IPs rather than terminating private hybrid circuits."),
                    ("Configure Route 53 latency records routing directly onto corporate on-premises WAN routers.", False, "Route 53 returns DNS answers and cannot establish encrypted hybrid routing tunnels or physical fiber failover.")
                ],
                "summary": "A Direct Connect Transit VIF provides high-speed private access while BGP-enabled Site-to-Site VPN delivers low-cost automated backup.",
                "why": "Terminating Direct Connect via a Transit VIF directly on AWS Transit Gateway offers dedicated low-latency throughput. Pairing an IPsec Site-to-Site VPN over the public internet (~$0.05/hr) using BGP dynamic routing fails over automatically whenever Direct Connect BGP drops.",
                "doc": "https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/aws-direct-connect-site-to-site-vpn.html",
                "cheat": [
                    "Transit VIF = Direct Connect -> Transit Gateway (up to multiple VPCs across one attachment).",
                    "Low-cost DR backup for single DX = Site-to-Site VPN + BGP dynamic routing."
                ]
            },
            {
                "title": "Maximum Direct Connect Resiliency Using Dual Locations",
                "scenario": "A hospital transfers continuous 10 Gbps clinical imaging streams between local PACS archives and AWS VPCs. Clinical SLA mandates maximum high availability with active/active failover eliminating single-facility outages.",
                "question": "Which combination eliminates carrier location single points of failure while maximizing throughput? (Select TWO.)",
                "options": [
                    ("Provision dual Direct Connect circuits terminating at two distinct Direct Connect locations.", True),
                    ("Establish active/active BGP peering sessions across both Direct Connect virtual interfaces.", True),
                    ("Schedule AWS Snowball Edge storage appliances daily between hospital racks and AWS.", False, "Physical Snowball shipments take days per transfer cycle rather than carrying continuous 10 Gbps live replication."),
                    ("Deploy a Storage Gateway Tape Gateway in a public subnet for synchronous network bursts.", False, "Tape Gateway archives backup virtual tapes asymmetrically into S3/Glacier rather than carrying live 10 Gbps clinical streams."),
                    ("Use Amazon CloudFront edge caching to buffer internal LAN clinical imaging traffic.", False, "CloudFront accelerates public HTTP/HTTPS edge fetches rather than internal private hospital-to-VPC traffic.")
                ],
                "summary": "Dual Direct Connect links across separate Direct Connect locations with active/active BGP eliminate location-level outages.",
                "why": "Terminating two physical Direct Connect circuits at distinct DX locations guarantees no shared power/telco cage kills both links simultaneously, while active/active ECMP BGP load-balances traffic and shifts automatically on failure.",
                "doc": "https://docs.aws.amazon.com/directconnect/latest/UserGuide/resiliency-models.html",
                "cheat": [
                    "High Resiliency = 2 DX links at 2 locations; Maximum Resiliency = 2 links at each of 2 DX locations (4 total)."
                ]
            },
            {
                "title": "Encrypting Dedicated Direct Connect Traffic End-to-End with IPsec",
                "scenario": "A defense contractor must interconnect its classified lab with an AWS VPC over a dedicated private line without traversing public internet ISP hops, and regulations mandate IPsec cryptographic encryption on all traffic.",
                "question": "Which pair of networking configurations provides private dedicated transit with IPsec encryption? (Select TWO.)",
                "options": [
                    ("Provision an AWS Direct Connect dedicated circuit via a Public Virtual Interface.", True),
                    ("Run an AWS Site-to-Site VPN IPsec tunnel over the Direct Connect circuit.", True),
                    ("Attach an Internet Gateway directly onto private subnets to allow native SSH management.", False, "Attaching an Internet Gateway breaks strict private isolation mandates and fails defense compliance audits."),
                    ("Configure an Amazon Route 53 Private Hosted Zone with DNSSEC to encrypt Direct Connect traffic.", False, "DNSSEC signs DNS lookup records and does not encrypt data-plane Layer 3 traffic crossing Direct Connect."),
                    ("Place an AWS WAF Web ACL on an Application Load Balancer in front of Direct Connect routers.", False, "AWS WAF inspects HTTP web endpoints and cannot encrypt Layer 3 hybrid Direct Connect fiber packets.")
                ],
                "summary": "Running AWS Site-to-Site VPN over Direct Connect Public VIF combines dedicated private fiber with end-to-end IPsec encryption.",
                "why": "Standard AWS Direct Connect circuits are dedicated private links without built-in IPsec. Layering an AWS Site-to-Site VPN over a Direct Connect Public VIF ensures every packet travels exclusively across the private DX fiber while encrypted via IPsec (10/100G dedicated ports also support MACsec).",
                "doc": "https://docs.aws.amazon.com/vpn/latest/s2svpn/vpn-over-direct-connect.html",
                "cheat": [
                    "IPsec VPN over Direct Connect uses a Public VIF on DX terminating on AWS VPN endpoint IPs (privately routed over DX)."
                ]
            },
            {
                "title": "Global Hub-and-Spoke Multi-Region Connectivity via DX Gateway",
                "scenario": "A multinational engineering firm runs offices in London, Tokyo, and New York needing private access to shared databases across `us-east-1` and `us-west-2`, managed centrally without brittle full-mesh peering.",
                "question": "Which two networking components simplify multi-region hybrid interconnect at global scale? (Select TWO.)",
                "options": [
                    ("Create an AWS Direct Connect Gateway bridging Direct Connect links across Regions.", True),
                    ("Deploy regional AWS Transit Gateways connected globally via Transit Gateway peering.", True),
                    ("Configure manual full-mesh VPC Peering links across every VPC in both AWS Regions.", False, "Full-mesh VPC peering scales poorly (`N*(N-1)/2` links) and prohibits transitive routing from hybrid DX circuits."),
                    ("Configure Route 53 Geoproximity traffic routing across overlapping corporate VPC CIDR blocks.", False, "Geoproximity steering answers DNS lookups and establishes neither BGP routing nor hybrid transit."),
                    ("Deploy AWS PrivateLink Interface Endpoints directly inside corporate LAN routers.", False, "PrivateLink Interface Endpoints live inside AWS VPC subnets rather than bare corporate on-premises routers.")
                ],
                "summary": "Direct Connect Gateway paired with peered regional Transit Gateways delivers global, non-mesh hybrid routing across Regions.",
                "why": "Direct Connect Gateway enables one Direct Connect circuit in any DX location to attach to Transit Gateways across multiple AWS Regions, while Transit Gateway Inter-Region Peering routes inter-VPC traffic cleanly over AWS private fiber.",
                "doc": "https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-gateways.html",
                "cheat": [
                    "Direct Connect Gateway: Global bridge attaching DX circuits cleanly to VPC VGWs or Transit Gateways across Regions."
                ]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # Topic 42: AWS Lambda in VPC Subnet Sizing & ENI Exhaustion (Domain 3)
    # -------------------------------------------------------------------------
    42: {
        "set_variants": [
            {
                "title": "Diagnosing EC2ThrottledException in Small Lambda VPC Subnets",
                "scenario": "A payments service invokes VPC-attached AWS Lambda functions inside one shared `10.0.1.0/27` private subnet to hit an internal RDS cluster. During flash surges alongside auto-scaling services, invocations fail with `EC2ThrottledException`.",
                "question": "Which two infrastructure bottlenecks most likely trigger `EC2ThrottledException`? (Select TWO.)",
                "options": [
                    ("Concurrent VPC scaling exhausted free private IPv4 addresses in the /27 subnet.", True),
                    ("Account VPC Elastic Network Interface (ENI) quotas reached the regional limit.", True),
                    ("Unconfigured default Internet Gateway routes in private route tables dropped traffic.", False, "Private VPC Lambda functions access the internet via NAT Gateways or VPC Endpoints, never directly via an IGW."),
                    ("Execution IAM roles omitted logs:PutLogEvents permissions on CloudWatch log groups.", False, "Missing CloudWatch Logs permissions silence invocation logs silently rather than raising `EC2ThrottledException`."),
                    ("Security Group egress rules on the Lambda function restricted TCP access to port 80.", False, "Port blocks inside Security Groups cause socket connection timeouts, never `EC2ThrottledException`.")
                ],
                "summary": "`EC2ThrottledException` during VPC Lambda init happens when the subnet lacks free private IPs or hits account ENI quotas.",
                "why": "Although modern AWS Lambda shares Hyperplane ENIs per unique `(subnet, security group)` tuple per function, a tiny `/27` subnet (only 27 usable IPs) shared with other services or rapid multi-function scaling bursts exhausts private IPs or hits regional ENI limits, throwing `EC2ThrottledException`.",
                "doc": "https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-networking.html",
                "cheat": [
                    "Subnet `/27` = 32 minus 5 AWS reserved = only 27 usable IPs.",
                    "Hyperplane ENIs share across execution environments of the same `(subnet, security group)`—yet narrow subnets or ENI quotas still throttle."
                ]
            },
            {
                "title": "Eliminating VPC Lambda ENI Throttling Across Multi-AZ Subnets",
                "scenario": "A crypto market feed spins up hundreds of distinct VPC-attached AWS Lambda functions concurrently inside a single private subnet to update ElastiCache. Volatility bursts trigger `EC2ThrottledException` scaling alerts.",
                "question": "Which two remediations resolve network-interface throttling for Lambda functions inside subnets? (Select TWO.)",
                "options": [
                    ("Attach the Lambda functions to multiple larger private subnets across separate AZs.", True),
                    ("Apply for an increase in the regional VPC Elastic Network Interface service quota.", True),
                    ("Deploy an Amazon RDS Read Replica backed by Aurora Storage with Multi-AZ automated failover turned on.", False, "Standard RDS Read Replicas support read scaling/failover; they do not fix Lambda VPC subnet IP exhaustion."),
                    ("Route all VPC traffic through an AWS Transit Gateway attachment to an isolated public NAT Gateway.", False, "Routing outbound traffic via Transit Gateway does not add free private IPv4 addresses or ENI quotas for Lambda inside the subnet."),
                    ("Set Lambda reserved concurrency permanently to zero across volatile trading triggers.", False, "Reserved concurrency 0 disables the function completely and immediately rejects 100% of invocations.")
                ],
                "summary": "Assigning multiple large multi-AZ subnets and raising regional ENI quotas gives Hyperplane scaling room and AZ resilience.",
                "why": "Spreading Lambda ENI attachments across at least 2–3 Availability Zones with spacious `/24`+ subnets eliminates single-subnet IP depletion and single-AZ risk, while raising regional ENI quotas expands account capacity.",
                "doc": "https://docs.aws.amazon.com/lambda/latest/dg/foundation-networking.html",
                "cheat": [
                    "Always attach VPC Lambda functions to multiple large private subnets across >= 2 Availability Zones."
                ]
            },
            {
                "title": "Subnet Sizing & IAM Permissions for Isolated VPC Lambda",
                "scenario": "An audit platform runs compliance-auditing Lambda functions inside isolated private networks. Batch sweeps intermittently fail initialization because subnets run out of private IPs or roles lack interface permissions.",
                "question": "Which two network and IAM fixes ensure smooth initialization inside isolated subnets? (Select TWO.)",
                "options": [
                    ("Provision dedicated /24 private subnets reserved for VPC Lambda attachments.", True),
                    ("Attach execution roles granting ec2:CreateNetworkInterface and DescribeNetworkInterfaces.", True),
                    ("Place the functions inside public subnets and auto-assign public IPv4 addresses.", False, "VPC-attached Lambda functions never receive public IPs even if placed in a public subnet."),
                    ("Configure subnet route tables pointing default CIDR egress onto AWS Transfer Family.", False, "Transfer Family serves SFTP/FTPS file uploads and cannot route general VPC packet traffic."),
                    ("Attach AdministratorAccess managed policies onto every Lambda audit execution role.", False, "Over-permissive IAM roles violate least privilege without expanding subnet IP pool space.")
                ],
                "summary": "Dedicated `/24` subnets prevent IP starvation and `AWSLambdaVPCAccessExecutionRole` grants required EC2 ENI permissions.",
                "why": "A `/24` subnet yields 251 usable IPs for Hyperplane ENIs and co-located resources, and the Lambda execution role requires `ec2:CreateNetworkInterface`, `ec2:DescribeNetworkInterfaces`, and `ec2:DeleteNetworkInterface` (included in `AWSLambdaVPCAccessExecutionRole`) to provision ENIs.",
                "doc": "https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html",
                "cheat": [
                    "Managed policy `AWSLambdaVPCAccessExecutionRole` supplies CloudWatch Logs + EC2 ENI permissions.",
                    "VPC Lambda never gets a public IP; use private subnets + NAT Gateway or VPC Endpoints."
                ]
            },
            {
                "title": "Troubleshooting Failover EC2ThrottledException in Secondary AZs",
                "scenario": "A fleet tracker runs VPC Lambda functions talking to Amazon Aurora across two Availability Zones. During a regional DR drill shifting traffic into the secondary AZ, functions fail initialization with `EC2ThrottledException`.",
                "question": "Which two network constraints explain why failover fails inside the secondary AZ? (Select TWO.)",
                "options": [
                    ("Insufficient free private IPv4 addresses remain inside the secondary AZ subnet.", True),
                    ("VPC Elastic Network Interface (ENI) allocation quotas reached account ceiling.", True),
                    ("Aurora storage KMS key grants failed during secondary replica failover setup.", False, "KMS key authorization issues block Aurora storage encryption rather than throwing `EC2ThrottledException` on Lambda."),
                    ("Deployment package ZIP bundles exceeded the 50 MB direct upload limit during CI/CD.", False, "Oversized deployment archives raise upload-time validation errors (`InvalidParameterValueException`), not runtime ENI throttles."),
                    ("Higher inter-AZ latency delayed SQL packet handshakes against the secondary writer.", False, "Microsecond/millisecond inter-AZ fiber latency never prevents control-plane ENI allocation.")
                ],
                "summary": "Asymmetrical small secondary subnets or regional ENI caps stop Lambda from provisioning Hyperplane ENIs during AZ failover.",
                "why": "Always keep subnet CIDRs symmetrically large across all AZs (`AvailableIpAddressCount`) and monitor regional ENI consumption—if one AZ is undersized, failover traffic shifting to that AZ runs out of IPs or ENIs and fails with `EC2ThrottledException`.",
                "doc": "https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-networking.html",
                "cheat": [
                    "Keep VPC subnet CIDR sizes symmetrical across every AZ to avoid failover IP exhaustion."
                ]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # Topic 50: Amazon Kinesis Data Streams Retention (Domain 3)
    # -------------------------------------------------------------------------
    50: {
        "set_variants": [
            {
                "title": "Preventing 24-Hour Kinesis Record Expiration in Batch Pipelines",
                "scenario": "An IoT monitoring pipeline streams telemetry into an Amazon Kinesis Data Stream created with default settings. Downstream S3 batch aggregators execute only every 72 hours and notice records older than 24 hours have vanished.",
                "question": "Which two actions identify why records vanished and prevent future batch data loss? (Select TWO.)",
                "options": [
                    ("Kinesis Data Streams retains shard records for strictly 24 hours by default before deletion.", True),
                    ("Run IncreaseStreamRetentionPeriod to extend Kinesis stream retention up to 365 days.", True),
                    ("Amazon S3 Event Notifications silently dropped expired shard batches after 24 hours.", False, "Kinesis deleted expired shard records before S3 batch jobs read them; S3 did not drop delivered files."),
                    ("Consumer IAM policies automatically block GetRecords calls on shards older than 24 hours.", False, "IAM permissions govern authorized actions and never expire records based on shard age."),
                    ("Kinesis Data Streams clears older shard segments whenever total stream bytes hit 1 GB.", False, "Kinesis shard expiration depends purely on retention duration in hours rather than storage size.")
                ],
                "summary": "Kinesis Data Streams defaults to 24-hour retention; calling `IncreaseStreamRetentionPeriod` extends retention up to 365 days.",
                "why": "Kinesis Data Streams deletes records automatically 24 hours after write by default, regardless of whether consumers read them. Calling `IncreaseStreamRetentionPeriod` extends retention up to 8,760 hours (365 days) so 72-hour batch jobs read every record.",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html",
                "cheat": [
                    "Kinesis Default Retention = 24 hours (max = 8,760 hours / 365 days via IncreaseStreamRetentionPeriod).",
                    "Extended retention (>24h up to 365d) carries additional per-shard storage fees."
                ]
            },
            {
                "title": "Buffering Multi-Day Consumer Outages in Kinesis Data Streams",
                "scenario": "A fleet telematics service publishes GPS pings into a default-configured Kinesis Data Stream. When a downstream DB outage halted stream consumers for 48 hours, operators discovered the oldest 24 hours of GPS pings were permanently gone.",
                "question": "Which two actions explain the cause and prevent data loss during future multi-day consumer outages? (Select TWO.)",
                "options": [
                    ("Default Kinesis stream retention expires unconsumed shard records after 24 hours.", True),
                    ("Set Kinesis stream retention to 7 days or longer to cushion consumer maintenance.", True),
                    ("Place an Amazon SQS Standard queue ahead of Kinesis to keep GPS pings forever.", False, "SQS caps maximum message retention at 14 days and adds duplicate queuing complexity ahead of Kinesis."),
                    ("Kinesis shards purge unconsumed payloads early whenever shard consumer lag spikes.", False, "Kinesis keeps records independently of consumer lag until the configured time-based retention hours elapse."),
                    ("Configure an Amazon Data Firehose delivery stream with a 24-hour buffer to replay Kinesis shards.", False, "Data Firehose max buffer interval is 900 seconds (15 minutes) and cannot replay expired Kinesis shard records.")
                ],
                "summary": "Extending Kinesis stream retention beyond the 24-hour default protects telemetry across multi-day consumer outages.",
                "why": "Because default 24-hour retention counts from ingestion regardless of consumer progress, a 48-hour outage loses the earliest 24 hours. Extending retention to 7+ days cushions extended repairs so workers replay safely from old shard iterators.",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html",
                "cheat": [
                    "Kinesis lets multiple consumers replay historical shard positions seamlessly within retention window."
                ]
            },
            {
                "title": "90-Day Encrypted Replayable Trade Logs on Kinesis Streams",
                "scenario": "An exchange captures trade order telemetry in Amazon Kinesis Data Streams. Auditors mandate keeping raw stream records replayable for at least 90 days and encrypting all shard contents at rest using a Customer Managed Key.",
                "question": "Which combination satisfies both 90-day replayability and encryption mandates? (Select TWO.)",
                "options": [
                    ("Configure Kinesis stream retention to 90 days via IncreaseStreamRetentionPeriod.", True),
                    ("Enable server-side encryption on the stream using a KMS Customer Managed Key.", True),
                    ("Add an S3 Lifecycle transition moving Kinesis shards straight to Deep Archive.", False, "S3 Lifecycle rules govern S3 bucket storage classes rather than live Kinesis Data Streams shards."),
                    ("Attach an S3 Bucket Policy to the stream ARN denying delete actions.", False, "Kinesis Data Streams uses IAM policies rather than S3 bucket policies and manages expiration internally."),
                    ("Associate an Amazon API Gateway Usage Plan directly onto Kinesis ingestion shard endpoints.", False, "API Gateway Usage Plans govern REST API stages and do not extend Kinesis stream retention or KMS encryption."),
                ],
                "summary": "Extending Kinesis retention to 90 days and enabling SSE-KMS with a Customer Managed Key satisfies long-term replay and encryption.",
                "why": "Kinesis Data Streams extends retention up to 365 days (satisfying 90-day replay), and enabling KMS server-side encryption encrypts payloads transparently using your Customer Managed Key before data persists to stream shards.",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html",
                "cheat": [
                    "Kinesis SSE-KMS encrypts record payloads before persisting to shards using AWS-managed or Customer Managed Keys."
                ]
            },
            {
                "title": "Fast Consumer Catch-Up After Extended Outages with Enhanced Fan-Out",
                "scenario": "A live gaming telemetry stream suffered a 36-hour consumer microservice outage, losing early events past the 24-hour window. Once fixed, multiple independent analytics consumers also contend on shared 2 MB/sec read limits while catching up.",
                "question": "Which combination eliminates outage expiration and speeds multi-consumer catch-up? (Select TWO.)",
                "options": [
                    ("Configure 7-day Kinesis stream retention duration to buffer extended downtime.", True),
                    ("Enable Kinesis Enhanced Fan-Out on consumers for 2 MB/sec dedicated pipes.", True),
                    ("Attach regional AWS Transit Gateways straight into player gaming mobile devices.", False, "Transit Gateway peers corporate VPCs and DX circuits, not public player consoles or mobile apps."),
                    ("Apply Route 53 latency policies to drop live player stats during outages.", False, "Dropping live telemetry intentionally violates data completeness and outage recovery goals."),
                    ("Migrate Kinesis onto self-managed Apache Kafka on one single EBS gp3 instance.", False, "Running single-node Kafka on EC2 eliminates multi-AZ high availability and adds heavy broker maintenance.")
                ],
                "summary": "7-day retention preserves unconsumed events during multi-day outages while Enhanced Fan-Out prevents consumer read contention.",
                "why": "Extending retention survives consumer downtime safely, while registering consumers with Enhanced Fan-Out gives each consumer a dedicated 2 MB/sec HTTP/2 push pipe per shard (~70ms latency) instead of sharing one 2 MB/sec read pool.",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html",
                "cheat": [
                    "Standard consumer = shared 2 MB/s per shard across all readers; Enhanced Fan-Out = dedicated 2 MB/s per shard per consumer."
                ]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # Topic 55: Gateway VPC Endpoints for S3 & DynamoDB (Domain 4)
    # -------------------------------------------------------------------------
    55: {
        "set_variants": [
            {
                "title": "Free Private S3/DynamoDB Routing & Cross-Account Backups",
                "scenario": "Private EC2 workloads query Amazon DynamoDB and exchange large datasets with Amazon S3. Corporate policy prohibits traversing public internet routes, and governance mandates automated cross-account backups into a disaster recovery account.",
                "question": "Which two services keep S3/DynamoDB traffic private at zero network fee and automate DR copies? (Select TWO.)",
                "options": [
                    ("Create Amazon S3 and DynamoDB Gateway VPC Endpoints on private route tables.", True),
                    ("Configure AWS Backup cross-account plans copying DynamoDB and S3 backups.", True),
                    ("Route DynamoDB calls via an Interface Endpoint through Network Firewall.", False, "Gateway VPC Endpoints for DynamoDB and S3 are 100% free and omit Interface Endpoint hourly/per-GB charges and firewall proxies."),
                    ("Update outbound subnet NACL rules targeting public DynamoDB regional IP CIDRs.", False, "Targeting public service IPs still requires routing over an Internet Gateway or NAT Gateway, breaching private routing rules."),
                    ("Enable DynamoDB Point-in-Time Recovery backups stored inside an S3 Glacier Deep Archive vault.", False, "DynamoDB PITR maintains continuous 35-day recovery inside DynamoDB rather than automating cross-account DR copies to S3."),
                ],
                "summary": "S3 and DynamoDB Gateway VPC Endpoints route privately at zero cost, while AWS Backup automates cross-account DR copies.",
                "why": "Gateway VPC Endpoints insert AWS prefix-list routes (`pl-xxxx`) straight into private route tables for S3 and DynamoDB with zero hourly or per-GB fees. AWS Backup centrally copies protected recovery points across accounts for DR.",
                "doc": "https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-ddb.html",
                "cheat": [
                    "Gateway VPC Endpoints exist ONLY for S3 and DynamoDB (100% free: $0/hr, $0/GB).",
                    "AWS Backup automates cross-account & cross-Region copies natively for DynamoDB and S3."
                ]
            },
            {
                "title": "Eliminating NAT Gateway Bills for Petabyte EMR S3 & DynamoDB Jobs",
                "scenario": "An Amazon EMR cluster running in private VPC subnets reads and writes petabytes in Amazon S3 while tracking job state in Amazon DynamoDB. Routing everything through NAT Gateways triggers massive $0.045/GB processing charges.",
                "question": "Which pair eliminates NAT Gateway transfer costs for private object and NoSQL database traffic? (Select TWO.)",
                "options": [
                    ("Attach an Amazon S3 Gateway VPC Endpoint onto private subnet route tables.", True),
                    ("Attach a DynamoDB Gateway VPC Endpoint onto private subnet route tables.", True),
                    ("Run an Auto Scaling Squid HTTP proxy fleet inside public VPC subnets.", False, "Public EC2 Squid fleets still incur compute/NAT charges and require HA maintenance compared to free Gateway Endpoints."),
                    ("Deploy Route 53 Resolver outbound endpoints forwarding DNS names externally.", False, "Route 53 Resolver endpoints resolve DNS queries rather than routing petabyte S3/DynamoDB data payloads."),
                    ("Assign public IPv4 addresses directly onto all EMR nodes via Internet Gateway.", False, "Giving private big-data worker clusters public IPv4 addresses violates private isolation requirements.")
                ],
                "summary": "Attaching both S3 and DynamoDB Gateway VPC Endpoints removes NAT Gateway per-GB charges across private EMR clusters.",
                "why": "Both Amazon S3 and Amazon DynamoDB support free Gateway VPC Endpoints via route table prefix lists—keep traffic off NAT Gateways and out of public internet paths at zero hourly or per-GB expense.",
                "doc": "https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html",
                "cheat": [
                    "NAT Gateway charges $0.045/GB; S3 + DynamoDB Gateway VPC Endpoints charge $0.00/GB."
                ]
            },
            {
                "title": "Enforcing VPC Endpoint Policies & aws:sourceVpce Conditions",
                "scenario": "Auditors require private VPC EC2 hosts to access strictly approved corporate DynamoDB tables and S3 buckets over private endpoints, rejecting any traffic arriving from outside those specific VPC endpoints.",
                "question": "Which combination locks private VPC traffic down to approved corporate S3 and NoSQL tables? (Select TWO.)",
                "options": [
                    ("Attach VPC endpoint policies to S3 and DynamoDB Gateway Endpoints restricting ARNs.", True),
                    ("Apply aws:sourceVpce conditions inside S3 bucket policies matching the endpoint ID.", True),
                    ("Attach an IAM Identity Center permission boundary onto the S3 Gateway Endpoint ARN.", False, "Permissions boundaries attach to IAM users/roles rather than VPC Gateway Endpoints."),
                    ("Configure an Amazon Route 53 private hosted zone overriding the S3 bucket hostname.", False, "Private hosted zones resolve DNS names and do not enforce bucket-side resource authorization."),
                    ("Attach an AWS Network Firewall rule inspecting encrypted S3 TLS payloads on the Gateway Endpoint.", False, "Network Firewall cannot attach to Gateway Endpoint prefix routes or inspect encrypted TLS bucket headers.")
                ],
                "summary": "Gateway Endpoint resource policies plus `aws:sourceVpce` S3 bucket conditions lock down access from both directions.",
                "why": "Endpoint policies limit which buckets or tables principals inside your VPC can touch via that endpoint, while S3 bucket policies enforcing `aws:sourceVpce` reject requests not traversing your exact private VPC endpoint.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html",
                "cheat": [
                    "Note: PrivateLink traffic over Gateway Endpoints uses `aws:sourceVpce` / `aws:sourceVpc` instead of public IP conditions."
                ]
            },
            {
                "title": "Multi-Region Private S3/DynamoDB Paths with Cross-Account Backups",
                "scenario": "A prescribing microservice operates across `us-east-1` and `us-west-2` querying local DynamoDB tables and S3 buckets from private EC2 instances, requiring local private endpoints plus cross-account DR backups.",
                "question": "Which two implementations keep traffic local per Region and automate cross-account DR? (Select TWO.)",
                "options": [
                    ("Deploy S3 and DynamoDB Gateway VPC Endpoints locally inside both regional VPCs.", True),
                    ("Schedule AWS Backup plans copying snapshots cross-region into a separate DR account.", True),
                    ("Route us-west-2 S3 and DynamoDB calls across Transit Gateway peering into us-east-1.", False, "Routing S3/DynamoDB queries across Regions over Transit Gateway adds inter-region latency and cross-region transfer bills."),
                    ("Configure Route 53 failover DNS records targeting DynamoDB Gateway Endpoint IDs.", False, "Gateway VPC Endpoints are VPC route-table prefix targets (`vpce-...`), not DNS endpoints resolvable by Route 53."),
                    ("Deploy an Amazon S3 Interface VPC Endpoint in us-east-1 solely and share it cross-Region via VPC Peering.", False, "Cross-Region VPC peering incurs inter-Region transfer fees and latency instead of free local regional Gateway Endpoints.")
                ],
                "summary": "Regional Gateway VPC Endpoints provide local private S3/DynamoDB access while AWS Backup copies DR snapshots cross-account.",
                "why": "Gateway Endpoints operate within each regional VPC cleanly without cross-region Transit Gateway hops or charges, while AWS Backup coordinates encrypted cross-region and cross-account DR copies natively.",
                "doc": "https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-account-backup.html",
                "cheat": [
                    "Gateway VPC Endpoints are regional VPC constructs—create them locally inside every Region's VPCs."
                ]
            }
        ]
    }
}
