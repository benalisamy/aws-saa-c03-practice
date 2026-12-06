# scripts/catalog_domain4.py
# Domain 4: Design Cost-Optimized Architectures (12 Single-Choice Topics x 4 Sets = 48 SC + 4 MC = 52 Questions)
# SAA-C03 Domain 4 represents 20% of the exam (13 of 65 questions per set = 20.0%).
# Notice: Topic 55 (Gateway VPC Endpoints for S3 & DynamoDB) is implemented as Multi-Choice in multichoice_catalog.py.

domain4_topics = [
    # -------------------------------------------------------------------------
    # 53. S3 Glacier Storage Classes & Retrieval Options
    # -------------------------------------------------------------------------
    {
        "id": 53,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon S3", "S3 Glacier Storage Classes", "S3 Lifecycle"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Millisecond Archive Access via S3 Glacier Instant Retrieval",
                "scenario": "A hospital stores petabytes of radiology DICOM images in Amazon S3. Clinicians view scans frequently during the first 30 days and access them roughly once a year afterward, yet emergency doctors require millisecond retrieval latency whenever requested.",
                "question": "Which S3 Lifecycle transition strategy meets the latency requirement at the lowest storage cost?",
                "correct": "Transition objects to S3 Glacier Instant Retrieval after 30 days for millisecond access.",
                "distractors": [
                    ("Move objects to S3 Glacier Flexible Retrieval with Expedited restores after 30 days across all bucket prefixes.", "Expedited retrieval takes 1 to 5 minutes per asynchronous restore, missing the strict millisecond access mandate."),
                    ("Use S3 One Zone-Infrequent Access after 30 days to reduce baseline monthly storage fees.", "S3 One Zone-IA stores patient records in a single AZ, risking loss during an outage and costing more per GB."),
                    ("Store objects in S3 Glacier Deep Archive after 30 days using asynchronous bulk restore jobs when needed.", "Glacier Deep Archive restores require 12 to 48 hours and cannot deliver immediate millisecond access.")
                ],
                "why": "S3 Glacier Instant Retrieval saves up to 68% compared to S3 Standard-IA while keeping immediate synchronous millisecond GET latency across multiple Availability Zones.",
                "summary": "S3 Glacier Instant Retrieval gives lowest-cost archival storage for rarely accessed files that still demand synchronous millisecond access.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html",
                "cheat": ["Glacier Instant Retrieval: millisecond synchronous GET, 90-day minimum, 128 KB min billable size."]
            },
            {
                "examSet": "set-2",
                "title": "Ultra-Low-Cost Long-Term Retention with Glacier Deep Archive",
                "scenario": "A bank must keep mortgage underwriting packets for 10 years to satisfy compliance rules. Regulators inspect archives once every 3 to 5 years with 24-hour notice, and finance seeks the lowest possible monthly S3 storage price.",
                "question": "Which S3 storage class minimizes monthly storage charges while meeting the 24-hour audit window?",
                "correct": "Migrate mortgage archives to S3 Glacier Deep Archive after 90 days for $0.00099/GB monthly pricing.",
                "distractors": [
                    ("Place archives in S3 Glacier Flexible Retrieval and run Bulk restores every 3 to 5 years for audits.", "Glacier Flexible Retrieval costs more than 3.5x as much per GB per month over a 10-year retention window."),
                    ("Store mortgage files in S3 Glacier Instant Retrieval so auditors read archives immediately without restore queues.", "Instant retrieval carries roughly 4x higher storage cost than Deep Archive when 24-hour audit restores are permitted."),
                    ("Apply S3 Standard-Infrequent Access across the decade-long mortgage vault for instant downloads during audits.", "S3 Standard-IA costs over 12x more per GB than Glacier Deep Archive while storing decades-cold audit files.")
                ],
                "why": "S3 Glacier Deep Archive offers AWS's lowest cloud object storage cost (~$0.00099/GB-month) with Standard restores finishing within 12 hours (or Bulk in 48 hours), easily fitting a 24-hour notice window.",
                "summary": "Select S3 Glacier Deep Archive when data is retained for 7-10+ years and 12-to-48 hour restore times are acceptable.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html",
                "cheat": ["Glacier Deep Archive: ~$0.00099/GB/month, 180-day min duration, 12 hr Standard / 48 hr Bulk restore."]
            },
            {
                "examSet": "set-3",
                "title": "Dual Restore SLA Tiers in S3 Glacier Flexible Retrieval",
                "scenario": "A broadcast network archives raw event footage in Amazon S3. Normal licensing requests tolerate a 3-to-5 hour restore window, whereas breaking-news clips must be pulled within 1 to 5 minutes at minimal baseline storage cost.",
                "question": "Which storage class and retrieval option satisfies both latency tiers cost-effectively?",
                "correct": "Store footage in S3 Glacier Flexible Retrieval and run Expedited restores strictly for urgent clips.",
                "distractors": [
                    ("Place footage inside S3 Glacier Deep Archive and select Expedited retrieval during breaking-news broadcasts.", "S3 Glacier Deep Archive supports only 12-hour Standard and 48-hour Bulk restores—no Expedited 1-5 minute tier."),
                    ("Deploy S3 Standard-Infrequent Access permanently across raw archives so broadcast editors fetch files instantly.", "S3 Standard-IA charges more than 3x Flexible Retrieval per GB-month across rare licensing archives."),
                    ("Convert archives into S3 One Zone-Infrequent Access to lower storage rates across single-AZ media buckets.", "One Zone-IA lacks multi-AZ protection for unique master footage and still costs significantly more than Glacier Flexible.")
                ],
                "why": "S3 Glacier Flexible Retrieval offers low archival storage pricing alongside Standard restores (3-5 hours), free Bulk restores (5-12 hours), and on-demand 1-5 minute Expedited restores for urgent needs.",
                "summary": "S3 Glacier Flexible Retrieval supports 3-5 hour Standard, free 5-12 hour Bulk, and 1-5 minute Expedited retrievals.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects-retrieval-options.html",
                "cheat": ["Expedited (1-5 min) exists on Glacier Flexible Retrieval & Intelligent-Tiering Archive Access—NOT Deep Archive."]
            },
            {
                "examSet": "set-4",
                "title": "Zero-Fee Large Dataset Restores Using Glacier Bulk Retrieval",
                "scenario": "A climate modeling institute holds 50 TB of simulation archives in Amazon S3 Glacier Flexible Retrieval. Researchers need to stage the entire 50 TB dataset into S3 over the weekend for a Monday run (up to 12 hours tolerance) at zero per-GB retrieval fee.",
                "question": "Which Glacier Flexible Retrieval restore option minimizes per-GB data retrieval charges for the 50 TB restore?",
                "correct": "Execute Bulk RestoreObject jobs to stage all 50 TB in 5 to 12 hours at zero retrieval fee.",
                "distractors": [
                    ("Run RestoreObject jobs selecting Standard retrieval via S3 Batch Operations over the weekend.", "Standard retrieval completes faster (3-5 hours) but charges per-GB data retrieval fees across all 50 TB."),
                    ("Purchase Expedited Provisioned Capacity units and restore every prefix via Expedited mode.", "Provisioned Capacity and Expedited retrieval incur premium charges intended only for urgent 1-5 minute emergency reads."),
                    ("Migrate archived prefixes into S3 Glacier Deep Archive first and schedule Deep Archive Bulk jobs.", "Deep Archive still bills per-GB Bulk retrieval fees and requires up to 48 hours rather than 5 to 12 hours.")
                ],
                "why": "Inside S3 Glacier Flexible Retrieval, Bulk retrieval delivers 5-to-12 hour asynchronous restoration for large multi-terabyte restores with zero per-GB data retrieval charges.",
                "summary": "Bulk retrieval in S3 Glacier Flexible Retrieval restores large datasets in 5-12 hours with zero per-GB retrieval fee.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects-retrieval-options.html",
                "cheat": ["Glacier Flexible Retrieval tiers: Expedited (1-5 min, paid), Standard (3-5 hr, paid), Bulk (5-12 hr, free per GB)."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 54. S3 Intelligent-Tiering
    # -------------------------------------------------------------------------
    {
        "id": 54,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon S3", "S3 Intelligent-Tiering", "Cost Optimization"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Automating Tier Optimization for Unpredictable S3 Media",
                "scenario": "A social platform ingests millions of multi-megabyte user photos and video assets into Amazon S3. Access patterns fluctuate wildly—some posts spike virally weeks later while others go untouched—and management wants automatic storage savings without retrieval charges or lifecycle guesswork.",
                "question": "Which Amazon S3 storage class automatically adapts to unpredictable access shifts with zero retrieval fees?",
                "correct": "Store incoming media in S3 Intelligent-Tiering so objects tier automatically across access patterns with zero retrieval fees.",
                "distractors": [
                    ("Migrate all uploaded assets into S3 Standard-Infrequent Access after 30 days via scheduled Lifecycle rules.", "S3 Standard-IA bills per-GB retrieval fees whenever older viral media receives sudden read spikes."),
                    ("Convert media assets into S3 Glacier Instant Retrieval at day 30 to cut baseline per-GB storage rates.", "Glacier Instant Retrieval levies substantial per-GB retrieval fees that spike monthly bills on unexpected viral reads."),
                    ("Use S3 One Zone-Infrequent Access for assets and rebuild missing assets manually on AZ outages.", "One Zone-IA charges retrieval fees and exposes durable user uploads to irreversible single-AZ loss.")
                ],
                "why": "S3 Intelligent-Tiering monitors object access automatically across Frequent, Infrequent (30d), and Archive Instant Access (90d) tiers for a small per-object monitoring fee (on objects >= 128 KB) while eliminating retrieval fees entirely.",
                "summary": "S3 Intelligent-Tiering automatically moves >= 128 KB objects between access tiers with zero retrieval fees.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html",
                "cheat": ["S3 Intelligent-Tiering: Automatic Frequent -> Infrequent (30d) -> Archive Instant (90d); zero retrieval fees."]
            },
            {
                "examSet": "set-2",
                "title": "Avoiding Retrieval Penalties on Shifting ML Feature Datasets",
                "scenario": "A genomics ML team reloads 200 TB of multi-megabyte feature datasets in Amazon S3 intermittently as model retraining schedules change. Previously using S3 Standard-IA caused steep retrieval bills during unscheduled backfill epochs.",
                "question": "Which S3 storage option eliminates variable per-GB retrieval fees when datasets see unscheduled re-reads?",
                "correct": "Switch datasets to S3 Intelligent-Tiering so cold shards drop in cost with zero retrieval charges.",
                "distractors": [
                    ("Migrate datasets to S3 Glacier Instant Retrieval and set the S3 Lifecycle minimum retention window to 180 days.", "Glacier Instant Retrieval charges higher per-GB retrieval fees than Standard-IA whenever models re-read cold shards."),
                    ("Place training shards in S3 One Zone-Infrequent Access to lower per-GB retrieval rates on unexpected backfills.", "One Zone-IA carries the same per-GB retrieval fee structure while sacrificing multi-AZ availability during AZ incidents."),
                    ("Configure S3 Lifecycle transitions into S3 Glacier Flexible Retrieval and query restored dataset tarballs with Amazon Athena.", "Glacier Flexible Retrieval requires hours for restores and charges per-GB retrieval fees, stalling interactive ML experiment bursts.")
                ],
                "why": "S3 Intelligent-Tiering automatically promotes re-read objects back to the Frequent Access tier without charging any per-GB retrieval fees, unlike Standard-IA or Glacier Instant Retrieval.",
                "summary": "Unlike S3 Standard-IA, S3 Intelligent-Tiering charges zero per-GB retrieval fees when archived experiments become active again.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html",
                "cheat": ["Intelligent-Tiering pays a small monthly monitoring fee per 1,000 objects (>=128 KB) instead of per-GB retrieval charges."]
            },
            {
                "examSet": "set-3",
                "title": "Enabling Async Archive Tiers Inside S3 Intelligent-Tiering",
                "scenario": "A post-production studio holds 500 TB of raw camera b-roll inside S3 Intelligent-Tiering. Assets unaccessed for 90 days can tolerate minutes-to-hours restore times for deeper discounts, and untouched footage after 180 days can move to ultra-low-cost async archive.",
                "question": "Which S3 Intelligent-Tiering configuration activates automated deep archival after 90 and 180 idle days?",
                "correct": "Enable Archive Access (90 days) and Deep Archive Access (180 days) tiers in bucket Intelligent-Tiering settings.",
                "distractors": [
                    ("Create parallel S3 Lifecycle transition rules moving Intelligent-Tiering files directly to Glacier Deep Archive at 90 days.", "Mixing separate Lifecycle storage class transitions forces manual RestoreObject workflows and loses zero-fee Standard restores."),
                    ("Turn on S3 Object Lock Compliance mode paired with bucket Versioning and 180-day retention across all prefixes.", "Object Lock prevents premature object deletion rather than automating cold storage tier cost transitions."),
                    ("Set S3 Multipart Upload chunk limits below 128 KB so every incoming video chunk qualifies for Archive Access.", "Objects smaller than 128 KB stay in the Frequent Access tier in Intelligent-Tiering and never transition deeper.")
                ],
                "why": "Enabling optional asynchronous Archive Access (min 90 days) and Deep Archive Access (min 180 days) tiers inside an S3 Intelligent-Tiering bucket configuration automatically achieves Glacier-level pricing without changing storage classes or paying Standard/Bulk retrieval fees.",
                "summary": "Opt-in S3 Intelligent-Tiering Archive Access (90d) and Deep Archive Access (180d) deliver deepest savings automatically.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html",
                "cheat": ["Optional Intelligent-Tiering async tiers: Archive Access (90-730d), Deep Archive Access (180-730d). Objects >= 128 KB only."]
            },
            {
                "examSet": "set-4",
                "title": "Direct Day-Zero Ingestion into S3 Intelligent-Tiering",
                "scenario": "An observability pipeline writes multi-megabyte log bundles into Amazon S3 whose read frequency drops sharply within weeks. Platform engineers want newly uploaded objects placed into S3 Intelligent-Tiering immediately from day zero without paying 30 days of S3 Standard.",
                "question": "How should ingestion clients or bucket rules assign new objects directly to S3 Intelligent-Tiering on day zero?",
                "correct": "Set x-amz-storage-class: INTELLIGENT_TIERING on PUTs or apply a Day-0 S3 Lifecycle transition rule.",
                "distractors": [
                    ("Configure a bucket Default Storage Class setting as Intelligent-Tiering in S3 console properties.", "Amazon S3 buckets do not provide a bucket-level default storage class override—uploads default to S3 Standard unless specified or transitioned."),
                    ("Configure an S3 Lifecycle rule moving objects from S3 Standard into S3 Intelligent-Tiering after 30 days.", "Waiting 30 days pays full S3 Standard rates unnecessarily and delays the Intelligent-Tiering 30-day inactivity clock."),
                    ("Attach an S3 Event Notification invoking AWS Lambda to call CopyObject onto new files immediately.", "Copying objects back onto themselves doubles PUT request fees and Lambda compute bills compared to PutObject headers or Day-0 Lifecycle.")
                ],
                "why": "Unlike S3 Standard-IA (which enforces a 30-day minimum wait before Lifecycle transitions from Standard), S3 permits specifying x-amz-storage-class: INTELLIGENT_TIERING on PUT or creating a Lifecycle transition with Days: 0.",
                "summary": "Place objects directly into S3 Intelligent-Tiering at ingest via PutObject storage-class header or a Lifecycle Days: 0 rule.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html",
                "cheat": ["No S3 bucket 'default storage class' setting exists: specify header on PUT or Lifecycle Transition with Days=0."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 56. AWS DataSync Automated Hybrid File Migration
    # -------------------------------------------------------------------------
    {
        "id": 56,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["AWS DataSync", "AWS Transfer Family", "AWS Snowball Edge", "Amazon EFS", "Amazon S3", "Amazon FSx"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Accelerating 80 TB On-Premises NAS Migration to Amazon EFS",
                "scenario": "An engineering firm must move 80 TB of CAD models from an on-premises NFS storage array to Amazon EFS over an existing 1 Gbps AWS Direct Connect circuit. The migration requires automated scheduling, TLS encryption, and checksum verification with minimal custom scripting.",
                "question": "Which AWS service transfers the on-premises NFS shares into Amazon EFS with the least operational overhead?",
                "correct": "Run an AWS DataSync VM agent on-premises copying NFS exports directly to Amazon EFS.",
                "distractors": [
                    ("Schedule parallel rsync scripts in cron on Linux hosts writing files onto a mounted Amazon EFS volume.", "Standard rsync saturates WAN round trips on small metadata lookups, lacks centralized retry telemetry, and requires script maintenance."),
                    ("Purchase an AWS Snowball Edge Storage Optimized device, load 80 TB locally, and ship it back to AWS.", "Physically shipping Snowball appliances adds days of logistics turnaround when an existing 1 Gbps Direct Connect link is underutilized."),
                    ("Configure an AWS Storage Gateway S3 File Gateway appliance locally to move NAS shares into S3 Standard.", "S3 File Gateway lands files as S3 objects rather than populating a shared POSIX Amazon EFS file system directly.")
                ],
                "why": "AWS DataSync uses a purpose-built parallel transfer protocol (up to 10x faster than open-source rsync) over Direct Connect or VPN, handling scheduling, TLS encryption, and end-to-end checksum integrity natively for EFS.",
                "summary": "AWS DataSync automates high-speed, encrypted, checksum-verified online transfers from on-premises NFS shares directly to Amazon EFS.",
                "doc": "https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html",
                "cheat": ["AWS DataSync: 10x faster than rsync, native NFS/SMB -> S3/EFS/FSx, TLS + automatic integrity verification."]
            },
            {
                "examSet": "set-2",
                "title": "Serverless Managed SFTP Partner File Exchange via AWS Transfer Family",
                "scenario": "A clearinghouse receives encrypted nightly settlement files from 40 banking partners over SFTP onto self-managed EC2 OpenSSH servers backed by EBS. Operations wants to eliminate EC2 patching and move files straight into Amazon S3 for downstream Lambda processing without forcing partners to switch away from SFTP.",
                "question": "Which managed AWS service preserves SFTP partner workflows while storing files directly in S3 with the least operational overhead?",
                "correct": "Deploy AWS Transfer Family SFTP endpoints backed by Amazon S3 with IAM-scoped logical user directories.",
                "distractors": [
                    ("Deploy an AWS DataSync agent inside the partner network pushing SMB files directly into an Amazon S3 bucket.", "DataSync requires deploying agents inside customer networks and does not expose a multi-tenant public SFTP endpoint for external partners."),
                    ("Provision an Amazon S3 File Gateway inside an EC2 instance and expose public NFS ports to external banking partners.", "Exposing raw NFS over the internet is insecure and breaks partner SFTP client tooling completely."),
                    ("Migrate partners to Amazon S3 presigned URLs issued by API Gateway with custom SSH-to-HTTPS wrappers.", "Forcing 40 banking partners to rewrite automated SFTP batch pipelines for presigned HTTPS violates the zero-partner-change requirement.")
                ],
                "why": "**AWS Transfer Family** provides fully managed, elastic SFTP, FTPS, FTP, and AS2 endpoints writing files directly as native Amazon S3 objects (or Amazon EFS files) with zero server patching and automatic downstream S3 Event Notifications.",
                "summary": "Replace self-managed SFTP EC2 fleets with AWS Transfer Family to land partner SFTP uploads directly into Amazon S3 serverlessly.",
                "doc": "https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html",
                "cheat": ["AWS Transfer Family = Managed SFTP / FTPS / FTP / AS2 directly on top of Amazon S3 or EFS."]
            },
            {
                "examSet": "set-3",
                "title": "Offline 180 TB Data Migration Over Constrained Links via Snowball Edge",
                "scenario": "A remote mining research facility must migrate 180 TB of seismic survey files to Amazon S3 within 14 days. The site has only a shared 100 Mbps internet link (~160+ days to upload at full saturation) and cannot interrupt daily telemetry operations.",
                "question": "Which AWS data transfer architecture completes the 180 TB migration within 14 days most cost-effectively?",
                "correct": "Order AWS Snowball Edge Storage Optimized devices, copy the 180 TB locally over LAN, and ship them back to AWS.",
                "distractors": [
                    ("Deploy an AWS DataSync agent on-premises over the existing 100 Mbps internet connection with bandwidth throttling enabled.", "At 100 Mbps max (~80 Mbps usable), transferring 180 TB online takes over 200 days, missing the 14-day deadline."),
                    ("Provision a new 10 Gbps AWS Direct Connect dedicated circuit immediately for the remote site to upload 180 TB.", "Ordering and provisioning physical fiber Direct Connect circuits to a remote site takes weeks to months and costs far more for a one-time 180 TB move."),
                    ("Enable Amazon S3 Transfer Acceleration on the destination bucket and run parallel AWS CLI multipart uploads over the 100 Mbps WAN.", "S3 Transfer Acceleration cannot exceed the physical 100 Mbps local last-mile bottleneck at the remote facility.")
                ],
                "why": "Each **AWS Snowball Edge Storage Optimized** appliance holds ~80 TB usable capacity (so 3 devices hold 180 TB), encrypts data with AWS KMS, transfers over local 10/40/100 Gbps LAN, and ships physically back to AWS for rapid S3 import—completing in ~1 week regardless of slow WAN.",
                "summary": "Use AWS Snowball Edge Storage Optimized devices whenever offline petabyte/100+ TB migrations cannot finish on constrained WAN links.",
                "doc": "https://docs.aws.amazon.com/snowball/latest/developer-guide/whatisedge.html",
                "cheat": ["Rule of thumb: >10 TB on slow WAN or >1 week upload time -> AWS Snowball Edge Storage Optimized (~80 TB usable/device)."]
            },
            {
                "examSet": "set-4",
                "title": "Replicating 150 TB Windows File Shares to Amazon FSx with NTFS ACLs",
                "scenario": "A multinational insurer wants to synchronize 150 TB of corporate user home directories from an on-premises Active Directory Windows cluster to Amazon FSx for Windows File Server with incremental daily replication preserving NTFS Access Control Lists.",
                "question": "Which replication solution preserves Windows NTFS ACLs and delivers incremental daily sync cleanly?",
                "correct": "Deploy AWS DataSync agents copying Windows shares into FSx for Windows while preserving NTFS ACLs.",
                "distractors": [
                    ("Schedule Windows Robocopy scripts running over Site-to-Site VPN nightly from an on-premises jump server to FSx.", "Single-host Robocopy degrades sharply across high-latency WAN links and lacks managed checksum verification or retry tracking."),
                    ("Run an AWS DMS continuous CDC pipeline reading SMB file paths directly into Amazon FSx.", "AWS Database Migration Service replicates relational/NoSQL database tables rather than SMB file shares or NTFS permissions."),
                    ("Store VHDX volume disks inside Amazon S3 buckets and attach virtual drives onto domain EC2 nodes.", "VHDX image uploads require offline downtime windows and cannot perform incremental file-level ACL synchronization.")
                ],
                "why": "AWS DataSync integrates natively with Amazon FSx for Windows File Server, copying 150 TB rapidly over WAN while preserving Active Directory ownership, security descriptors, and NTFS ACLs on every incremental run.",
                "summary": "AWS DataSync preserves Windows NTFS ACLs and security descriptors when syncing SMB file clusters to FSx for Windows File Server.",
                "doc": "https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html",
                "cheat": ["SMB -> FSx for Windows File Server via DataSync preserves Active Directory NTFS ACLs automatically."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 57. Interface VPC Endpoints (AWS PrivateLink) vs NAT Gateway
    # -------------------------------------------------------------------------
    {
        "id": 57,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["AWS PrivateLink", "Amazon VPC", "Networking"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Bypassing NAT Gateways for Secrets Manager & SQS via PrivateLink",
                "scenario": "Hundreds of private EC2 workers poll Amazon SQS and read AWS Secrets Manager through a regional NAT Gateway. Monthly NAT Gateway per-GB data processing fees exceed $4,000, and CISO policy prohibits all outbound public internet routes.",
                "question": "Which VPC networking change eliminates NAT Gateway fees and maintains purely private AWS API access?",
                "correct": "Provision PrivateLink Interface Endpoints for Secrets Manager and SQS inside VPC private subnets.",
                "distractors": [
                    ("Deploy Gateway VPC Endpoints for Secrets Manager and Amazon SQS across all private subnet route tables.", "Gateway VPC Endpoints support only Amazon S3 and Amazon DynamoDB; all other AWS services require Interface Endpoints."),
                    ("Launch an Auto Scaling Squid forward proxy cluster on EC2 nodes in public subnets with Elastic IPs.", "Self-hosted proxy EC2 instances still use public egress routing and require HA management and patching overhead."),
                    ("Route private subnet AWS API requests over Site-to-Site VPN through on-premises firewalls to public APIs.", "Hairpinning cloud API traffic through on-premises firewalls adds severe latency and consumes corporate WAN links.")
                ],
                "why": "Interface VPC Endpoints create private ENIs with private IP addresses directly inside your subnets via AWS PrivateLink, keeping Secrets Manager and SQS API traffic on the private AWS network with zero NAT Gateway usage.",
                "summary": "Use AWS PrivateLink Interface VPC Endpoints for AWS services beyond S3 and DynamoDB to drop NAT Gateway charges.",
                "doc": "https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html",
                "cheat": ["Gateway Endpoints: S3 & DynamoDB ONLY (Free).", "Interface Endpoints (PrivateLink): SQS, SNS, Secrets Manager, SSM, KMS, etc."]
            },
            {
                "examSet": "set-2",
                "title": "Consuming Third-Party SaaS APIs Without VPC Peering CIDR Conflicts",
                "scenario": "A healthtech application running in private VPC subnets must call a vendor's analytics SaaS API hosted in an external AWS account. Overlapping IPv4 CIDR ranges rule out VPC Peering, and policy blocks public internet transit.",
                "question": "Which AWS PrivateLink pattern delivers private cross-account SaaS consumption despite overlapping CIDRs?",
                "correct": "Use an Interface VPC Endpoint targeting the vendor PrivateLink VPC Endpoint Service backed by their NLB.",
                "distractors": [
                    ("Attach an AWS Transit Gateway peering link connecting both VPCs directly with stateful NAT rewrite rules.", "Handling overlapping CIDR routing over Transit Gateway requires complex NAT appliances and lacks service-consumer isolation."),
                    ("Provision an Amazon S3 Gateway VPC Endpoint in both accounts and exchange API JSON via bucket polling.", "S3 bucket polling adds high asynchronous latency and breaks synchronous request-response SaaS API integrations."),
                    ("Enable VPC Peering across accounts and update private Security Group rules to suppress CIDR conflicts.", "AWS VPC Peering cannot establish routes between VPCs sharing overlapping IPv4 CIDR blocks.")
                ],
                "why": "AWS PrivateLink exposes provider NLBs as VPC Endpoint Services to consumer Interface Endpoints using private local subnet IPs, working seamlessly even when provider and consumer VPCs share identical CIDR blocks.",
                "summary": "AWS PrivateLink connects consumers to third-party or cross-account SaaS APIs via private ENIs, ignoring CIDR overlaps.",
                "doc": "https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html",
                "cheat": ["PrivateLink Interface Endpoint: Unidirectional private access to NLB-backed Endpoint Services; tolerates overlapping CIDRs."]
            },
            {
                "examSet": "set-3",
                "title": "Air-Gapped Systems Manager Session Manager Connectivity",
                "scenario": "A regulated workloads VPC deploys Amazon EC2 instances inside completely air-gapped private subnets containing zero Internet Gateways and zero NAT Gateways. Engineers still require interactive terminal logins and patch management through AWS Systems Manager.",
                "question": "Which Interface VPC Endpoints must be provisioned in private subnets for isolated Session Manager and SSM Agent access?",
                "correct": "Deploy Interface Endpoints for ssm, ssmmessages, and ec2messages allowing port 443 from private instances.",
                "distractors": [
                    ("Create a Gateway VPC Endpoint for AWS Systems Manager and attach its prefix list onto private route tables.", "Systems Manager is not supported via Gateway VPC Endpoints; only Interface Endpoints (ENIs) support SSM traffic."),
                    ("Configure an Application Load Balancer in private subnets routing TCP port 22 SSH sessions over VPC Peering.", "Exposing port 22 via bastion SSH introduces credential management and violates the requirement for Systems Manager."),
                    ("Provision strictly a CloudWatch Logs Interface Endpoint and configure SSM Agent debug streaming on boot.", "CloudWatch Logs endpoints capture log output only and cannot pass Systems Manager control-plane or Session Manager streams.")
                ],
                "why": "Offline EC2 instances without internet/NAT access require Interface VPC Endpoints for `ssm`, `ssmmessages` (Session Manager secure channel), and `ec2messages` (plus optional `ec2` for VSS/patching and S3 Gateway Endpoint for agent updates/yum/SSM logs) over port 443.",
                "summary": "Air-gapped EC2 instances require Interface VPC Endpoints for ssm, ssmmessages, and ec2messages on HTTPS port 443.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-getting-started-privatelink.html",
                "cheat": ["SSM PrivateLink triad: ssm, ssmmessages, ec2messages (+ S3 Gateway Endpoint if patching/storing session logs in S3)."]
            },
            {
                "examSet": "set-4",
                "title": "Comparing NAT Gateway vs Interface VPC Endpoint Transfer Economics",
                "scenario": "Private application nodes move 60 TB per month of AWS KMS and CloudWatch Logs traffic through three NAT Gateways across three Availability Zones. A FinOps architect is evaluating replacing those external API routes with PrivateLink Interface VPC Endpoints.",
                "question": "Which pricing comparison explains how Interface VPC Endpoints lower monthly spend for high-volume AWS API calls?",
                "correct": "Interface Endpoints charge ~$0.01/hr/AZ and ~$0.01/GB, below NAT Gateway's $0.045/hr and $0.045/GB fees.",
                "distractors": [
                    ("Interface Endpoints incur zero hourly fees and zero per-GB processing charges across any supported AWS API.", "Zero hourly and zero per-GB fees apply solely to Gateway VPC Endpoints (S3 and DynamoDB), not Interface Endpoints."),
                    ("Interface Endpoints waive cross-AZ transfer charges even when callers reside outside the endpoint AZ.", "Calling an Interface Endpoint across different AZs still incurs cross-AZ data transfer unless deployed per AZ."),
                    ("Interface Endpoints replace $0.09/GB NAT Gateway AWS API fees, cutting intra-Region egress costs.", "NAT Gateways charge ~$0.045/GB (not $0.09/GB Internet egress) for AWS private endpoints traversed via public IP, ~4.5x PrivateLink.")
                ],
                "why": "Interface VPC Endpoints cost roughly $0.01/hr per ENI/AZ plus $0.01/GB (at typical US Region tiers), whereas NAT Gateways charge ~$0.045/hr plus $0.045/GB—cutting data processing bills by ~78% on high-volume AWS API flows.",
                "summary": "Interface VPC Endpoints cut AWS API processing charges roughly 78% ($0.01/GB vs $0.045/GB) compared to NAT Gateways.",
                "doc": "https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html",
                "cheat": ["NAT Gateway: ~$0.045/hr + ~$0.045/GB.", "PrivateLink Interface Endpoint: ~$0.01/hr/AZ + ~$0.01/GB."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 58. EC2 Spot Instances Cost Optimization
    # -------------------------------------------------------------------------
    {
        "id": 58,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon EC2", "AWS Batch", "EC2 Spot Instances", "EC2 Auto Scaling"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Up to 90% Compute Savings on Checkpointable Batch Jobs",
                "scenario": "A genomics pipeline executes containerized overnight runs lasting 4 to 8 hours. Workers save progress checkpoints to Amazon S3 every 15 minutes and resume cleanly if terminated mid-run. Finance demands minimum compute cost.",
                "question": "Which EC2 purchasing model maximizes savings for these checkpointable container workloads?",
                "correct": "Run the containers in an EC2 Auto Scaling group utilizing diversified Spot Instances across families.",
                "distractors": [
                    ("Purchase 3-year All Upfront Standard Reserved Instances covering peak nightly capacity.", "Reserved Instances charge 24/7 even when nightly genomic batch runs sit idle for 16 hours every weekday."),
                    ("Purchase a 1-year Compute Savings Plan covering peak container host run hours nightly.", "Compute Savings Plans cap around 66% off 24/7 hourly rates, failing to match Spot's up-to-90% discount on interruptible jobs."),
                    ("Schedule On-Demand EC2 instances with AWS Instance Scheduler from midnight to 8 AM.", "Instance Scheduler stops daytime waste but still bills full retail On-Demand hourly prices during the 8-hour execution window.")
                ],
                "why": "Stateless or S3-checkpointed batch tasks recover cleanly from interruptions, making diversified EC2 Spot Instances ideal to unlock up to 90% savings versus On-Demand.",
                "summary": "For fault-tolerant, checkpointed workloads, diversified EC2 Spot Instances deliver up to 90% cost savings.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html",
                "cheat": ["Spot Instances: up to 90% discount over On-Demand; ideal for checkpointed batch, rendering, CI/CD, stateless jobs."]
            },
            {
                "examSet": "set-2",
                "title": "Orchestrating Containerized Spot Batch Pipelines via AWS Batch",
                "scenario": "A financial risk group runs 10,000 containerized Monte Carlo Docker simulations nightly with multi-stage job dependencies. Jobs tolerate Spot interruptions via automated retries, and engineers want AWS to dynamically provision diversified compute capacity from zero to thousands of vCPUs at the lowest cost with zero cluster scheduling maintenance.",
                "question": "Which managed batch compute architecture executes queued container jobs most cost-effectively with the least operational overhead?",
                "correct": "Configure AWS Batch job queues backed by a managed EC2 Spot Compute Environment using SPOT_CAPACITY_OPTIMIZED allocation.",
                "distractors": [
                    ("Run a 24/7 Amazon EKS cluster with self-managed Kubernetes Karpenter YAML and custom Spot interruption retry controllers.", "Operating EKS control planes, CNI upgrades, and custom retry controllers introduces unnecessary cluster management compared to AWS Batch."),
                    ("Invoke 10,000 concurrent AWS Lambda functions per nightly pipeline writing intermediate Monte Carlo matrices locally.", "AWS Lambda caps execution at 15 minutes and 10 GB RAM/ephemeral storage, failing multi-hour heavy Docker simulations."),
                    ("Purchase 3-year Standard EC2 Reserved Instances sized for peak nightly simulation vCPUs left idle during the day.", "Static Reserved Instances waste 24/7 spend across idle daytime hours and cost far more than Spot capacity for interruptible jobs.")
                ],
                "why": "**AWS Batch** natively manages Docker job queues, dependency DAGs, automated retries, and dynamic scaling of diversified Spot EC2 (or Fargate Spot) compute environments with `SPOT_CAPACITY_OPTIMIZED` allocation at zero orchestration fee.",
                "summary": "Use AWS Batch with Managed Spot Compute Environments (`SPOT_CAPACITY_OPTIMIZED`) for scalable, fault-tolerant container batch jobs at lowest cost.",
                "doc": "https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html",
                "cheat": ["AWS Batch: Zero orchestration fee, native job queues + dependencies + retries, scales EC2 On-Demand/Spot or Fargate automatically."]
            },
            {
                "examSet": "set-3",
                "title": "Selecting Price-Capacity-Optimized Allocation for Spot Fleets",
                "scenario": "A data engineering team previously configured an EC2 Auto Scaling Spot fleet using the lowest-price allocation strategy and suffered frequent batch interruptions whenever other buyers cleared out the cheapest Spot pool.",
                "question": "Which EC2 Spot allocation strategy minimizes interruptions while keeping instance costs low?",
                "correct": "Set the Spot allocation strategy to price-capacity-optimized for deep, low-risk pools.",
                "distractors": [
                    ("Set the Auto Scaling allocation strategy to lowest-price and double the maximum Spot bid above On-Demand.", "AWS Spot pricing no longer avoids interruptions through high bids—lowest-price still packs all nodes into shallow pools."),
                    ("Set Spot instance interruption behavior to hibernate instead of terminate on every Launch Template version.", "Changing interruption behavior pauses memory to EBS, yet Auto Scaling still prefers terminate when replacing capacity via allocation pools."),
                    ("Replace Capacity Rebalancing in the Auto Scaling group with manual two-minute eviction hooks.", "Disabling Capacity Rebalancing removes proactive replacement before AWS issues an interruption notice, worsening job completion.")
                ],
                "why": "The `price-capacity-optimized` allocation strategy inspects real-time capacity pool depth first to pick the least likely pools to interrupt, then picks the lowest-priced options among those deep pools—AWS's recommended default.",
                "summary": "Use `price-capacity-optimized` for EC2 Spot to select deep, interruption-resistant capacity pools at competitive pricing.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html",
                "cheat": ["`price-capacity-optimized`: Best balance of low interruption risk + low price (recommended by AWS for most Spot workloads)."]
            },
            {
                "examSet": "set-4",
                "title": "Graceful Job Checkpoint Draining via 2-Minute Spot Notices",
                "scenario": "Stateful Spark executors running on EC2 Spot Instances must flush intermediate shuffle blocks to Amazon S3 and deregister gracefully from the cluster scheduler before AWS reclaims capacity.",
                "question": "How should Spark worker scripts detect and initiate graceful checkpoint draining ahead of termination?",
                "correct": "Use the EC2 Instance Metadata Service or EventBridge Spot Interruption Warnings for 2-minute notice.",
                "distractors": [
                    ("Configure CloudWatch Billing Alarms tracking hourly Spot prices 60 minutes prior to eviction.", "Spot price shifts gradually over hours and never issue deterministic 60-minute instance-specific termination warnings."),
                    ("Run AWS Trusted Advisor service quota checks every 5 seconds to predict Spot reclamations.", "Trusted Advisor audits static quota consumption and cannot forecast per-instance Spot reclamation notices."),
                    ("Attach instances to AWS Health maintenance SNS alerts granting 14-day Spot eviction notice.", "14-day notices apply to scheduled hardware retirement for On-Demand/RI hosts, whereas Spot eviction notice is 2 minutes.")
                ],
                "why": "AWS emits an EC2 Spot Instance Interruption Notice via EventBridge and the instance metadata endpoint (`/latest/meta-data/spot/instance-action`) 2 minutes prior to interruption (alongside earlier EC2 instance rebalance recommendations).",
                "summary": "IMDS and Amazon EventBridge deliver a 2-minute Spot Instance Interruption Notice so workers can drain and checkpoint cleanly.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-instance-termination-notices.html",
                "cheat": ["Spot Interruption Notice: 2 minutes prior via EventBridge AND IMDS (`spot/instance-action`). Rebalance recommendation arrives earlier."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 59. AWS Savings Plans vs Reserved Instances
    # -------------------------------------------------------------------------
    {
        "id": 59,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["AWS Savings Plans", "Reserved Instances", "AWS Cost Management"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Cross-Service & Cross-Region Commitment with Compute Savings Plans",
                "scenario": "An enterprise operates hundreds of EC2 instances alongside AWS Lambda and Amazon ECS on AWS Fargate. Over 24 months, engineering plans to migrate legacy EC2 apps onto Fargate and move regions from US to Europe while preserving discount commitments.",
                "question": "Which commitment model adapts automatically across EC2, AWS Fargate, serverless functions, and shifting Regions?",
                "correct": "Purchase a 1-year or 3-year Compute Savings Plan covering $/hr spend across EC2, Fargate, and Lambda.",
                "distractors": [
                    ("Purchase 3-year All Upfront Standard EC2 Reserved Instances matching current US-based EC2 host families.", "Standard EC2 Reserved Instances are locked to specific Regions and EC2 families and cannot cover Fargate or Lambda."),
                    ("Purchase 3-year EC2 Instance Savings Plans scoped solely to m6i hosts inside the us-east-1 Region.", "EC2 Instance Savings Plans are locked to one instance family in one Region and do not apply to Fargate or Lambda."),
                    ("Migrate all 24/7 customer-facing web servers and stateful relational databases strictly onto EC2 Spot nodes.", "Spot Instances can be reclaimed with 2 minutes notice, risking availability for 24/7 production stateful databases.")
                ],
                "why": "Compute Savings Plans offer the broadest flexibility (up to 66% savings), applying discounts automatically across any EC2 instance family, size, OS, tenancy, Region, AWS Fargate, and AWS Lambda.",
                "summary": "Compute Savings Plans automatically follow workloads as you modernize from EC2 to Fargate/Lambda or shift Regions.",
                "doc": "https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html",
                "cheat": ["Compute Savings Plan (~66% max): EC2 (any family/OS/Region) + Fargate + Lambda."]
            },
            {
                "examSet": "set-2",
                "title": "Maximum Savings Plan Discount for Fixed Regional EC2 Families",
                "scenario": "An analytics firm runs a stable fleet of self-managed Cassandra nodes on `r6g.2xlarge` EC2 instances in `us-east-1`. They will keep the `r6g` family in `us-east-1` for 3 years (maybe scaling sizes within `r6g`) and want the highest Savings Plan discount.",
                "question": "Which Savings Plan delivers the deepest percentage discount while allowing size shifts inside `r6g` in `us-east-1`?",
                "correct": "Purchase a 3-year EC2 Instance Savings Plan for r6g instances in us-east-1 (up to 72% off).",
                "distractors": [
                    ("Purchase a 3-year Compute Savings Plan at the payer account to keep cross-Region portability across regions.", "Compute Savings Plans trade lower max discounts (~66%) for cross-Region/Fargate flexibility unneeded by a fixed r6g fleet."),
                    ("Use Zonal Standard Reserved Instances bound solely to us-east-1a with fixed size `r6g.2xlarge` commitments.", "Zonal RIs lock capacity strictly to a single AZ; EC2 Instance Savings Plans unlock comparable 72% discounts across OS/sizes in r6g."),
                    ("Run the Cassandra nodes continuously under EC2 On-Demand Capacity Reservations without multi-year terms.", "On-Demand Capacity Reservations bill full retail hourly rates unless paired with an underlying RI or Savings Plan discount.")
                ],
                "why": "An EC2 Instance Savings Plan provides up to 72% savings (matching Standard RIs) for committing to a specific EC2 instance family in one Region, while still allowing changes in instance size (`r6g.xlarge` -> `r6g.4xlarge`), OS, and tenancy.",
                "summary": "EC2 Instance Savings Plans maximize discounts (up to 72%) when committed to one EC2 family within a single Region.",
                "doc": "https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html",
                "cheat": ["EC2 Instance Savings Plan (~72% max): Specific Region + EC2 family; flexible across size, OS, AZ, tenancy."]
            },
            {
                "examSet": "set-3",
                "title": "Right-Sizing Savings Plans for EC2-to-Container Modernization",
                "scenario": "A FinOps team manages an enterprise migrating legacy EC2 virtual machines onto elastic AWS Fargate containers and AWS Lambda over the next 18 months. Management wants a 1-year discount commitment that continues applying full discounts automatically as compute shifts from EC2 to containers and serverless without manual RI exchanges.",
                "question": "Which discount commitment maximizes flexibility across changing compute services with the least administrative effort?",
                "correct": "Purchase a 1-year Compute Savings Plan committing an hourly dollar spend ($/hour) across EC2, Fargate, and Lambda.",
                "distractors": [
                    ("Purchase 1-year EC2 Instance Savings Plans locked to current m6i host families in the primary Region.", "EC2 Instance Savings Plans apply strictly to one EC2 instance family in one Region and cannot cover Fargate or Lambda."),
                    ("Purchase 1-year Convertible EC2 Reserved Instances and exchange instance counts monthly as containers launch.", "Convertible RIs require manual exchanges, only cover EC2 instances, and never discount Fargate or Lambda usage."),
                    ("Purchase 1-year Zonal Standard Reserved Instances bound to current Availability Zone EC2 capacity.", "Zonal Standard RIs lock capacity to one EC2 family in one AZ and lose discount coverage once workloads move to Fargate or Lambda.")
                ],
                "why": "A Compute Savings Plan commits to a steady hourly compute spend (`$/hour`) rather than fixed instance counts, automatically discounting usage across EC2 (any family, OS, or Region), AWS Fargate, and AWS Lambda as modernization progresses.",
                "summary": "Compute Savings Plans commit to an hourly `$/hour` spend and automatically cover EC2, Fargate, and Lambda migrations.",
                "doc": "https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html",
                "cheat": ["Savings Plan unit = $/hour spend commitment; Compute Savings Plans automatically span EC2 + Fargate + Lambda."]
            },
            {
                "examSet": "set-4",
                "title": "Reselling Unused Standard EC2 Reserved Instances on the Marketplace",
                "scenario": "Following a sudden product sunset, an organization holds 40 unused 3-year All Upfront **Standard** EC2 Reserved Instances with 18 months left in `us-east-1`. Management wants to recoup remaining value cleanly.",
                "question": "Which AWS mechanism recovers remaining capital from unused Standard Reserved Instances?",
                "correct": "List the remaining term of unused Standard RIs for sale on the AWS RI Marketplace.",
                "distractors": [
                    ("Convert the unused Standard Reserved Instances directly into AWS Lambda Compute Savings Plans.", "Standard RIs cannot be converted into Savings Plans, and only Convertible RIs support instance-family exchanges."),
                    ("Convert the 40 Standard Reserved Instances into Convertible Reserved Instances inside EC2 console settings.", "Standard RIs cannot be converted to Convertible RIs; selling unused Standard RIs requires the RI Marketplace."),
                    ("Apply the Standard Reserved Instances directly toward Amazon RDS Oracle Reserved DB commitments.", "EC2 Reserved Instances apply only to Amazon EC2 and cannot be transferred to Amazon RDS databases.")
                ],
                "why": "AWS permits selling unused **Standard** EC2 Reserved Instances (with at least 1 month remaining and an eligible seller bank account) on the AWS Reserved Instance Marketplace; **Convertible** RIs cannot be sold there (they can only be exchanged).",
                "summary": "Unused Standard EC2 RIs can be sold on the AWS Reserved Instance Marketplace; Convertible RIs can be exchanged instead.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html",
                "cheat": ["Standard RIs: Highest discount, sellable on RI Marketplace.", "Convertible RIs: Can exchange for different families/OS, NOT sellable on RI Marketplace."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 60. Amazon Athena + AWS Glue Columnar Optimization
    # -------------------------------------------------------------------------
    {
        "id": 60,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon Athena", "AWS Glue", "Amazon S3"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Converting Raw JSON Lakes to Parquet for 90% Athena Savings",
                "scenario": "A BI team queries 100 TB of uncompressed JSON clickstream logs in Amazon S3 using Amazon Athena. Most SQL dashboards select only 4 of 60 columns, yet Athena scans the entire 100 TB at $5 per TB scanned.",
                "question": "Which ETL transformation slashes Athena scan costs and query runtime with minimal infrastructure upkeep?",
                "correct": "Convert JSON logs into Snappy-compressed Apache Parquet partitioned via AWS Glue.",
                "distractors": [
                    ("Migrate all 100 TB of raw JSON objects continuously into a 16-node Amazon Redshift DC2 cluster.", "Maintaining a 24/7 Redshift cluster for ad-hoc queries introduces steep fixed compute costs compared to serverless Athena."),
                    ("Deploy a persistent Amazon EMR Presto cluster running on EC2 On-Demand nodes continuously.", "Running a persistent 24/7 EMR cluster requires cluster management and constant EC2 charges for occasional SQL analytics."),
                    ("Store daily JSON dumps inside monolithic multi-gigabyte ZIP files in S3 Glacier Instant Retrieval.", "Standard ZIP archives are non-splittable and still force scanning all 60 columns sequentially at slower speeds.")
                ],
                "why": "Athena bills $5 per TB scanned. Columnar formats like Apache Parquet (with Snappy compression) store each column contiguously, letting Athena read strictly the 4 requested columns and prune date partitions—cutting scanned bytes by up to 90%+.",
                "summary": "Converting JSON/CSV to partitioned, compressed Apache Parquet slashes Athena scanned-byte costs by up to 90%.",
                "doc": "https://docs.aws.amazon.com/athena/latest/ug/columnar-storage.html",
                "cheat": ["Athena pricing: $5.00 per TB scanned. Cut cost via: Parquet/ORC (columnar), GZIP/Snappy compression, S3 Partitioning."]
            },
            {
                "examSet": "set-2",
                "title": "Hive-Style S3 Partitioning for Country & Date Query Pruning",
                "scenario": "A financial compliance team runs SQL investigations in Amazon Athena across multi-terabyte Parquet payment ledgers in S3. Nearly every query filters on `WHERE year='2026' AND month='05' AND country='US'`.",
                "question": "Which S3 key hierarchy maximizes Athena partition pruning during compliance queries?",
                "correct": "Store S3 keys using Hive-style partitions (year=2026/month=05/country=US/) in AWS Glue Data Catalog.",
                "distractors": [
                    ("Place all Parquet files flat inside the bucket root using random UUID prefixes globally.", "Unpartitioned flat UUID prefixes force Athena to inspect every Parquet file footer across all years and countries."),
                    ("Create separate S3 buckets per country ledger without registering partition columns in Glue.", "Splitting buckets duplicates IAM/KMS management and breaks cross-country federated queries versus unified S3 partitions."),
                    ("Enable S3 Transfer Acceleration across the S3 data lake bucket to speed Athena scans.", "Transfer Acceleration optimizes client Internet ingestion rather than in-Region S3-to-Athena engine scan volume.")
                ],
                "why": "Hive-style key prefixes (`year=2026/month=05/country=US/`) match the Glue Data Catalog partition keys, allowing Athena to skip reading unrelated folders entirely (`partition pruning`).",
                "summary": "Structuring S3 prefixes in Hive format (`key=value/`) enables Amazon Athena partition pruning and huge scan reductions.",
                "doc": "https://docs.aws.amazon.com/athena/latest/ug/columnar-storage.html",
                "cheat": ["Hive partitioning (`year=2026/month=05/`) restricts Athena scans exclusively to matching prefixes."]
            },
            {
                "examSet": "set-3",
                "title": "Automating S3 Schema & Partition Discovery with AWS Glue Crawlers",
                "scenario": "Upstream microservices drop new Parquet datasets with occasionally evolving JSON fields into partitioned S3 prefixes hourly. Data analysts querying with Amazon Athena see stale schemas or missing daily partitions unless operators run `ALTER TABLE` manually.",
                "question": "Which serverless AWS capability discovers schema updates and registers S3 partitions automatically?",
                "correct": "Schedule an AWS Glue Crawler over S3 prefixes to update Glue Data Catalog partitions automatically.",
                "distractors": [
                    ("Enable Amazon Macie discovery jobs to inspect S3 footers and update Athena DDL table schemas.", "Amazon Macie discovers sensitive PII inside S3 objects; it does not maintain Glue Data Catalog SQL table schemas."),
                    ("Run an EventBridge rule spawning EC2 instances to execute interactive SQL `MSCK REPAIR` via JDBC.", "Running MSCK REPAIR on EC2 times out on huge partition trees and cannot evolve table column schemas automatically."),
                    ("Switch S3 Event Notifications directly into Amazon Redshift COPY pipelines to rebuild table schemas.", "Redshift COPY loads rows into warehouse storage rather than cataloging serverless S3 Athena tables in Glue.")
                ],
                "why": "AWS Glue Crawlers scan S3 data prefixes on a schedule (or on-demand), infer Parquet/JSON schemas, detect evolving columns, and populate/update AWS Glue Data Catalog tables and partitions consumed by Athena.",
                "summary": "AWS Glue Crawlers automatically discover schemas, register new S3 partitions, and update the AWS Glue Data Catalog.",
                "doc": "https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html",
                "cheat": ["Glue Crawler: Automatically extracts schemas & S3 partitions into Glue Data Catalog for Athena/Redshift Spectrum."]
            },
            {
                "examSet": "set-4",
                "title": "Solving the Athena Small File Problem with Glue Compaction",
                "scenario": "Amazon Data Firehose delivers thousands of micro-batches into S3 every hour, accumulating 500,000 tiny 10 KB Parquet files. Analysts complain that simple Athena queries take over 10 minutes mostly opening and listing files.",
                "question": "Which optimization eliminates small-file metadata bottlenecks and accelerates Amazon Athena queries?",
                "correct": "Schedule AWS Glue ETL jobs to compact tiny 10 KB Parquet objects into splittable 128–512 MB files.",
                "distractors": [
                    ("Turn off Snappy compression in Firehose so uncompressed micro-files expand individual byte sizes.", "Leaving files uncompressed inflates file count AND bytes scanned at $5/TB without fixing the 500,000-object overhead."),
                    ("Migrate the 500,000 tiny Parquet objects to S3 Standard-IA to prioritize warm metadata lists.", "S3 Standard-IA bills minimum 128 KB storage per small object (over 12x waste for 10 KB files) without merging files."),
                    ("Deploy an Amazon CloudFront distribution in front of the S3 bucket to cache small GET responses.", "Athena reads S3 natively over the internal AWS network rather than routing queries through public CloudFront edges.")
                ],
                "why": "Scanning hundreds of thousands of tiny 10 KB files causes severe S3 LIST, metadata, and file-open overhead in Athena (and inflates Glue/S3 API costs); compacting into 128-512 MB splittable Parquet files maximizes parallel throughput.",
                "summary": "Compact thousands of tiny files into 128-512 MB Parquet objects to eliminate Athena small-file metadata latency.",
                "doc": "https://docs.aws.amazon.com/athena/latest/ug/columnar-storage.html",
                "cheat": ["Small File Problem: Compact <1 MB files into 128-512 MB Parquet/ORC files for fast parallel Athena scans."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 61. Amazon Redshift RA3, Spectrum, Data Sharing & Concurrency Scaling
    # -------------------------------------------------------------------------
    {
        "id": 61,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon Redshift", "Redshift Spectrum", "Cost Optimization"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Decoupling Redshift Compute and Storage Using RA3 Nodes",
                "scenario": "An enterprise data warehouse has expanded from 10 TB to 300 TB while analytical CPU needs stayed flat. Legacy Dense Compute (DC2) clusters force the team to buy costly extra compute nodes strictly for local SSD disk space.",
                "question": "Which data warehouse node architecture separates compute billing from long-term storage capacity?",
                "correct": "Migrate to Amazon Redshift RA3 instances with Managed Storage (RMS) scaling compute independently.",
                "distractors": [
                    ("Migrate the 300 TB analytical warehouse onto an Amazon RDS PostgreSQL Multi-AZ instance with io2 Block Express.", "RDS PostgreSQL is a row-oriented OLTP engine bounded below 64 TB and unsuited for 300 TB columnar OLAP scans."),
                    ("Provision a persistent 24/7 Amazon EMR HDFS cluster attached to 300 TB of EBS st1 throughput volumes.", "Self-managed EMR HDFS requires 24/7 compute capacity for HDFS mounts, retaining tight compute-storage coupling and admin load."),
                    ("Store all 300 TB inside Amazon DynamoDB tables backed by Global Secondary Indexes and DynamoDB Accelerator.", "DynamoDB is a key-value NoSQL engine not intended for multi-table petabyte-scale SQL warehouse joins.")
                ],
                "why": "Amazon Redshift RA3 nodes pair high-speed NVMe local caches with S3-backed Redshift Managed Storage (RMS), billing storage purely at low RMS rates so you size compute strictly for query CPU.",
                "summary": "Redshift RA3 with Managed Storage (RMS) decouples compute from S3-backed storage so neither resource is over-provisioned.",
                "doc": "https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#rs-node-type-info",
                "cheat": ["Redshift RA3 + RMS: Pay compute and S3-backed storage independently (replaces legacy DS2/DC2 coupling)."]
            },
            {
                "examSet": "set-2",
                "title": "Joining Redshift Tables with Petabyte S3 Data Lakes via Spectrum",
                "scenario": "A retail data warehouse stores 40 TB of recent transactional facts inside Redshift RA3 tables, while 5 petabytes of historical clickstream events sit in Parquet files on S3. Analysts must execute SQL joins across both datasets occasionally without loading all 5 PB into Redshift.",
                "question": "Which Amazon Redshift capability executes SQL joins directly against historical S3 Parquet files?",
                "correct": "Configure Redshift Spectrum external tables using Glue Data Catalog to query archived S3 data in-place.",
                "distractors": [
                    ("Run nightly COPY schedules loading the entire 5 PB S3 clickstream archive into Redshift tables.", "Importing 5 PB into Redshift Managed Storage inflates storage spend and takes hours of nightly ETL transfer."),
                    ("Attach Amazon S3 buckets directly onto Redshift leader nodes over AWS Storage Gateway NFS shares.", "Redshift SQL nodes cannot mount external NFS shares via Storage Gateway as queryable warehouse tables."),
                    ("Route the 40 TB transactional tables through DynamoDB Streams and execute SQL joins in Redshift code.", "DynamoDB Streams captures item changes rather than executing distributed SQL analytical joins over 5 PB.")
                ],
                "why": "Amazon Redshift Spectrum dispatches massively parallel SQL scan workers directly over Parquet/ORC/CSV datasets in Amazon S3, letting you join hot Redshift tables cleanly with multi-petabyte S3 lakes with zero loading.",
                "summary": "Amazon Redshift Spectrum queries exabytes of S3 data in-place alongside local Redshift tables without ETL loading.",
                "doc": "https://docs.aws.amazon.com/redshift/latest/dg/c-getting-started-using-spectrum.html",
                "cheat": ["Redshift Spectrum: Uses external tables in Glue/Athena catalog to join Redshift hot tables + S3 cold data directly."]
            },
            {
                "examSet": "set-3",
                "title": "Zero-Copy Live Data Sharing Across Isolated Redshift Clusters",
                "scenario": "Three independent business units run separate Amazon Redshift RA3 clusters across different departments. Management wants finance and marketing clusters to run instant live SQL reads against core enterprise sales tables without copying petabytes or building ETL jobs.",
                "question": "Which Amazon Redshift feature provides secure, live cross-cluster reads with zero data duplication?",
                "correct": "Share producer RA3 tables via Amazon Redshift Data Sharing for zero-copy live reads.",
                "distractors": [
                    ("Schedule nightly UNLOAD and COPY pipelines copying CSV snapshots into every consumer cluster.", "UNLOAD/COPY duplicates storage across clusters, introduces data staleness, and demands continuous ETL maintenance."),
                    ("Configure AWS DataSync daily tasks to mirror live table schemas and partitions across all three Redshift clusters.", "AWS DataSync transfers files to S3, EFS, and FSx; it cannot synchronize internal Redshift cluster tables."),
                    ("Deploy one giant monolithic cluster pooling all three departments into shared static WLM queues.", "Merging isolated BU clusters breaks workload isolation and cross-account chargeback boundaries.")
                ],
                "why": "Amazon Redshift Data Sharing allows producer RA3 (and Serverless) clusters to share live schemas, tables, and views safely with consumer clusters across accounts/Regions at storage-layer speed without duplicating data.",
                "summary": "Redshift Data Sharing shares live read-only data across separate RA3 clusters instantaneously with zero ETL copying.",
                "doc": "https://docs.aws.amazon.com/redshift/latest/dg/datashare-overview.html",
                "cheat": ["Redshift Data Sharing: Zero-copy live cross-cluster/cross-account reads (requires RA3 or Redshift Serverless)."]
            },
            {
                "examSet": "set-4",
                "title": "Handling Morning BI Dashboard Spikes via Concurrency Scaling",
                "scenario": "Every Monday morning from 8:00 AM to 10:00 AM, hundreds of regional executives refresh Tableau dashboards backed by Amazon Redshift RA3, overwhelming WLM queues. Staying over-provisioned all week wastes money.",
                "question": "Which Redshift feature adds transient capacity automatically during dashboard spikes without permanent over-provisioning?",
                "correct": "Enable Amazon Redshift Concurrency Scaling on affected WLM queues to handle dashboard bursts smoothly.",
                "distractors": [
                    ("Update the RA3 cluster node count manually via cron every Sunday evening and shrink Monday afternoons.", "Classic elastic resize interrupts running sessions briefly and bills continuous multi-hour blocks before/after traffic spikes."),
                    ("Place an Amazon ElastiCache Redis cluster in front of Redshift JDBC ports to run OLAP aggregations.", "ElastiCache is an in-memory key-value engine that cannot parse or execute ad-hoc OLAP SQL aggregations."),
                    ("Configure S3 Transfer Acceleration and Point-in-Time Recovery across Redshift snapshot storage buckets.", "Snapshot settings protect durability during restores rather than adding parallel query compute capacity.")
                ],
                "why": "Amazon Redshift Concurrency Scaling automatically spins up transient scaling clusters in seconds when WLM read/write queues back up (including 1 free credit hour per day per running RA3 cluster!), maintaining consistent dashboard response.",
                "summary": "Redshift Concurrency Scaling automatically adds transient capacity for bursty concurrent queries without permanent node over-provisioning.",
                "doc": "https://docs.aws.amazon.com/redshift/latest/dg/concurrency-scaling.html",
                "cheat": ["Redshift Concurrency Scaling: Elastic burst clusters on queue pressure; accrues 1 hr free/day per active cluster."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 62. AWS Graviton Processor Optimization
    # -------------------------------------------------------------------------
    {
        "id": 62,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["AWS Graviton", "Amazon EC2", "AWS Lambda", "Amazon RDS"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Modernizing x86 Microservices onto AWS Graviton EC2 Instances",
                "scenario": "A SaaS platform operates 400 stateless Python, Node.js, and Java microservices on `m5.2xlarge` x86 EC2 instances. Engineering wants up to 40% better price-performance and lower hourly EC2 bills without rewriting application business logic.",
                "question": "Which EC2 compute migration lowers hourly costs and raises price-performance cleanly?",
                "correct": "Move workloads onto AWS Graviton EC2 instances (m6g or m7g) using arm64 AMIs.",
                "distractors": [
                    ("Replace production m5.2xlarge microservices with burstable t3.nano Unlimited nodes.", "Burstable nano nodes have 0.5 GiB memory and severe baseline CPU throttling, crashing enterprise services."),
                    ("Deploy nested Type-2 hypervisors inside metal instances to pack isolated guest VMs.", "Nested VMs incur hypervisor overhead and complex manual maintenance without Graviton's silicon cost advantages."),
                    ("Run all SaaS microservices onto on-premises AWS Outposts racks on 3-year leases.", "Outposts leases carry dedicated physical hardware commitments designed for low-latency on-prem needs, raising costs.")
                ],
                "why": "Custom AWS Graviton processors (arm64) run interpreted/JVM runtimes like Python, Node.js, and Java seamlessly with up to 40% better price-performance and ~20% lower instance rates than comparable x86 generations.",
                "summary": "AWS Graviton instances (C6g/C7g, M6g/M7g, R6g/R7g) deliver up to 40% better price-performance at lower hourly rates.",
                "doc": "https://docs.aws.amazon.com/whitepapers/latest/financial-services-grid-computing/graviton-instances.html",
                "cheat": ["AWS Graviton (arm64): Lower cost + higher performance across EC2, RDS, Aurora, ElastiCache, Fargate, Lambda."]
            },
            {
                "examSet": "set-2",
                "title": "Cutting Managed RDS Instance Costs with Graviton DB Classes",
                "scenario": "An enterprise operates large Amazon RDS for PostgreSQL clusters on `db.m5.4xlarge` x86 database instances. Database administrators need ~20% lower instance charges and improved query throughput with minimal downtime.",
                "question": "Which RDS modification delivers lower instance pricing and stronger database price-performance?",
                "correct": "Update RDS DB instance classes to Graviton db.m6g or db.m7g models during maintenance.",
                "distractors": [
                    ("Switch the RDS deployment storage volume from gp3 SSD to standard magnetic EBS disks.", "Downgrading storage to magnetic slows transactional IOPS dramatically and raises query latency during production load."),
                    ("Attach 10 Cross-Region Read Replicas across distant Regions to offload primary CPU usage.", "Adding cross-Region replicas multiplies compute and replication egress spend without reducing primary DB CPU."),
                    ("Schedule nightly PostgreSQL exports into Amazon S3 Standard and replace live queries with Athena.", "Amazon Athena is a batch OLAP query engine unfit for low-latency transactional OLTP PostgreSQL workloads.")
                ],
                "why": "Modifying an Amazon RDS PostgreSQL or MySQL instance class to AWS Graviton (`db.m6g`, `db.m7g`, `db.r6g`, `db.r7g`) is an AWS-managed hardware transition requiring zero SQL changes while lowering instance spend and lifting throughput.",
                "summary": "Switching RDS/Aurora DB instance classes to Graviton (`db.m6g`/`db.m7g`/`db.r7g`) reduces database instance cost with higher throughput.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.Types.html",
                "cheat": ["RDS Graviton (`db.m6g`, `db.m7g`, `db.r7g`): Drop-in managed DB class change with lower cost & faster queries."]
            },
            {
                "examSet": "set-3",
                "title": "Cutting Lambda GB-Second Charges by Switching to arm64",
                "scenario": "A serverless backend processes billions of short-lived Python and Node.js AWS Lambda invocations monthly. Functions rely purely on managed runtimes with no x86 native C bindings, and FinOps seeks ~20% duration savings immediately.",
                "question": "Which Lambda setting lowers duration pricing and improves price-performance with minimal effort?",
                "correct": "Switch Lambda function architecture settings directly from x86_64 onto arm64 Graviton2 processors.",
                "distractors": [
                    ("Set Lambda memory uniformly from 1,024 MB down to 128 MB across CPU-intensive Python JSON parsers.", "Slashing Lambda memory proportionally throttles assigned vCPU, stretching execution milliseconds and risking higher total cost."),
                    ("Enable Lambda Provisioned Concurrency across every sporadic background trigger in all dev accounts.", "Provisioned Concurrency bills continuous warm memory charges 24/7, raising bills on spiky invocation patterns."),
                    ("Place every lightweight JSON transform invocation inside persistent AWS Step Functions Wait loops.", "Adding Step Functions state transitions around simple functions layers extra workflow state fees onto each run.")
                ],
                "why": "Setting AWS Lambda architecture to `arm64` runs functions on AWS Graviton2 processors at 20% lower per-millisecond duration charges (including Provisioned Concurrency) and often runs faster—up to 34% overall price-performance gains.",
                "summary": "Configuring AWS Lambda architecture to `arm64` unlocks ~20% lower duration pricing via Graviton2 with pure managed runtimes.",
                "doc": "https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html",
                "cheat": ["Lambda arm64 (Graviton2): 20% cheaper GB-sec duration cost, ideal for Python/Node/Java/provided.al2 without x86 binaries."]
            },
            {
                "examSet": "set-4",
                "title": "Building Multi-Architecture ECR Images for Graviton ECS Fleets",
                "scenario": "A DevOps team is transitioning Go and C++ containerized microservices on Amazon ECS from `c5` (x86_64) hosts onto Graviton `c7g` (arm64) hosts using rolling deployments without breaking fallback to x86_64.",
                "question": "Which CI/CD image build change allows Amazon ECS tasks to pull the right binary on both x86 and Graviton?",
                "correct": "Build both linux/amd64 and linux/arm64 container images and push a combined manifest list to ECR.",
                "distractors": [
                    ("Deploy x86_64 binaries onto c7g hosts relying on AWS Nitro to emulate x86 instructions live.", "AWS Nitro executes native ARM64 instructions directly; running compiled x86 binaries fails with exec format error."),
                    ("Update ECS Task Definitions to flip cpuArchitecture flags without recompiling container images.", "Task Definitions must still point to an image containing arm64 binaries matching the selected ARM64 runtime platform."),
                    ("Store uncompiled source inside Amazon S3 and run `gcc` compilers on every container startup.", "Compiling binaries dynamically at container boot inflates task startup time and embeds build toolchains inside production images.")
                ],
                "why": "Compiled languages (Go, C++, Rust) and native extensions must be built for `linux/arm64`; pushing a multi-architecture Docker manifest list (`image index`) to Amazon ECR lets the same image tag work cleanly across x86_64 and arm64 hosts.",
                "summary": "Push multi-architecture Docker manifest lists (`linux/amd64` + `linux/arm64`) to Amazon ECR for seamless Graviton container migrations.",
                "doc": "https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-push-multi-architecture-image.html",
                "cheat": ["ECR multi-arch manifest list allows identical image tags to serve both x86_64 and arm64 ECS/EKS nodes."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 63. DynamoDB On-Demand vs Provisioned & Reserved Capacity
    # -------------------------------------------------------------------------
    {
        "id": 63,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon DynamoDB", "NoSQL", "Cost Optimization"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Eliminating Idle Spend & Throttling on Viral DynamoDB Tables",
                "scenario": "A consumer agency runs contest microsites backed by Amazon DynamoDB. Campaigns see sudden 100x viral spikes for 48 hours followed by weeks of near-zero reads. Fixed Provisioned capacity either throttles bursts or wastes budget when idle.",
                "question": "Which DynamoDB capacity mode handles unpredictable bursts with zero idle hourly capacity bills?",
                "correct": "Configure the DynamoDB table in On-Demand mode so billing scales purely per request.",
                "distractors": [
                    ("Set static Provisioned throughput permanently to 100,000 RCUs without Auto Scaling.", "Leaving 100,000 RCUs provisioned 24/7 incurs huge idle monthly charges across quiet post-campaign weeks."),
                    ("Deploy an Amazon ElastiCache Redis cluster ahead of DynamoDB using write-through sync code.", "ElastiCache nodes charge fixed 24/7 hourly rates even when contest microsites receive zero visits."),
                    ("Migrate the contest microsites onto Amazon Aurora PostgreSQL Multi-AZ clusters with standbys.", "Always-on Multi-AZ relational compute nodes keep charging fixed instance hours throughout zero-traffic weeks.")
                ],
                "why": "DynamoDB On-Demand mode eliminates capacity planning and scales immediately to handle sudden unknown bursts while costing zero compute/capacity fees when idle.",
                "summary": "DynamoDB On-Demand mode is ideal for spiky, unpredictable workloads and eliminates idle capacity charges.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadWriteCapacityMode.html",
                "cheat": ["DynamoDB On-Demand: Pay purely per read/write request; great for unknown, spiky, or intermittently idle apps."]
            },
            {
                "examSet": "set-2",
                "title": "Lowest Compute Cost for Steady 24/7 Predictable DynamoDB Traffic",
                "scenario": "An enterprise timekeeping system executes steady 24/7 workloads averaging 5,000 strongly consistent reads and 2,000 writes per second with narrow seasonal variance. FinOps aims to minimize long-term database spend.",
                "question": "Which DynamoDB capacity setup minimizes cost for steady, predictable round-the-clock throughput?",
                "correct": "Use Provisioned mode with Auto Scaling plus 3-year Reserved Capacity covering baseline.",
                "distractors": [
                    ("Switch the steady 24/7 workload onto DynamoDB On-Demand mode to remove capacity Auto Scaling policies completely.", "For smooth, predictable 24/7 throughput, On-Demand costs substantially more per request than Provisioned + Reserved Capacity."),
                    ("Migrate the DynamoDB table into the DynamoDB Standard-IA table class combined with 3-year Reserved Capacity.", "DynamoDB Standard-IA trades higher read/write request costs for cheaper storage and is ineligible for Reserved Capacity."),
                    ("Create an Amazon S3 bucket storing individual employee timecard JSON documents read directly on each API request.", "High-frequency mutable JSON writes and 5,000 RPS lookups against S3 degrade latency and raise request overhead.")
                ],
                "why": "For steady, predictable 24/7 workloads, DynamoDB Provisioned capacity costs significantly less per unit than On-Demand—and adding 1-year or 3-year Reserved Capacity (when using Standard table class) cuts provisioned RCU/WCU prices by up to 54–77%.",
                "summary": "Steady 24/7 DynamoDB workloads achieve lowest cost via Provisioned mode with Auto Scaling + Reserved Capacity.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/reserved-capacity.html",
                "cheat": ["Provisioned + Auto Scaling + Reserved Capacity: Best cost for steady predictable 24/7 tables (Standard table class)."]
            },
            {
                "examSet": "set-3",
                "title": "Cost Economics for Business-Hours-Only Internal DynamoDB Tables",
                "scenario": "An internal corporate badge audit tool queries an Amazon DynamoDB table only Monday through Friday from 9:00 AM to 5:00 PM, remaining idle over nights, weekends, and holidays.",
                "question": "Which DynamoDB capacity configuration minimizes monthly spend for this weekday-only business-hours workload?",
                "correct": "Configure On-Demand capacity mode so idle nights and weekends incur zero throughput charges, billing only actual requests.",
                "distractors": [
                    ("On-Demand mode discounts weekday business-hour per-request rates by 77% relative to standard Provisioned capacity.", "77% discounts belong to 3-year Provisioned Reserved Capacity, whereas On-Demand charges higher unit request prices."),
                    ("On-Demand mode eliminates all DynamoDB GB-month storage billing during weekends when zero reads arrive.", "Data storage per GB-month still bills continuously regardless of capacity mode; capacity charges drop to zero when idle."),
                    ("On-Demand mode shares spare unused Provisioned RCUs freely from other AWS accounts across the Organization.", "On-Demand isolates billing cleanly by executed API request rather than borrowing another table's provisioned RCUs.")
                ],
                "why": "Even small provisioned minimum capacity incurs 24/7 hourly fees (~730 hours/month vs ~170 active work hours); On-Demand mode bills strictly $0 for read/write throughput during ~75% idle off-hours.",
                "summary": "When tables sit idle nights and weekends, DynamoDB On-Demand pays nothing for idle throughput hours.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadWriteCapacityMode.html",
                "cheat": ["Idle >75% of the week (nights/weekends): On-Demand typically beats paying 24/7 provisioned floor."]
            },
            {
                "examSet": "set-4",
                "title": "Applying DynamoDB Reserved Capacity to Steady Regional Baselines",
                "scenario": "A logistics platform operates a `Standard` table class DynamoDB table in `us-east-1` with a minimum floor of 50,000 Provisioned RCUs and 20,000 Provisioned WCUs running round the clock, plus occasional daytime bursts handled by Auto Scaling.",
                "question": "Which purchasing option lowers baseline throughput charges by up to 77% without touching table schemas?",
                "correct": "Purchase 3-year Amazon DynamoDB Reserved Capacity in us-east-1 covering the baseline throughput.",
                "distractors": [
                    ("Purchase an AWS Compute Savings Plan covering continuous DynamoDB RCU and WCU baseline traffic.", "AWS Compute Savings Plans cover EC2, Fargate, and Lambda only—never Amazon DynamoDB capacity units."),
                    ("Switch to DynamoDB Global Tables across three Regions and buy Reserved Capacity for replicated WCUs.", "Replicated Write Capacity Units (rWCUs) for Global Tables cannot utilize DynamoDB Reserved Capacity discounts."),
                    ("Enable DynamoDB Standard-IA table class and apply 3-year DynamoDB Reserved Capacity credits onto tables.", "DynamoDB Reserved Capacity applies strictly to Provisioned tables on the Standard table class, NOT Standard-IA.")
                ],
                "why": "DynamoDB Reserved Capacity (bought in 100-unit blocks for 1 or 3 years in select Regions) slashes regional Standard-class Provisioned RCU/WCU bills by up to 54% (1-yr) or 77% (3-yr), while Auto Scaling surges cleanly above baseline at standard rates.",
                "summary": "DynamoDB Reserved Capacity cuts steady Standard-table Provisioned RCU/WCU spend up to 77% regionally.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/reserved-capacity.html",
                "cheat": ["DynamoDB Reserved Capacity: Standard table class + Provisioned mode only; excludes On-Demand, Standard-IA, & rWCUs."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 64. Amazon Aurora Serverless v2
    # -------------------------------------------------------------------------
    {
        "id": 64,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon Aurora", "Aurora Serverless v2", "Cost Optimization"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Sub-Second Non-Disruptive Scaling with Aurora Serverless v2",
                "scenario": "A multi-tenant SaaS platform runs on Amazon Aurora MySQL. Large customers run ad-hoc financial exports causing 10-minute 15x CPU/RAM spikes before traffic drops sharply. Static provisioning wastes money, yet DB instance resizes drop active sessions.",
                "question": "Which database deployment scales compute up and down within fractions of a second without dropping connections?",
                "correct": "Deploy an Aurora Serverless v2 writer with MinCapacity and MaxCapacity ACUs configured.",
                "distractors": [
                    ("Run standard Amazon RDS MySQL Multi-AZ and schedule AWS CLI DB instance resizes via EventBridge.", "Modifying standard RDS DB instance classes triggers failover reboots that sever live queries for minutes."),
                    ("Run self-managed MySQL on EC2 Spot Instances scheduled to hibernate overnight outside peaks.", "Spot Instance evictions disrupt multi-tenant SQL sessions and self-managed replication fails enterprise HA standards."),
                    ("Run all multi-tenant OLTP transactions into Amazon Redshift clusters with Concurrency Scaling.", "Amazon Redshift is a columnar OLAP analytics engine unsuitable for millisecond high-concurrency OLTP workloads.")
                ],
                "why": "Amazon Aurora Serverless v2 scales CPU, memory, and network capacity seamlessly in fine-grained 0.5 ACU increments within fractions of a second—without disconnecting open client connections or paying peak idle capacity.",
                "summary": "Aurora Serverless v2 delivers instant sub-second scaling across unpredictable OLTP spikes with zero connection drops.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html",
                "cheat": ["Aurora Serverless v2: Sub-second in-place scaling, 0.5 ACU increments, zero dropped connections."]
            },
            {
                "examSet": "set-2",
                "title": "Eliminating Overnight Idle Spend Across 50 Dev/Test Databases",
                "scenario": "A software organization maintains 50 Aurora PostgreSQL databases for integration testing and QA. Engineers run tests intermittently between 9 AM and 5 PM Monday–Friday, leaving clusters completely idle overnight and on weekends.",
                "question": "How should QA and dev relational databases be configured to eliminate idle overnight compute charges with zero manual scripting?",
                "correct": "Use Aurora Serverless v2 with MinCapacity set to 0 ACUs and SecondsUntilAutoPause enabled for overnight idle shutdown.",
                "distractors": [
                    ("Provision 50 db.r6g.large RDS PostgreSQL Multi-AZ clusters running continuously 24/7 with Automated Backups on.", "Static Multi-AZ DB instances bill full hourly rates across all 50 environments throughout idle nights and weekends."),
                    ("Migrate all 50 PostgreSQL relational integration databases onto an Amazon DynamoDB Standard-IA NoSQL table.", "Re-architecting relational SQL schemas to DynamoDB breaks PostgreSQL SQL queries and integration fidelity."),
                    ("Create manual RDS snapshots every Friday at 6 PM, delete all 50 clusters, and restore every cluster Monday morning.", "Snapshot-and-restore automation adds scripting overhead and multi-minute delays whenever a developer tests over a weekend.")
                ],
                "why": "Setting `MinCapacity=0` with `SecondsUntilAutoPause` on supported Aurora Serverless v2 versions lets idle dev/test clusters scale down to 0.5 ACU during quiet pauses and automatically pause to **0 ACUs** (zero compute billing) after inactivity, resuming rapidly on connection.",
                "summary": "Setting `MinCapacity=0` on Aurora Serverless v2 enables auto-pause after inactivity, cutting idle dev/test compute cost to zero.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-auto-pause.html",
                "cheat": ["Aurora Serverless v2 Auto-Pause: `MinCapacity=0` stops compute billing on idle dev/test clusters (`MinCapacity=0.5` keeps warm)."]
            },
            {
                "examSet": "set-3",
                "title": "Pooling Bursty Lambda Connections with RDS Proxy and Aurora Serverless v2",
                "scenario": "A SaaS backend uses hundreds of concurrent AWS Lambda functions querying an Amazon Aurora PostgreSQL database during sudden webhook bursts. Static database sizing wastes budget during quiet hours, while rapid Lambda scaling exhausts `max_connections` and drops queries during failover.",
                "question": "Which serverless database architecture handles bursty compute scaling and connection pooling with the least operational overhead?",
                "correct": "Deploy Aurora Serverless v2 fronted by Amazon RDS Proxy to pool Lambda connections and reduce failover disruption.",
                "distractors": [
                    ("Provision an Amazon RDS PostgreSQL Multi-AZ db.r6g.8xlarge cluster continuously sized for peak webhook connections.", "Over-provisioning a large static RDS instance wastes money during idle troughs and still risks connection spikes without pooling."),
                    ("Configure 10 Amazon Aurora Read Replicas behind an Application Load Balancer to distribute Lambda SQL connections.", "ALBs route HTTP/HTTPS Layer 7 requests only and cannot proxy PostgreSQL TCP connection pools across Aurora endpoints."),
                    ("Migrate all relational multi-table joins into Amazon DynamoDB tables backed by On-Demand capacity.", "Migrating complex relational SQL joins to NoSQL DynamoDB requires extensive application and schema refactoring.")
                ],
                "why": "Amazon Aurora Serverless v2 scales database compute in fine-grained 0.5-ACU increments (1 ACU ≈ 2 GiB RAM) without dropping connections, while Amazon RDS Proxy pools and shares thousands of ephemeral Lambda connections and cuts failover recovery times by up to 66%.",
                "summary": "Combine Aurora Serverless v2 with Amazon RDS Proxy to elastically scale database compute and pool bursty Lambda connections.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-proxy.html",
                "cheat": ["Aurora Serverless v2 (0.5 ACU scaling) + RDS Proxy (connection pooling + faster failover) = ideal for spiky Lambda + SQL."]
            },
            {
                "examSet": "set-4",
                "title": "Combining Instant Auto-Scaling with Multi-AZ Automated Failover",
                "scenario": "An e-commerce checkout team adopts Aurora Serverless v2 for flash-sale elasticity, yet compliance rules also require continuous Availability Zone redundancy and automated sub-minute writer failover without dropping cluster availability.",
                "question": "How should an Aurora Serverless v2 cluster be architected to guarantee Multi-AZ automated failover?",
                "correct": "Deploy an Aurora Serverless v2 reader instance in a second Availability Zone for rapid failover.",
                "distractors": [
                    ("Run a single Aurora Serverless v2 writer instance since Aurora storage replicates across 3 AZs.", "While Aurora storage spans 3 AZs, a single DB compute instance must wait minutes to replace itself if an AZ fails without a standby reader."),
                    ("Create a standalone RDS MySQL Read Replica pointing asynchronously to the Aurora writer endpoint.", "Standard RDS MySQL replicas do not belong to the shared Aurora distributed cluster volume or execute fast in-cluster failover."),
                    ("Schedule automated cluster snapshots every 5 minutes and launch replacement clusters via Lambda.", "Snapshot restores take far longer than sub-minute failover via an active Aurora Serverless v2 reader in a second AZ.")
                ],
                "why": "Aurora Serverless v2 supports standard Aurora Multi-AZ topologies (mixing Serverless v2 writers/readers or provisioned readers). Adding a Serverless v2 reader in a second AZ lets Aurora promote that warm reader cleanly in under a minute during an AZ outage.",
                "summary": "Deploy an Aurora Serverless v2 reader in a secondary Availability Zone to combine instant ACU scaling with rapid Multi-AZ failover.",
                "doc": "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html",
                "cheat": ["Single Aurora instance lacks fast failover compute; add an Aurora reader in another AZ for Multi-AZ HA."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 65. AWS Compute Optimizer, AWS Budgets & Cost Anomaly Detection
    # -------------------------------------------------------------------------
    {
        "id": 65,
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["AWS Compute Optimizer", "AWS Budgets", "AWS Cost Anomaly Detection"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Organization-Wide ML Rightsizing via AWS Compute Optimizer",
                "scenario": "An enterprise manages thousands of EC2 instances and EBS volumes across 100 AWS Organizations accounts. Telemetry shows average CPU running below 5%, and FinOps wants machine-learning rightsizing recommendations across the Organization.",
                "question": "Which AWS service generates automated ML rightsizing recommendations across accounts in AWS Organizations?",
                "correct": "Deploy AWS Compute Optimizer at the payer account to analyze CloudWatch metrics.",
                "distractors": [
                    ("Run custom CloudWatch Python scripts via SSM Run Command stopping EC2 nodes under 10% CPU.", "Automated custom shutdown scripts risk killing standby nodes or batch coordinators without analyzing memory or burst peaks."),
                    ("Deploy AWS Trusted Advisor cost checks across member accounts to resize oversized EC2 instances automatically.", "Trusted Advisor provides static check alerts rather than ML-driven cross-account rightsizing across EC2, Fargate, EBS, and Lambda."),
                    ("Attach an AWS Trusted Advisor SCP across the Organization root rejecting oversized EC2 launches.", "Trusted Advisor gives static rule checks rather than deep 14-day/3-month ML utilization curves or SCP enforcement.")
                ],
                "why": "AWS Compute Optimizer aggregates up to 14 days (or 3 months paid) of CloudWatch utilization data across AWS Organizations to recommend optimal EC2 instance types, Auto Scaling groups, EBS volumes, ECS on Fargate, and Lambda memory sizes.",
                "summary": "AWS Compute Optimizer uses ML on CloudWatch history across Organizations to recommend rightsizing across EC2, EBS, ECS, and Lambda.",
                "doc": "https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html",
                "cheat": ["Compute Optimizer: ML rightsizing for EC2, ASG, EBS, ECS on Fargate, Lambda across AWS Organizations."]
            },
            {
                "examSet": "set-2",
                "title": "Forecasted Spend Alerts & Automated EC2 Stops via AWS Budgets",
                "scenario": "A startup sets a strict $5,000 monthly AWS spend ceiling. Engineering leads need email alerts whenever forecasted spend tops $4,500, and non-production EC2 dev hosts must stop automatically if actual monthly spend reaches $5,000.",
                "question": "Which AWS cost governance setup triggers forecasted alerts and stops dev instances automatically at $5,000?",
                "correct": "Create AWS Budgets alerts tracking $4,500 forecasts and Budget Actions stopping dev EC2 at $5,000.",
                "distractors": [
                    ("Enable AWS Cost Anomaly Detection without limits so ML stops running instances automatically during any burst.", "Cost Anomaly Detection flags unexpected spend patterns via SNS/email rather than tracking a fixed $5,000 cap or stopping EC2."),
                    ("Deploy AWS Compute Optimizer with strict monthly cost limits blocking IAM users once actual spend hits $4,500.", "Compute Optimizer generates rightsizing guidance rather than tracking fixed monthly dollar caps or stopping EC2 hosts."),
                    ("Run nightly Athena queries on AWS Cost and Usage Reports emailing budget notices manually to leads.", "Building custom Athena SQL scripts over CUR files recreates features built natively into AWS Budgets and Budget Actions.")
                ],
                "why": "AWS Budgets tracks actual and forecasted spend against custom monthly thresholds, while AWS Budget Actions execute automated IAM policy restrictions, SCP attachments, or EC2/RDS instance stops automatically once thresholds breach.",
                "summary": "AWS Budgets notifies on actual or forecasted spend and triggers automated EC2/RDS stops or IAM actions via Budget Actions.",
                "doc": "https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html",
                "cheat": ["AWS Budgets: Threshold tracking (actual OR forecasted) + Budget Actions (stop EC2/RDS or apply IAM/SCP deny)."]
            },
            {
                "examSet": "set-3",
                "title": "Catching Unexpected GPU Spend Surges via Cost Anomaly Detection",
                "scenario": "A quantitative trading firm wants continuous protection against sudden, unexpected AWS billing spikes—such as a misconfigured script launching dozens of expensive GPU instances—without maintaining manual static thresholds across 30 services.",
                "question": "Which AWS service automatically detects unusual spending spikes using machine learning with root-cause attribution?",
                "correct": "Activate AWS Cost Anomaly Detection monitors with automated Amazon SNS root-cause alerts.",
                "distractors": [
                    ("Configure static AWS Budgets monthly ceiling alerts set to $100,000 across every linked account.", "Static monthly ceilings fire too late in the month to catch gradual anomalies early across growing teams."),
                    ("Enable AWS Config managed rules checking EC2 security group compliance.", "AWS Config checks infrastructure compliance postures rather than performing ML financial anomaly detection."),
                    ("Configure Amazon GuardDuty across all accounts to block IAM API calls launching GPU instances unexpectedly.", "GuardDuty flags credential/network security threats using logs rather than modeling per-service billing time-series anomalies.")
                ],
                "why": "AWS Cost Anomaly Detection continuously models historical usage across accounts and services with machine learning, catching abnormal spend spikes early and pinning down the exact Region, service, and account without static thresholds.",
                "summary": "AWS Cost Anomaly Detection catches unexpected billing spikes using ML models without requiring static threshold maintenance.",
                "doc": "https://docs.aws.amazon.com/cost-management/latest/userguide/getting-started-ad.html",
                "cheat": ["Cost Anomaly Detection: ML-based spend anomaly alerting + root cause (service, account, Region, usage type)."]
            },
            {
                "examSet": "set-4",
                "title": "Multi-Account FinOps Rightsizing & Anomaly Governance",
                "scenario": "A FinOps team manages 80 AWS Organizations accounts running EC2, EBS, ECS on Fargate, and Lambda workloads. Newly deployed Lambda functions lack utilization recommendations initially, and management also wants automated ML alerts if unexpected spend surges occur across any service without maintaining static budgets per team.",
                "question": "Which governance combination provides ML rightsizing across Organizations and automated spend-spike alerting with minimal manual tuning?",
                "correct": "Enable AWS Compute Optimizer (requiring >= 50 Lambda invocations over 14 days) alongside AWS Cost Anomaly Detection.",
                "distractors": [
                    ("Install the CloudWatch agent inside every Lambda deployment ZIP and configure static $10,000 AWS Budgets per account.", "Lambda reports memory/duration metrics natively without the EC2 CloudWatch agent, and static budgets miss gradual service-level anomalies."),
                    ("Run manual Amazon Athena queries weekly over Cost and Usage Reports and inspect Trusted Advisor checks manually.", "Manual CUR SQL and static Trusted Advisor checks miss ML-driven Fargate/Lambda rightsizing curves and automated anomaly root-cause alerts."),
                    ("Configure CloudWatch Logs Insights dashboards across every account to stop underutilized EC2 instances automatically.", "CloudWatch Logs Insights parses log text rather than modeling multi-account ML rightsizing recommendations or billing spend anomalies.")
                ],
                "why": "AWS Compute Optimizer generates ML rightsizing guidance across Organizations (requiring >= 50 invocations in the last 14 days for Lambda, without needing an agent), while AWS Cost Anomaly Detection catches unexpected spend spikes across services and accounts with root-cause attribution.",
                "summary": "Pair AWS Compute Optimizer (>= 50 Lambda invocations in 14 days) with AWS Cost Anomaly Detection for automated ML FinOps governance.",
                "doc": "https://docs.aws.amazon.com/compute-optimizer/latest/ug/view-lambda-recommendations.html",
                "cheat": ["EC2 RAM rightsizing requires CloudWatch Agent; Lambda requires >= 50 invocations in last 14 days (no agent needed)."]
            }
        ]
    }
]
