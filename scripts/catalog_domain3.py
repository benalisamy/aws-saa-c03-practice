# scripts/catalog_domain3.py
# Domain 3: Design High-Performing Architectures (13 Single-Choice Topics x 4 Sets = 52 SC + 8 MC = 60 Questions)
# SAA-C03 Domain 3 represents ~24% of the exam (15 of 65 questions per set = 23.1%).
# Notice: Topics 42 and 50 are implemented as Multi-Choice questions in multichoice_catalog.py.

domain3_topics = [
    # -------------------------------------------------------------------------
    # 38. EC2 Placement Groups (Cluster, Spread, Partition, Single-AZ limits)
    # -------------------------------------------------------------------------
    {
        "id": 38,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon EC2", "High Performance Computing", "Placement Groups", "Amazon Textract", "Amazon Comprehend"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Ultra-Low-Latency HPC Nodes in Cluster Placement Groups",
                "scenario": "A computational fluid dynamics team runs tight-coupled MPI workloads across 32 compute nodes on Amazon EC2. The simulation needs the lowest possible node-to-node network latency and maximum 100 Gbps bisection bandwidth inside one Availability Zone.",
                "question": "Which EC2 placement configuration satisfies these tightly coupled HPC bandwidth and latency demands?",
                "correct": "Launch all 32 EC2 compute nodes inside a Cluster Placement Group provisioned within a single AZ.",
                "distractors": [
                    ("Deploy all 32 instances across three Availability Zones inside an Auto Scaling Group behind cross-zone ALBs.", "Distributing HPC worker nodes across separate Availability Zones introduces 1-2 ms inter-AZ latency unacceptable for tight MPI barriers."),
                    ("Attach Elastic Fabric Adapters over VPC Peering linking multiple standalone VPCs.", "Inter-Region VPC peering incurs tens of milliseconds of latency; tight MPI coupling needs adjacent single-AZ rack locality."),
                    ("Provision an Amazon EFS Max I/O file system across three Availability Zones for MPI inter-node writes.", "Distributed NFS file writes incur millisecond disk-lock latencies rather than microsecond direct network memory passing.")
                ],
                "why": "A Cluster Placement Group packs EC2 instances physically close together on high-bandwidth switches inside one Availability Zone, delivering sub-millisecond latency and up to 100 Gbps (or 200 Gbps with EFA) inter-node throughput.",
                "summary": "Choose Cluster Placement Groups within a single Availability Zone for tightly coupled HPC workloads demanding maximum packet throughput.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html",
                "cheat": ["Cluster Placement Group: Single AZ only, lowest latency, highest PPS/bandwidth (homogeneous Nitro instances best)."]
            },
            {
                "examSet": "set-2",
                "title": "Physical Rack Isolation via Spread Placement Groups",
                "scenario": "A quantitative trading desk runs 6 critical low-latency matching engine EC2 instances across two Availability Zones. Risk rules mandate guaranteeing no two matching nodes share the same underlying physical host, power switch, or hardware rack.",
                "question": "Which EC2 placement strategy enforces strict per-instance physical hardware isolation?",
                "correct": "Deploy all 6 instances inside a Spread Placement Group spanning multiple AZs (up to 7 instances per AZ).",
                "distractors": [
                    ("Deploy all 6 trading instances in a Cluster Placement Group restricted to one AZ.", "Cluster Placement Groups co-locate instances closely in identical or adjacent racks, increasing correlated rack failure blast radius."),
                    ("Deploy 6 instances inside an Auto Scaling Group using a default Launch Template without placement rules.", "Default EC2 placement spreads opportunistically without strict hardware guarantee that two matching instances avoid identical racks."),
                    ("Deploy all 6 instances inside a Partition Placement Group configured with one single partition across AZs.", "Assigning 1 partition still packs instances together inside the same logical hardware group rather than isolating each instance individually.")
                ],
                "why": "Spread Placement Groups guarantee every member instance runs on distinct underlying physical hardware racks with isolated network and power components across up to 7 running instances per Availability Zone.",
                "summary": "Spread Placement Groups isolate up to 7 instances per AZ on strictly separate physical hardware racks to prevent correlated failures.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html",
                "cheat": ["Spread Placement Group: Max 7 running instances per AZ.", "Each instance sits on dedicated separate rack/hardware."]
            },
            {
                "examSet": "set-3",
                "title": "Rack-Isolated Distributed Data Nodes with Partition Groups",
                "scenario": "A telemetry team deploys a 45-node Apache Kafka and HDFS analytics cluster on Amazon EC2. To protect replica shards from correlated rack power or top-of-rack switch failures while scaling cleanly past 7 nodes per AZ, broker tiers must map onto separate logical racks.",
                "question": "Which EC2 placement group scales beyond 7 instances per AZ while isolating shard replicas across racks?",
                "correct": "Launch the cluster in a Partition Placement Group (up to 7 partitions per AZ) aligned with Kafka racks.",
                "distractors": [
                    ("Provision all 45 Kafka brokers in one Spread Placement Group confined inside one Availability Zone.", "Spread Placement Groups cap strictly at 7 running instances per Availability Zone, making 45 instances impossible in one AZ."),
                    ("Deploy all 45 brokers inside a single Cluster Placement Group inside us-east-1a with EFA adapters on.", "Cluster Placement Groups pack instances closely on shared racks, increasing risk that one top-of-rack switch kills an entire topic quorum."),
                    ("Attach Multi-Attach io2 Block Express EBS volumes across AZs to isolate Kafka brokers onto distinct racks.", "EBS io2 Multi-Attach works solely within one AZ and shares one single block disk rather than isolating distributed Kafka rack replicas.")
                ],
                "why": "Partition Placement Groups support hundreds of instances divided across independent rack-isolated partitions (up to 7 partitions per AZ), exposing partition numbers via instance metadata so Kafka/HDFS/Cassandra avoid placing replica sets in identical racks.",
                "summary": "Partition Placement Groups scale large distributed topologies (HDFS, Kafka, Cassandra) while separating partitions onto distinct hardware racks.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html",
                "cheat": ["Partition Placement Group: No 7-instance total cap (up to 7 partitions/AZ, hundreds of EC2 instances).", "Ideal for HDFS, Cassandra, Kafka."]
            },
            {
                "examSet": "set-4",
                "title": "Serverless Document OCR & NLP Classification via Textract and Comprehend",
                "scenario": "A healthcare claims processor ingests 500,000 scanned PDF insurance forms daily into Amazon S3. Engineering must extract structured key-value tables from the scanned images and classify claim text sentiment and medical entities into downstream queues—without training custom deep-learning OCR models or managing GPU servers.",
                "question": "Which managed AWS AI pipeline extracts form tables and classifies entities with the least operational overhead?",
                "correct": "Invoke Amazon Textract asynchronously on S3 uploads and pass extracted tables to Amazon Comprehend for classification.",
                "distractors": [
                    ("Train custom PyTorch OCR and BERT NLP models on Amazon SageMaker GPU endpoints behind an Application Load Balancer.", "Building and tuning custom SageMaker GPU models adds months of ML engineering and continuous endpoint inference cost."),
                    ("Use Amazon Rekognition DetectText to parse multi-page PDF tables and trigger AWS Glue crawlers to classify text entities.", "Rekognition targets photos/short street signs rather than multi-page PDF form tables, and Glue crawlers infer schema metadata rather than NLP entity classification."),
                    ("Deploy Amazon Transcribe medical batch jobs over the scanned PDFs and route transcripts into Amazon Kendra indexes.", "Amazon Transcribe converts audio/video speech into text rather than performing optical character recognition on scanned PDF documents.")
                ],
                "why": "**Amazon Textract** natively extracts text, key-value pairs, and tables from multi-page scanned PDFs without ML training, while **Amazon Comprehend** provides managed NLP entity recognition and custom text classification serverlessly.",
                "summary": "Combine Amazon Textract (OCR/tables/forms) and Amazon Comprehend (NLP entities/classification) for serverless document processing.",
                "doc": "https://docs.aws.amazon.com/textract/latest/dg/what-is.html",
                "cheat": ["Amazon Textract = OCR + Forms + Tables from scanned PDFs/images.", "Amazon Comprehend = NLP (sentiment, PII, entities, topic/document classification)."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 39. EC2 Instance Families (Compute, Memory, Storage NVMe, GPU Accelerated)
    # -------------------------------------------------------------------------
    {
        "id": 39,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon EC2", "AWS Graviton", "High Performance Computing"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "CPU-Bound Video Transcoding on Compute Optimized EC2",
                "scenario": "A media startup runs distributed FFmpeg video encoding pipelines across an EC2 fleet. Profiling shows CPU cycles stay pegged at 100% while RAM utilization remains below 15%. Architects want maximum CPU price/performance per dollar.",
                "question": "Which EC2 instance family maximizes compute throughput per vCPU for CPU-bound encoding?",
                "correct": "Use Compute Optimized EC2 instances (such as C6g or C7g Graviton) matching high CPU-to-RAM demands.",
                "distractors": [
                    ("Deploy General Purpose burstable instances (such as t4g.nano) running with T2/T3 Unlimited credits.", "Burstable T-series instances cost significantly extra for sustained CPU credits over long encoding runs and pack limited network bandwidth."),
                    ("Deploy Memory Optimized R7i instances configured with 8:1 memory-to-vCPU ratios across worker fleets.", "Paying for high-memory R-series instances wastes budget on unused gigabytes of RAM when FFmpeg uses under 15% memory."),
                    ("Run continuous 3-hour 4K video encoding renders inside AWS Lambda functions capped at 128 MB.", "AWS Lambda imposes a hard 15-minute invocation timeout and assigns fractional vCPU at 128 MB, stalling multi-hour FFmpeg jobs.")
                ],
                "why": "Compute Optimized families (`C6g`, `C7g`, `C7i`) provide the highest ratio of vCPU performance to cost, built explicitly for compute-bound batch pipelines, video encoding, high-performance APIs, and gaming backends.",
                "summary": "Pick Compute Optimized EC2 families (C-series) for CPU-bound encoding, modeling, and high-throughput web workloads.",
                "doc": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html",
                "cheat": ["C = Compute optimized (lowest cost per CPU power).", "M = General balanced.", "R/X = Memory optimized.", "I/D = Storage NVMe/HDD optimized."]
            },
            {
                "examSet": "set-2",
                "title": "Large In-Memory Redis Clusters on Memory Optimized Families",
                "scenario": "An enterprise operates a self-hosted 512 GB in-memory cache cluster storing real-time fraud scoring feature vectors. Any swap paging to EBS immediately breaches the strict sub-millisecond SLA, requiring maximum RAM per vCPU economically.",
                "question": "Which EC2 family aligns best with memory-dense in-memory database caches?",
                "correct": "Provision Memory Optimized EC2 instances (such as R6g or R7g) offering high memory-to-vCPU ratios.",
                "distractors": [
                    ("Deploy Compute Optimized C7i instances stripped down to 2:1 memory ratios and expand Linux OS swap partitions on gp3.", "Low-RAM C-series nodes force OS swapping onto gp3 EBS disks, pushing access latency from microseconds into tens of milliseconds."),
                    ("Migrate the cluster onto Amazon EBS gp3 volumes striped with RAID 0 on t3.small instances.", "Tiny t3.small instances hold only 2 GB RAM, leaving over 500 GB spilled onto network-attached disk regardless of RAID bandwidth."),
                    ("Provision Accelerated Computing P5 GPU instances strictly to access their 64 vCPU cores for single-thread Redis loops.", "P5 GPU instances carry extreme hourly costs for Tensor Core ML hardware completely unused by RAM-bound caching.")
                ],
                "why": "Memory Optimized families (`R6g`, `R7g`, `X2idn`) deliver an 8:1 (or higher) GiB-to-vCPU ratio specifically engineered for big in-memory caches, Redis/SAP HANA, and real-time analytics without overpaying for idle vCPUs.",
                "summary": "Select Memory Optimized EC2 instances (R or X series) when workloads are memory-bound rather than CPU-bound.",
                "doc": "https://docs.aws.amazon.com/ec2/latest/instancetypes/mo.html",
                "cheat": ["Memory Optimized (R/X/U series): Built for high RAM workloads like in-memory caches, real-time analytics, and SAP HANA."]
            },
            {
                "examSet": "set-3",
                "title": "High-IOPS Scratch NoSQL Nodes Using Local NVMe I-Series",
                "scenario": "A clickstream ingestion cluster runs a replicated distributed NoSQL database requiring millions of ultra-low-latency local random read/write IOPS per node directly onto ephemeral disks, tolerating ephemeral disk loss safely via multi-AZ cluster replication.",
                "question": "Which EC2 instance family provides built-in high-IOPS local NVMe SSD instance store volumes?",
                "correct": "Deploy Storage Optimized EC2 instances (I4i or I3en) equipped with local Nitro NVMe SSD storage.",
                "distractors": [
                    ("Attach Amazon EBS Throughput Optimized HDD (st1) magnetic volumes directly to Standard M6i nodes.", "Throughput Optimized HDD (st1) provides sequential streaming up to 500 IOPS—far slower than millions of random database IOPS."),
                    ("Launch standard Compute Optimized C6g instances using strictly network-attached EBS gp2 volumes.", "Standard C6g instances lack local NVMe SSDs and single gp2 volumes top out at 16,000 IOPS with network EBS hop latency."),
                    ("Store live random-write NoSQL SSTables inside Amazon S3 Standard accessed via FUSE drivers.", "Amazon S3 object stores reject in-place random byte updates and add high HTTP per-request latency incompatible with distributed NVMe engines.")
                ],
                "why": "Storage Optimized instances (`I3en`, `I4i`, `Im4gn`) feature physically attached AWS Nitro NVMe SSD instance store volumes delivering multi-million random IOPS at ultra-low microsecond local storage latency.",
                "summary": "Use Storage Optimized instances (I4i, I3en) when replicated distributed NoSQL or caching workloads need millions of local NVMe IOPS.",
                "doc": "https://docs.aws.amazon.com/ec2/latest/instancetypes/so.html",
                "cheat": ["I-series = NVMe SSD local instance storage (high random IOPS).", "Remember: Instance store is ephemeral (replicate at app layer or snapshot elsewhere)."]
            },
            {
                "examSet": "set-4",
                "title": "Distributed Deep Learning Training on Accelerated P/G Instances",
                "scenario": "An AI research team trains multi-billion-parameter computer vision neural networks across large datasets stored in S3. Running matrix tensor multiplications solely on x86 vCPUs takes weeks per epoch, demanding dedicated hardware GPU accelerators.",
                "question": "Which EC2 instance family provides dedicated NVIDIA GPU acceleration for deep learning training?",
                "correct": "Launch Accelerated Computing EC2 instances (P5, P4de, or G5) featuring NVIDIA Tensor Core GPUs.",
                "distractors": [
                    ("Deploy Memory Optimized X2iedn fleets featuring terabytes of DDR4 system RAM without GPUs.", "High host RAM fails to speed massively parallel floating-point matrix multiplications compared to Tensor Core GPU accelerators."),
                    ("Deploy AWS Graviton C7g compute clusters across Spot pools using solely general ARM CPUs.", "ARM Graviton CPUs deliver great general-purpose web performance yet remain orders of magnitude slower than GPUs on LLM/vision matrix ops."),
                    ("Provision Storage Optimized D3en HDD instances connected to massive sequential HDD arrays.", "D3en instances optimize dense low-cost sequential HDD capacity for Hadoop data lakes rather than floating-point ML compute.")
                ],
                "why": "Accelerated Computing families (`P4d`, `P5`, `G5`, `Trn1`/`Inf2`) bundle NVIDIA GPUs or AWS Trainium/Inferentia silicon directly on instances to accelerate matrix operations by orders of magnitude.",
                "summary": "Choose Accelerated Computing EC2 families (P/G/Trn series) for deep learning training, inference, 3D rendering, and GPU compute.",
                "doc": "https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html",
                "cheat": ["P/Trn/G families = Accelerated Computing (GPUs / ML accelerators).", "P/Trn = heavy training; G/Inf = graphics & ML inference."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 40. Amazon EBS gp3 vs gp2 (Modern Specs: 80,000 IOPS / 2,000 MiB/s)
    # -------------------------------------------------------------------------
    {
        "id": 40,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon EBS", "Storage Optimization", "Cost Optimization"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Eliminating Over-Sized gp2 Disks via Amazon EBS gp3",
                "scenario": "An enterprise operates hundreds of database log volumes on EBS General Purpose SSD (`gp2`). Because `gp2` ties IOPS to capacity, engineers oversized every volume to 1 TB strictly to achieve 3,000 baseline IOPS—leaving 70% of paid gigabytes empty.",
                "question": "How can the team cut monthly EBS bills while preserving identical 3,000 IOPS performance?",
                "correct": "Switch the live volumes to EBS gp3, reduce excess capacity, and retain 3,000 baseline IOPS.",
                "distractors": [
                    ("Migrate volumes from gp2 to Throughput Optimized HDD (st1) for cheaper magnetic disk rates.", "Magnetic st1 volumes max around 500 IOPS, fail random low-latency transactional patterns, and cannot host OS boot partitions."),
                    ("Enable EBS Multi-Attach on existing gp2 disks so neighboring EC2 instances share unused blocks.", "EBS Multi-Attach applies solely to Provisioned IOPS io1/io2 volumes within one AZ and never pools unused capacity across independent databases."),
                    ("Store database write-ahead transaction logs inside Amazon S3 mounted via S3FS-FUSE adapters.", "Object storage mounted via FUSE adds HTTP request overhead, breaks atomic disk writes, and fails database transaction latency rules.")
                ],
                "why": "EBS `gp3` includes 3,000 IOPS and 125 MiB/s throughput free regardless of volume size (even on a 300 GiB disk) and charges ~20% less per GB than `gp2`, removing the forced over-provisioning tax completely.",
                "summary": "Migrate oversized gp2 volumes to EBS gp3 to shrink unnecessary GB allocation while retaining 3,000 free baseline IOPS at ~20% lower per-GB cost.",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html",
                "cheat": ["gp3 baseline: 3,000 IOPS & 125 MiB/s FREE at ANY size + ~20% cheaper/GB than gp2.", "Note: Downsizing existing EBS partitions requires snapshot/restore or copying into a smaller new volume; gp3 migration eliminates future bloat cleanly."]
            },
            {
                "examSet": "set-2",
                "title": "Independent Throughput Scaling on EBS gp3 Without Adding Storage",
                "scenario": "A 200 GB EC2 application database volume requires scaling disk throughput from 125 MiB/s to 500 MiB/s to speed daily ETL reads—without allocating extra unnecessary terabytes of storage or detaching the volume offline.",
                "question": "Which block volume modification adds 500 MiB/s throughput online without expanding disk gigabytes?",
                "correct": "Update the live volume to EBS gp3 online and scale provisioned throughput to 500 MiB/s.",
                "distractors": [
                    ("Provision 2 TB of gp2 storage exclusively to raise the burst throughput limit on disk.", "Expanding gp2 to 2 TB adds unnecessary storage costs permanently and caps baseline gp2 throughput at 250 MiB/s per volume anyway!"),
                    ("Replace the root gp2 volume offline with Cold HDD (sc1) for sequential analytical reads.", "Cold HDD (sc1) provides up to 250 MiB/s max throughput, suffers high HDD seek latency, and requires offline instance downtime."),
                    ("Deploy four small gp2 volumes striped together inside OS LVM RAID 0 without resizing pools.", "Attaching four separate gp2 volumes increases storage foot-print overhead and forces complex OS RAID rebuilds instead of single-click Elastic Volumes.")
                ],
                "why": "EBS `gp3` decouples IOPS (up to 80,000) and throughput (up to 2,000 MiB/s, scaled at 0.25 MiB/s per provisioned IOPS with >=2,000 IOPS or standalone up to 1,000+ depending on provisioned IOPS ratio) completely from volume GB capacity via live Elastic Volumes.",
                "summary": "EBS gp3 lets you increase throughput (up to 2,000 MiB/s) and IOPS (up to 80,000) online via Elastic Volumes without expanding GB size.",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html",
                "cheat": ["gp3 scales up to 80,000 IOPS (max 500 IOPS/GiB) & 2,000 MiB/s independently without adding storage capacity!"]
            },
            {
                "examSet": "set-3",
                "title": "Eliminating gp2 Burst Exhaustion on 100 GB OLTP Microservice Volumes",
                "scenario": "A systems architect investigates intermittent latency spikes across dozens of 100 GB EC2 microservice database volumes running on Amazon EBS `gp2`. CloudWatch metrics reveal that volumes throttle down to 300 baseline IOPS once initial burst credits deplete during sustained daytime traffic, without needing extra disk space.",
                "question": "Which storage change eliminates burst credit exhaustion and guarantees sustained 3,000 IOPS with the lowest monthly cost?",
                "correct": "Switch the 100 GB volumes online to EBS gp3, delivering 3,000 baseline IOPS at lower per-GB cost.",
                "distractors": [
                    ("Expand each gp2 volume from 100 GB up to 1 TB strictly to raise its baseline performance ratio to 3,000 IOPS.", "Increasing gp2 capacity to 1 TB removes burst throttling but forces paying for 900 GB of unused storage at higher gp2 per-GB rates."),
                    ("Convert the 100 GB gp2 volumes to EBS io2 Block Express configured with 3,000 provisioned IOPS per disk.", "io2 Block Express delivers 99.999% durability and sub-ms latency, but adds unnecessary provisioned IOPS charges compared to gp3's free 3,000 IOPS."),
                    ("Migrate the database logs onto EBS Throughput Optimized HDD (st1) volumes sized at 500 GB.", "st1 magnetic HDD volumes max around 500 IOPS for sequential streaming and degrade random OLTP database latency severely.")
                ],
                "why": "Volumes under 1 TiB on `gp2` receive only `3 × GiB` baseline IOPS (300 IOPS on 100 GB) plus temporary burst credits that drain under sustained load. Converting online to `gp3` provides 3,000 sustained non-burst IOPS and 125 MiB/s free at ~20% lower per-GB cost.",
                "summary": "Migrate credit-throttled gp2 volumes under 1 TiB to EBS gp3 to unlock 3,000 sustained free baseline IOPS at ~20% lower per-GB cost.",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html",
                "cheat": ["100 GiB gp2 = 300 sustained IOPS (bursts until credit balance hits 0!).", "100 GiB gp3 = 3,000 sustained IOPS always."]
            },
            {
                "examSet": "set-4",
                "title": "Zero-Downtime Elastic Upgrade of gp2 to High-Throughput gp3",
                "scenario": "A growing 500 GB EC2 transactional database on `gp2` currently gets 1,500 baseline IOPS. Traffic growth demands upgrading the live disk smoothly to 12,000 IOPS and 500 MiB/s throughput without rebooting, restoring snapshots, or inflating disk size past 500 GB.",
                "question": "Which live modification upgrades this database volume without application downtime?",
                "correct": "Replace legacy gp2 with EBS gp3 via Elastic Volumes at 12,000 IOPS and 500 MiB/s.",
                "distractors": [
                    ("Create a snapshot, detach gp2, and rebuild a 4 TB gp2 disk to unlock 12,000 IOPS.", "Resizing gp2 forces creating a 4 TB disk (wasting 3.5 TB!), caps throughput at 250 MiB/s, and triggers painful maintenance downtime."),
                    ("Migrate database files over rsync onto an attached Amazon EFS share during business hours.", "Moving transactional random block database storage to network NFS EFS increases latency and breaks POSIX disk optimization."),
                    ("Switch the database volume to Cold HDD (sc1) paired with ElastiCache for Redis read caching.", "Cold HDD degrades random transactional throughput completely and cannot absorb synchronous WAL database durability writes.")
                ],
                "why": "Amazon EBS Elastic Volumes upgrades `gp2` -> `gp3` live without detaching or downtime, and since `gp3` supports up to 500 IOPS/GiB (`500 × 500 = 250,000` theoretical vs 80,000 cap) and up to 2,000 MiB/s, configuring 12,000 IOPS & 500 MiB/s succeeds effortlessly.",
                "summary": "Use EBS Elastic Volumes to migrate gp2 -> gp3 online and dial in up to 80,000 IOPS and 2,000 MiB/s without downtime or wasted capacity.",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modify-volume.html",
                "cheat": ["gp3 max limits: 80,000 IOPS (up to 500 IOPS/GiB) and 2,000 MiB/s throughput; live upgrade via Elastic Volumes."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 41. Amazon EBS io2 Block Express (Up to 256,000 IOPS / 4,000 MB/s / 99.999%)
    # -------------------------------------------------------------------------
    {
        "id": 41,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon EBS", "io2 Block Express", "Mission-Critical Databases"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Mission-Critical SAN Performance Beyond gp3 Limits",
                "scenario": "A clearinghouse runs a tier-1 Oracle trading database on Nitro EC2 instances requiring sustained spikes of 200,000 IOPS, 3,200 MB/s throughput, sub-millisecond (<500 µs) disk latency, and 99.999% volume durability on one block volume.",
                "question": "Which Amazon EBS volume type satisfies these extreme IOPS, throughput, latency, and durability specs?",
                "correct": "Attach an Amazon EBS Provisioned IOPS SSD io2 Block Express volume to Nitro EC2 nodes.",
                "distractors": [
                    ("Provision an EBS General Purpose SSD gp3 volume scaled up to maximum IOPS and throughput.", "Even modern gp3 caps at 80,000 IOPS, 2,000 MiB/s throughput, single-digit millisecond latency, and 99.8%-99.9% durability."),
                    ("Deploy an Amazon EFS Regional file system with Elastic Throughput set to 3,200 MB/s.", "Amazon EFS introduces ~1-3 ms network file latency rather than sub-millisecond (<500 µs) SAN block device I/O."),
                    ("Configure an Amazon S3 bucket attached via Interface Endpoints and S3 Express caching.", "Amazon S3 is an object storage service lacking raw block storage formatting required by Oracle ASM/datafiles.")
                ],
                "why": "Amazon EBS `io2` (all powered by Block Express on Nitro instances) delivers up to **256,000 IOPS**, **4,000 MB/s** throughput, **sub-millisecond average latency (<500 µs)**, and **99.999% durability**, far surpassing `gp3` (80k / 2,000 MiB/s / single-digit ms).",
                "summary": "Select Amazon EBS io2 Block Express on Nitro instances for tier-1 DBs needing >80k IOPS, >2,000 MB/s, <500µs latency, or 99.999% durability.",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html",
                "cheat": ["io2 Block Express: 256,000 IOPS, 4,000 MB/s, 64 TiB max, 1,000 IOPS/GiB, 99.999% durability, sub-ms latency (<500 µs)."]
            },
            {
                "examSet": "set-2",
                "title": "Achieving 99.999% Storage Durability for Core Banking Ledgers",
                "scenario": "Core banking regulators audit a tier-1 relational database on EC2 and mandate an Annual Failure Rate (AFR) at or below 0.001% (99.999% volume durability) on single-volume attached SAN storage without downgrading durability guarantees.",
                "question": "Which Amazon EBS storage volume class guarantees five-nines (99.999%) block durability?",
                "correct": "Deploy Amazon EBS io2 Block Express volumes backed by AWS's 99.999% durability architecture.",
                "distractors": [
                    ("Provision Amazon EBS io1 Provisioned IOPS SSD volumes offering 99.9% annual volume durability baselines.", "Legacy io1 and gp2/gp3 volumes provide 99.8% to 99.9% durability—roughly 100x higher annualized failure risk than io2."),
                    ("Configure General Purpose SSD gp3 volumes striped via Linux mdadm RAID 0 across four separate AZ disks.", "RAID 0 striping across independent disks actually multiplies failure probability whenever any single member volume fails."),
                    ("Use locally attached EC2 Instance Store NVMe disks paired with hourly cron copies to S3 Standard.", "Instance Store NVMe volumes are ephemeral—suffering host loss destroys unsaved transactions before hourly S3 copies complete.")
                ],
                "why": "`io2` (Block Express) provides **99.999%** durability (0.001% annual failure rate), which is **100x more durable** than `gp2`, `gp3`, or `io1` (99.8%–99.9%).",
                "summary": "Choose EBS io2 Block Express whenever workloads mandate 99.999% durability instead of 99.8%–99.9% (`gp3`/`io1`).",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html",
                "cheat": ["Durability comparison: gp2/gp3/io1 = 99.8%-99.9%; io2 Block Express = 99.999% (100x higher)!"]
            },
            {
                "examSet": "set-3",
                "title": "Migrating 180,000-IOPS SAP HANA SANs onto AWS Nitro",
                "scenario": "An enterprise migrates an on-premises SAP HANA appliance requiring 180,000 random IOPS and 3,000 MB/s single-volume disk throughput with consistent sub-millisecond storage response onto Amazon EC2 High Memory instances.",
                "question": "Which single-volume EBS architecture matches SAP HANA's 180,000 IOPS SAN specification cleanly?",
                "correct": "Attach an AWS Nitro EC2 instance to one EBS io2 Block Express volume at 180,000 IOPS.",
                "distractors": [
                    ("Attach an EBS io1 volume onto any non-Nitro generation EC2 host provisioned at 180,000 IOPS.", "Legacy io1 maxes out at 64,000 IOPS per volume, and older non-Nitro hosts cap total EBS attachment IOPS far lower."),
                    ("Attach a gp3 volume provisioned to maximum 80,000 IOPS relying on free burst I/O credits.", "gp3 volumes never offer burst performance and hard-cap strictly at 80,000 IOPS and 2,000 MiB/s regardless of disk size."),
                    ("Store SAP HANA active logs inside Amazon FSx for Windows Multi-AZ over SMB.", "SAP HANA on Linux requires low-latency POSIX/SAN storage rather than network Windows SMB shares.")
                ],
                "why": "Built exclusively for AWS Nitro instances, `io2` Block Express scales single-volume performance to 256,000 IOPS and 4,000 MB/s with sub-millisecond SAN latency—eliminating multi-volume RAID striping complexity for SAP HANA.",
                "summary": "Pair Nitro-based EC2 instances with single-volume EBS io2 Block Express up to 256,000 IOPS for heavy enterprise SAP/Oracle SANs.",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html",
                "cheat": ["All io2 volumes run on Block Express (as of Apr 2025); requires Nitro EC2 instances to exceed 32,000/64,000 IOPS up to 256,000 IOPS."]
            },
            {
                "examSet": "set-4",
                "title": "Upgrading Legacy io1 SAN Volumes to io2 Block Express",
                "scenario": "A core financial SQL Server cluster runs on legacy EBS `io1` volumes capped at 64,000 IOPS and 1,000 MB/s per volume. Peak end-of-quarter settlement batches now demand 120,000 IOPS, 2,500 MB/s, sub-millisecond latency, and 99.999% volume durability on a single EBS volume without OS RAID striping.",
                "question": "Which EBS migration satisfies the single-volume IOPS, throughput, and durability requirements at equivalent per-unit rates?",
                "correct": "Upgrade the SQL Server volumes on Nitro EC2 hosts to EBS io2 Block Express provisioned at 120,000 IOPS.",
                "distractors": [
                    ("Convert the database volumes to EBS gp3 provisioned up to its maximum 80,000 IOPS and 2,000 MiB/s ceiling.", "gp3 hard-caps at 80,000 IOPS, 2,000 MiB/s throughput, single-digit millisecond latency, and 99.8%–99.9% durability."),
                    ("Stripe four local EC2 Instance Store NVMe volumes in OS RAID 0 with hourly backups to Amazon S3.", "Instance Store NVMe volumes are ephemeral and lose uncommitted transactions on host stop or hardware failure."),
                    ("Attach an Amazon EFS Regional file system configured with Elastic Throughput over NFSv4 mounts.", "Amazon EFS is a shared network file system delivering ~1–3 ms latency rather than sub-millisecond block SAN I/O.")
                ],
                "why": "At identical GB and IOPS pricing to legacy `io1`, `io2` Block Express on AWS Nitro instances scales a single volume up to 256,000 IOPS (1,000 IOPS/GiB), 4,000 MB/s, sub-millisecond latency (<500 µs), and 99.999% durability.",
                "summary": "Convert legacy io1 volumes to EBS io2 Block Express on Nitro EC2 to unlock up to 256k IOPS, 4,000 MB/s, <500µs latency, and 99.999% durability.",
                "doc": "https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html",
                "cheat": ["io2 vs io1 same cost -> 100x durability (99.999%), 1,000 IOPS/GiB (vs 50), 256k IOPS (vs 64k), 4,000 MB/s (vs 1,000)."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 43. Amazon EFS (Multi-AZ POSIX, General Purpose Performance, Elastic Throughput, Lambda)
    # -------------------------------------------------------------------------
    {
        "id": 43,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon EFS", "Amazon EC2", "AWS Lambda"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Shared Multi-AZ POSIX Linux Storage via Amazon EFS",
                "scenario": "A containerized content management platform runs across 100 Linux EC2 instances distributed evenly across three Availability Zones. Every node requires concurrent read/write shared file access with strict POSIX file locking and zero disk capacity pre-allocation.",
                "question": "Which AWS storage architecture provides multi-AZ shared POSIX file access for Linux fleets?",
                "correct": "Deploy an Amazon EFS Regional file system across all three Availability Zones with mount targets.",
                "distractors": [
                    ("Enable Multi-Attach on an Amazon EBS io2 volume mounted across 100 nodes in three AZs.", "EBS Multi-Attach limits attachments to 16 Nitro instances exclusively within the SAME Availability Zone."),
                    ("Configure an Amazon S3 bucket accessed from every EC2 host via S3FS-FUSE client drivers.", "S3FS-FUSE lacks atomic POSIX byte-range file locking and introduces high HTTP latency on concurrent small file writes."),
                    ("Provision an Amazon FSx for Windows File Server cluster shared via Linux Samba clients.", "FSx for Windows uses SMB/NTFS designed for Windows Active Directory workloads rather than native Linux POSIX workloads.")
                ],
                "why": "Amazon EFS Regional is a fully managed serverless NFSv4 POSIX file system spanning multiple AZs automatically, scaling storage petabytes elastically and supporting thousands of concurrent Linux connections.",
                "summary": "Use Amazon EFS Regional for elastic, serverless, POSIX-compliant multi-AZ shared Linux storage across thousands of instances.",
                "doc": "https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html",
                "cheat": ["EFS Regional: Multi-AZ durable, mounts via NFSv4 simultaneously on thousands of EC2, ECS, EKS, and Lambda workers."]
            },
            {
                "examSet": "set-2",
                "title": "Minimizing Per-Operation Metadata Latency on Concurrent EFS",
                "scenario": "A CMS and developer tooling workload running on hundreds of containers performs tens of thousands of rapid open, stat, and metadata lookups per second across small files on Amazon EFS. A legacy file system deployed in `Max I/O` mode shows elevated per-file operation latency.",
                "question": "Which EFS performance mode delivers the lowest per-operation latency per AWS best practices?",
                "correct": "Migrate workloads onto an Amazon EFS Regional file system running in General Purpose performance mode.",
                "distractors": [
                    ("Switch the existing file system permanently to Max I/O mode alongside Provisioned throughput.", "Per AWS documentation, Max I/O exhibits higher per-operation latency than General Purpose—AWS always recommends General Purpose now for faster performance."),
                    ("Create an Amazon FSx for Windows File Server using SMB Multichannel for Linux metadata.", "Linux NFS containers cannot achieve native Linux POSIX inode performance over Windows SMB protocol translation layers."),
                    ("Replace shared EFS storage with local ephemeral EC2 Instance Store NVMe disks on nodes.", "Local ephemeral NVMe volumes cannot share unified state across hundreds of dynamically scaling containers.")
                ],
                "why": "Modern Amazon EFS Regional General Purpose performance mode supports 900k–2.5M+ read IOPS (up to ~1 ms read latency) and has **lower per-operation latencies** than legacy `Max I/O` mode, making General Purpose AWS's universal performance recommendation.",
                "summary": "Always use Amazon EFS General Purpose performance mode for lowest per-operation metadata latency (avoid Max I/O unless legacy constraints apply).",
                "doc": "https://docs.aws.amazon.com/efs/latest/ug/performance.html",
                "cheat": ["AWS recommends General Purpose ALWAYS for faster per-op latency (even at 900k-2.5M read IOPS under Elastic Throughput!).", "Max I/O has higher per-operation latency."]
            },
            {
                "examSet": "set-3",
                "title": "Spiky EFS Throughput Scaling Without Over-Provisioning Storage",
                "scenario": "An analytics application stores only 100 GB in Amazon EFS yet executes erratic analytical bursts jumping from 5 MB/s to 1,000 MB/s within seconds without predictable warning windows. The architect wants pay-as-you-go bandwidth scaling without provisioning dummy files.",
                "question": "Which Amazon EFS throughput mode adapts automatically to unpredictable bursts on small datasets?",
                "correct": "Configure Amazon EFS with Elastic Throughput scaling bandwidth automatically up to GiB/s.",
                "distractors": [
                    ("Set EFS to Bursting Throughput mode using baseline 5 MB/s credits during analytics.", "A tiny 100 GB EFS volume only gets ~5 MiB/s baseline in Bursting mode, draining burst credits rapidly and throttling workloads."),
                    ("Store 20 TB of zero-filled padding files on EFS to raise Bursting bandwidth quotas.", "Storing 20 TB of dummy garbage data solely for Bursting throughput wastes thousands of dollars monthly in unused storage charges."),
                    ("Set Provisioned Throughput permanently at 1,500 MB/s despite idle off-peak periods.", "Static Provisioned Throughput bills 24/7 for unused gigabits per second during idle intervals rather than paying strictly per GB transferred.")
                ],
                "why": "EFS Elastic Throughput removes capacity planning entirely for spiky, unpredictable workloads—automatically scaling read/write bandwidth up to gigabytes per second and billing purely based on actual data read and written.",
                "summary": "Use Amazon EFS Elastic Throughput (default) for spiky, unpredictable file workloads rather than overpaying for idle Provisioned bandwidth.",
                "doc": "https://docs.aws.amazon.com/efs/latest/ug/performance.html#throughput-modes",
                "cheat": ["EFS Elastic Throughput = Fully pay-per-MB transferred (best for spiky/unpredictable!).", "Provisioned = Fixed MB/s fee 24/7 (best for steady high utilization)."]
            },
            {
                "examSet": "set-4",
                "title": "Sharing Mutable Large Datasets Across EC2 and AWS Lambda",
                "scenario": "A data processing pipeline updates 40 GB machine learning reference models daily using EC2 training hosts, while hundreds of concurrent AWS Lambda inference invocations inside the VPC must mount and read the updated models concurrently exceeding Lambda's 10 GB `/tmp` space.",
                "question": "Which shared file service integrates natively with both EC2 instances and AWS Lambda functions?",
                "correct": "Configure an Amazon EFS Access Point and attach its shared mount to VPC-connected Lambda functions.",
                "distractors": [
                    ("Attach a shared Amazon EBS io2 Multi-Attach volume directly onto all concurrent AWS Lambda sandboxes.", "AWS Lambda serverless functions do not support attaching block-level Amazon EBS volumes."),
                    ("Use cold-started Lambda functions copying all 40 GB of reference models out of S3 to Lambda /tmp.", "Lambda ephemeral /tmp storage caps strictly at 10,240 MB (10 GB), failing to hold 40 GB models while slowing cold starts."),
                    ("Deploy SMB Windows clients inside Python Lambda packages targeting Amazon FSx for Windows shares.", "Lambda functions do not support kernel-level SMB/CIFS mounts directly like native managed EFS Access Point integration.")
                ],
                "why": "AWS Lambda natively supports attaching Amazon EFS Access Points (inside the same VPC), giving stateless serverless functions immediate shared persistent POSIX storage spanning terabytes alongside EC2 training nodes.",
                "summary": "Mount Amazon EFS via EFS Access Points inside VPC-attached Lambda functions whenever shared or >10 GB model files are needed.",
                "doc": "https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html",
                "cheat": ["Lambda /tmp max = 10 GB (ephemeral).", "Need >10 GB or shared mutable files on Lambda? Attach Amazon EFS!"]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 44. Amazon FSx for Windows File Server (SMB, AD, Shadow Copies, DR, Multi-AZ)
    # -------------------------------------------------------------------------
    {
        "id": 44,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon FSx", "AWS Storage Gateway", "Microsoft Active Directory", "Amazon EC2"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Native SMB & Active Directory Shares via FSx for Windows",
                "scenario": "An enterprise migrates legacy .NET Windows Server apps to EC2 across multiple Availability Zones. Applications depend on native Windows SMB protocol, Microsoft Active Directory domain authentication, Windows NTFS Access Control Lists (ACLs), and DFS namespaces.",
                "question": "Which fully managed AWS file service preserves native Windows SMB and Active Directory fidelity?",
                "correct": "Deploy Amazon FSx for Windows File Server in Multi-AZ mode joined to AWS Managed Microsoft Active Directory.",
                "distractors": [
                    ("Deploy Amazon EFS Regional file systems and configure Windows nodes to mount Linux NFSv4.1 endpoints.", "Amazon EFS lacks SMB multichannel, NTFS file ACLs, and native Active Directory domain identity semantics required by legacy Windows apps."),
                    ("Provision AWS Storage Gateway S3 File Gateway appliances on EC2 instances mounted via NFS client drivers.", "S3 File Gateway adds virtual appliance maintenance, does not support native Windows SMB opportunistic locks/DFS cleanly like FSx, and incurs cache sync lag."),
                    ("Enable Amazon EBS gp3 Multi-Attach across Windows Server failover clusters spanning multiple Availability Zones.", "EBS gp3 does not support Multi-Attach, and EBS volumes cannot attach across multiple Availability Zones simultaneously.")
                ],
                "why": "Amazon FSx for Windows File Server is powered natively by Windows Server, providing pure SMB 3.1, NTFS ACLs, DFS Replication/Namespaces, and direct Active Directory joins across Multi-AZ synchronous mirrors.",
                "summary": "Choose Amazon FSx for Windows File Server for native SMB, NTFS ACLs, DFS, and Microsoft Active Directory integration.",
                "doc": "https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html",
                "cheat": ["FSx for Windows = Real managed Windows file server (SMB, NTFS ACLs, AD join, DFS, VSS Shadow Copies)."]
            },
            {
                "examSet": "set-2",
                "title": "Hybrid Local File Caching Backed by S3 via S3 File Gateway",
                "scenario": "A regional hospital network stores 250 TB of radiology scans in Amazon S3, yet on-premises imaging workstations require sub-millisecond local SMB/NFS access to recent scans without storing all 250 TB on expensive on-premises SAN arrays. Cold scans must stay transparently retrievable from S3 on demand.",
                "question": "Which hybrid storage architecture exposes local cached SMB/NFS shares backed durably by Amazon S3?",
                "correct": "Deploy an AWS Storage Gateway Amazon S3 File Gateway appliance on-premises caching hot files locally over SMB/NFS.",
                "distractors": [
                    ("Schedule AWS DataSync incremental jobs nightly syncing the entire 250 TB S3 repository onto local workstation disks.", "DataSync performs scheduled batch transfers rather than presenting a transparent local SMB/NFS cache that pulls cold S3 objects on demand."),
                    ("Configure an Amazon EFS file system mounted directly by hospital workstations over a public internet VPN tunnel.", "Amazon EFS incurs WAN round-trip latency on every POSIX file read and lacks a local on-premises SSD cache appliance."),
                    ("Deploy an AWS Storage Gateway Tape Gateway virtual appliance connected to on-premises backup servers via iSCSI.", "Tape Gateway emulates virtual iSCSI tape libraries (VTL) for backup archives rather than exposing live SMB/NFS file shares.")
                ],
                "why": "An **Amazon S3 File Gateway** (AWS Storage Gateway) runs locally on-premises (VMware/Hyper-V/KVM or hardware appliance), exposes SMB and NFS shares backed 1-to-1 by S3 objects, and caches recently accessed files on local SSDs for low-latency reads.",
                "summary": "Use AWS Storage Gateway S3 File Gateway for local on-premises SMB/NFS caching backed durably by Amazon S3 objects.",
                "doc": "https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html",
                "cheat": ["S3 File Gateway = Local NFS/SMB cache backed 1:1 by S3 objects.", "Volume Gateway = iSCSI block volumes backed by EBS snapshots.", "Tape Gateway = Virtual iSCSI tape library."]
            },
            {
                "examSet": "set-3",
                "title": "Cross-Region Disaster Recovery Copies for FSx File Shares",
                "scenario": "An organization stores 40 TB of shared legal contracts on Amazon FSx for Windows File Server in us-east-1. Compliance dictates replicating encrypted point-in-time file system backups automatically to us-west-2 nightly for regional disaster recovery.",
                "question": "Which solution automates cross-Region FSx backup replication with minimal effort?",
                "correct": "Schedule an AWS Backup plan protecting FSx for Windows with cross-Region copy to a us-west-2 vault.",
                "distractors": [
                    ("Attach an S3 Cross-Region Replication rule directly onto the managed FSx storage backend cluster.", "S3 Replication rules operate exclusively on customer S3 buckets rather than internal managed FSx block subsystems."),
                    ("Run Windows Robocopy scripts over cross-region VPC peering copying modified files continuously.", "Maintaining EC2 Robocopy workers adds high network polling burden and lacks immutable recovery-point vault versioning."),
                    ("Configure an Amazon RDS Cross-Region Read Replica mirroring NTFS metadata tables into us-west-2.", "RDS Read Replicas manage relational database engines rather than Windows file shares.")
                ],
                "why": "Amazon FSx for Windows integrates natively with AWS Backup (or native FSx cross-region backup copy) so daily snapshots replicate automatically to secondary AWS Regions (`us-west-2`) without running EC2 sync hosts.",
                "summary": "Orchestrate cross-Region FSx for Windows backup replication effortlessly via AWS Backup cross-Region copy policies.",
                "doc": "https://docs.aws.amazon.com/fsx/latest/WindowsGuide/using-backups.html",
                "cheat": ["AWS Backup protects EFS, EBS, RDS, DynamoDB, S3, and FSx (Windows/Lustre/NetApp/OpenZFS) with cross-Region/cross-account copies."]
            },
            {
                "examSet": "set-4",
                "title": "Zero-Remount Multi-AZ Failover on Enterprise Windows File Shares",
                "scenario": "A hospital radiology application reads DICOM folders continuously over UNC file shares (`\\\\files.corp.local\\share`). If an Availability Zone goes offline, Windows clients must fail over automatically in seconds without users remounting mapped drives.",
                "question": "Which FSx deployment configuration delivers synchronous Multi-AZ failover with automatic DFS namespacing?",
                "correct": "Use Multi-AZ deployment architecture on Amazon FSx for Windows with synchronous standby replicas.",
                "distractors": [
                    ("Deploy two Single-AZ FSx file systems switching mapped drives via Group Policy.", "Two Single-AZ shares lack synchronous intra-AZ failover replication and force manual remounts causing application disconnects."),
                    ("Provision an AWS Storage Gateway S3 File Gateway in one AZ backed by S3 durability.", "A single-AZ File Gateway EC2/VM appliance creates a local single point of failure unless clustered externally and still lacks FSx Continuous Availability SMB."),
                    ("Deploy Amazon EFS One Zone file systems mounted over NFS onto Windows clusters.", "EFS One Zone resides inside a single AZ and loses availability completely during an AZ disruption.")
                ],
                "why": "Multi-AZ FSx for Windows continuously provisions an active file server plus a synchronous standby in a secondary AZ, executing automated DNS and SMB Continuous Availability failover in ~30 seconds with zero manual drive remounts.",
                "summary": "Select Multi-AZ deployment on FSx for Windows File Server for synchronous cross-AZ replication and transparent automated failover.",
                "doc": "https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html",
                "cheat": ["FSx Windows Multi-AZ: Synchronous standby in another AZ + SMB Continuous Availability (CA) shares -> seamless failover."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 45. Amazon FSx for Lustre (ML/HPC Parallel POSIX, S3 DRA Lazy Load, Scratch)
    # -------------------------------------------------------------------------
    {
        "id": 45,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon FSx", "Amazon S3", "S3 Express One Zone", "Machine Learning"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Parallel Sub-Millisecond GPU ML Storage Linked to S3 via FSx Lustre",
                "scenario": "An autonomous-vehicle AI startup trains multi-GPU vision models reading petabytes of telemetry images from Amazon S3. GPUs stall waiting on slow downloads unless storage sustains hundreds of GB/s throughput, millions of IOPS, sub-millisecond latency, and two-way S3 sync.",
                "question": "Which managed parallel POSIX file system maximizes GPU cluster saturation and syncs cleanly with S3?",
                "correct": "Deploy an Amazon FSx for Lustre Persistent system linked directly to S3.",
                "distractors": [
                    ("Deploy an Amazon EFS Regional file system in Max I/O mode across every GPU EC2 node.", "Amazon EFS targets general POSIX sharing at single-digit millisecond latency rather than parallel Lustre hundreds-of-GB/s GPU speeds."),
                    ("Configure the S3 data lake on GPU workers via S3FS-FUSE without Lustre striping.", "S3FS-FUSE translates POSIX calls slowly into HTTP APIs over single TCP streams, starving high-cost GPU tensor cores."),
                    ("Attach an EBS io2 Block Express volume via Multi-Attach across 128 GPU training nodes.", "EBS Multi-Attach supports max 16 Nitro instances strictly inside one AZ and cannot natively sync objects to/from Amazon S3.")
                ],
                "why": "Amazon FSx for Lustre delivers hundreds of GB/s of aggregated parallel POSIX throughput, millions of IOPS, sub-millisecond latency, and seamless bidirectional Amazon S3 Data Repository Integration.",
                "summary": "Use Amazon FSx for Lustre linked to S3 when ML training or HPC simulations need hundreds of GB/s and sub-ms parallel POSIX throughput.",
                "doc": "https://docs.aws.amazon.com/fsx/latest/LustreGuide/what-is.html",
                "cheat": ["FSx for Lustre = Sub-ms latency, hundreds of GB/s throughput, millions IOPS, native S3 lazy import/export."]
            },
            {
                "examSet": "set-2",
                "title": "Bidirectional Lazy S3 Synchronization in Quantitative HPC",
                "scenario": "A quantitative hedge fund runs financial Monte Carlo clusters reading historical tick archives stored in S3. Analysts want a compute-adjacent POSIX workspace that only pulls object bytes from S3 when actually opened by simulation threads and exports results back automatically.",
                "question": "Which storage capability lazy-loads S3 inputs on demand and writes results back cleanly?",
                "correct": "Configure FSx for Lustre with an S3 Data Repository Association (DRA) enabling export.",
                "distractors": [
                    ("Run AWS DataSync batch transfers pulling petabytes of historical ticks into EBS beforehand.", "Pre-copying entire multi-petabyte S3 datasets before simulations inspect subsets wastes massive disk costs and hours of wait time."),
                    ("Configure Amazon EFS Replication into an S3 Glacier Flexible Retrieval bucket using Lambda object triggers.", "EFS does not provide native transparent S3 lazy-loading POSIX files synchronized dynamically via S3 Data Repository Associations."),
                    ("Route S3 historical ticks through Kinesis Data Streams into RAM disks on EC2 workers.", "Kinesis retains streaming records briefly and cannot index petabyte historical object namespaces for random POSIX file access.")
                ],
                "why": "S3 Data Repository Associations on FSx for Lustre import key metadata namespaces immediately at low overhead and stream actual file payload bytes lazily from S3 upon first read—while exporting new/changed outputs automatically back to S3.",
                "summary": "Link FSx for Lustre to S3 using Data Repository Associations to lazy-load requested files on first read and auto-export results.",
                "doc": "https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html",
                "cheat": ["DRA (Data Repository Association): Bidirectional S3 link supporting Auto-Import and Auto-Export."]
            },
            {
                "examSet": "set-3",
                "title": "Short-Lived 4-Hour Burst Scratch Compute at Lowest Cost",
                "scenario": "A genomics sequencing lab executes 4-hour daily DNA alignment pipelines pulling inputs from S3 and writing outputs back to S3 immediately before tearing down clusters. Short jobs tolerate rerunning from S3 if a storage node fails, prioritizing the lowest FSx hourly cost.",
                "question": "Which FSx for Lustre deployment type fits transient 4-hour HPC burst processing economically?",
                "correct": "Provision FSx for Lustre Scratch (SCRATCH_2) for ephemeral short-term compute runs.",
                "distractors": [
                    ("Provision an FSx for Lustre Persistent SSD deployment with multi-AZ automatic failover.", "FSx Persistent file systems replicate data on SSD/HDD targets continuously at higher monthly pricing suited for long-lived state."),
                    ("Deploy Amazon FSx for Windows File Server Multi-AZ with Shadow Copies and Active Directory.", "FSx Windows incurs multi-AZ Windows/SMB server licensing costs unsuited for temporary Linux bioinformatics burst scratch."),
                    ("Provision 100 gp3 EBS volumes pre-loaded via Snowball Edge before each 4-hour job.", "Physical Snowball shipment and manual EBS volume management cannot align with quick daily 4-hour bioinformatics jobs.")
                ],
                "why": "FSx for Lustre Scratch (`SCRATCH_2`) file systems omit replication overhead to deliver peak burst throughput per dollar (~half the cost of Persistent SSD) for temporary workloads safely backed by durable S3 inputs/outputs.",
                "summary": "Pick FSx for Lustre Scratch deployment (`SCRATCH_2`) for ephemeral, short-lived high-throughput jobs whose durable state lives in S3.",
                "doc": "https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html",
                "cheat": ["Scratch Lustre: Temporary, zero replication, lowest cost.", "Persistent Lustre: Longer-term jobs, automatically replaces failed storage servers within the same AZ."]
            },
            {
                "examSet": "set-4",
                "title": "Single-Digit Millisecond ML Object Storage via S3 Express One Zone",
                "scenario": "A foundation-model training cluster runs hundreds of distributed PyTorch workers in a single Availability Zone that read and checkpoint millions of small tensor shards via standard S3 APIs. S3 Standard object-request latency and per-request fees bottleneck epoch times, and workers do not require multi-AZ object storage for transient checkpoints.",
                "question": "Which Amazon S3 storage architecture delivers consistent single-digit millisecond object access with minimal code changes?",
                "correct": "Store active training shards and checkpoints inside an Amazon S3 Express One Zone directory bucket in the compute AZ.",
                "distractors": [
                    ("Switch the training bucket to S3 Intelligent-Tiering with Archive Access enabled in a general-purpose bucket.", "S3 Intelligent-Tiering targets variable-access archival savings in general-purpose buckets rather than single-digit millisecond object API latency."),
                    ("Mount an Amazon EFS One Zone file system across all workers using General Purpose mode.", "Amazon EFS exposes POSIX NFS mounts rather than native S3 REST PutObject/GetObject APIs and incurs higher latency at massive parallel object request rates."),
                    ("Deploy S3 Standard general-purpose buckets fronted by an Amazon CloudFront distribution with edge caching.", "CloudFront caches public HTTP read payloads at edge PoPs and adds overhead for rapid intra-AZ read/write checkpoint mutations.")
                ],
                "why": "Amazon S3 Express One Zone uses S3 directory buckets co-located in a single Availability Zone to deliver consistent single-digit millisecond data access (up to 10x faster than S3 Standard) and 50% lower request costs for latency-sensitive AI/ML training and analytics via standard S3 APIs.",
                "summary": "Use Amazon S3 Express One Zone directory buckets co-located in the compute AZ for single-digit millisecond S3 API access in AI/ML and analytics.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-one-zone.html",
                "cheat": ["S3 Express One Zone: Directory buckets in a single AZ, single-digit ms latency, up to 10x faster than S3 Standard, 50% lower request cost."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 46. AWS Lake Formation (Data Lake Column/Row FGAC, TBAC, Cross-Account)
    # -------------------------------------------------------------------------
    {
        "id": 46,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["AWS Lake Formation", "Amazon S3", "Amazon Athena"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Column-Level Data Lake Access Control via AWS Lake Formation",
                "scenario": "A clinical analytics team queries petabytes of Parquet trial datasets in an Amazon S3 data lake via Amazon Athena. Compliance rules mandate that marketing analysts may query solely non-PII summary columns while clinical researchers access full medical columns.",
                "question": "Which data governance architecture enforces column-level Athena permissions with minimal overhead?",
                "correct": "Turn on S3 Lake Formation fine-grained column SELECT permissions per IAM role.",
                "distractors": [
                    ("Deploy AWS Glue ETL jobs nightly writing isolated S3 Parquet tables into separate buckets.", "Duplicating petabytes across department S3 buckets doubles storage bills, introduces ETL sync drift, and multiplies job complexity."),
                    ("Create Athena SQL views per team using S3 prefix rules inside bucket policies.", "Bucket policies control whole S3 object paths and prefixes; they cannot inspect Parquet schemas or filter individual table columns."),
                    ("Run self-hosted Apache Ranger fleets on EC2 intercepting Athena JDBC requests.", "Running custom Ranger clusters adds patching, clustering, and operational overhead whereas Lake Formation enforces FGAC natively serverlessly.")
                ],
                "why": "AWS Lake Formation replaces duplicate data copies with Fine-Grained Access Control (FGAC) over Glue Data Catalog tables, returning authorized columns exclusively per IAM caller inside Athena, Redshift Spectrum, and EMR.",
                "summary": "Use AWS Lake Formation Fine-Grained Access Control to enforce column-level permissions cleanly without copying S3 data.",
                "doc": "https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html",
                "cheat": ["Lake Formation manages row-, column-, and cell-level S3 Data Lake security natively across Athena/EMR/Redshift Spectrum."]
            },
            {
                "examSet": "set-2",
                "title": "Scaling Governance to Thousands of Tables via LF-TBAC",
                "scenario": "An enterprise data lake spans 20 business units sharing thousands of tables queried by hundreds of analysts. Creating explicit table-by-table IAM resource policies continuously hits IAM character caps and overwhelms data governance admins.",
                "question": "Which AWS Lake Formation permission model scales access cleanly across thousands of tables?",
                "correct": "Adopt Lake Formation Tag-Based Access Control (LF-TBAC) across tables and IAM roles.",
                "distractors": [
                    ("Attach custom inline IAM policies onto each analyst IAM user listing specific S3 prefix ARNs per table.", "IAM policy size ceilings (2-10 KB) overflow rapidly across thousands of tables and S3 folder trees."),
                    ("Deploy S3 Object Lambda Access Points running authorization checks per GET against Amazon DynamoDB.", "Running per-GET Object Lambda functions on large Parquet analytical scans bottlenecks Athena latency and lacks SQL table schema context."),
                    ("Provision Secrets Manager entries storing per-table credentials rotated weekly by Lambda cron jobs.", "Athena and Lake Formation authorize queries via IAM principals and Lake Formation grants rather than per-table Secrets Manager passwords.")
                ],
                "why": "Lake Formation Tag-Based Access Control (`LF-TBAC`) applies taxonomy tags (such as `Domain=Finance`, `Sensitivity=Public`) onto databases/tables/columns and issues permission grants dynamically matching tags rather than naming thousands of individual tables.",
                "summary": "Use Lake Formation Tag-Based Access Control (LF-TBAC) to scale data lake governance cleanly across thousands of tables.",
                "doc": "https://docs.aws.amazon.com/lake-formation/latest/dg/tag-based-access-control.html",
                "cheat": ["LF-TBAC = Recommended scalable permission model in Lake Formation when table counts exceed dozens/hundreds."]
            },
            {
                "examSet": "set-3",
                "title": "Enforcing Row-Level Residency Filtering on Unified S3 Lakes",
                "scenario": "A multinational insurer stores global transaction rows inside one unified S3 Parquet data lake. Privacy audits require European analysts executing Athena SQL queries to see strictly rows where `country_code = 'EU'`, while US analysts see solely `'US'` rows.",
                "question": "How should the architect enforce transparent row-level SQL filtering across shared S3 files?",
                "correct": "Place Lake Formation row-level data filters on country_code predicates per regional analyst role.",
                "distractors": [
                    ("Use Amazon S3 Access Points restricted by source IP address blocks to filter European versus US Athena queries.", "S3 Access Points cannot filter rows inside shared Parquet files; they control whole-object prefix/bucket access only."),
                    ("Enable Amazon S3 Object Lock Compliance mode on European prefixes to prevent US analysts from reading EU rows.", "S3 Object Lock prevents premature object deletion or overwrite—it does not enforce SQL row-level read filtering."),
                    ("Run nightly EMR Spark jobs splitting every country into dedicated buckets with custom routing.", "Physical partitioning by country adds daily Spark batch latency and administrative duplication whenever new country rules arrive.")
                ],
                "why": "AWS Lake Formation Data Cells Filters evaluate boolean row filter expressions (such as `country_code = 'EU'`) transparently whenever Athena executes SQL scans—never requiring separate files or buckets.",
                "summary": "Configure AWS Lake Formation data filters to inject row-level and cell-level security filters transparently on Athena queries.",
                "doc": "https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html",
                "cheat": ["Lake Formation Data Filters support Row-level (`country_code='EU'`) AND Column-level filtering simultaneously!"]
            },
            {
                "examSet": "set-4",
                "title": "Zero-Copy Cross-Account Data Lake Queries via Resource Links",
                "scenario": "A conglomerate consolidates raw datasets in a central Data Lake AWS account S3 bucket. Analysts operating inside 12 downstream consumer AWS accounts need to query shared cataloged tables locally using Amazon Athena—with zero cross-account S3 object duplication.",
                "question": "Which sharing mechanism enables zero-copy cross-account data lake queries with centralized governance?",
                "correct": "Share tables via Lake Formation cross-account AWS RAM grants using local Glue Data Catalog links.",
                "distractors": [
                    ("Enable S3 Replication copying full central Parquet petabytes into every downstream consumer account.", "Copying petabytes into 12 separate accounts multiplies monthly S3 storage spend 12x unnecessarily."),
                    ("Create IAM users in the central Data Lake account with CSV keys for downstream account analysts.", "Handing out cross-account static IAM user keys breaks Organizations centralized federation and prevents per-consumer governance."),
                    ("Launch an Application Load Balancer across consumer VPCs via Peering forwarding SQL to S3.", "ALBs route HTTP web traffic only and cannot proxy Athena SQL queries or apply Data Catalog schema permissions.")
                ],
                "why": "Lake Formation uses AWS Resource Access Manager (RAM) to grant cross-account table/column permissions (plus vended short-lived S3 credentials), letting consumer accounts create lightweight Resource Links inside their local Glue Catalog and run Athena directly over shared S3 data with zero copying.",
                "summary": "Use Lake Formation cross-account grants + Resource Links to let external accounts query shared S3 lakes via Athena with zero data movement.",
                "doc": "https://docs.aws.amazon.com/lake-formation/latest/dg/cross-account-permissions.html",
                "cheat": ["Cross-account sharing in Lake Formation grants via AWS RAM + consumer creates Resource Link -> zero S3 bucket duplication!"]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 47. Amazon DynamoDB Global Tables (Active-Active Multi-Region, Conflict Resolution)
    # -------------------------------------------------------------------------
    {
        "id": 47,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon DynamoDB", "Global Tables", "DynamoDB Accelerator (DAX)", "Disaster Recovery"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Active-Active Multi-Region Sub-10ms Reads & Writes via DynamoDB",
                "scenario": "A multinational e-commerce app serves users across North America, Europe, and Asia. Shoppers everywhere demand local single-digit-millisecond reads AND writes for shopping carts, and architecture rules mandate surviving full Regional loss seamlessly.",
                "question": "Which database service delivers multi-region active-active local writes at single-digit millisecond latency?",
                "correct": "Run Amazon DynamoDB Global Tables continuously replicating writable tables across US, EU, and Asia Regions.",
                "distractors": [
                    ("Deploy Amazon RDS PostgreSQL Cross-Region Read Replicas globally using write forwarders.", "RDS cross-region replicas accept reads only; writes in Asia or Europe must travel synchronously back to one primary US writer."),
                    ("Provision Amazon Aurora Global Database across three Regions forwarding international writes to the US writer.", "While Aurora Global Database accelerates cross-ocean reads, multi-region write forwarding still incurs >100 ms cross-ocean RTT latency."),
                    ("Create custom Amazon S3 Cross-Region Replication paired with Step Functions synchronizing local DynamoDB tables.", "Custom S3 + Step Functions pipelines introduce multi-second delays, brittle conflict races, and massive custom maintenance.")
                ],
                "why": "Amazon DynamoDB Global Tables provide fully managed active-active multi-master replication across selected AWS Regions, serving both local reads and local writes in single-digit milliseconds everywhere automatically.",
                "summary": "Choose DynamoDB Global Tables for multi-region active-active low-latency local reads AND local writes globally.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html",
                "cheat": ["Aurora Global DB = Active-Passive writes (1 writer Region, fast local reads elsewhere).", "DynamoDB Global Tables = True Active-Active local writes everywhere!"]
            },
            {
                "examSet": "set-2",
                "title": "Resolving Simultaneous Multi-Region Write Conflicts in Global Tables",
                "scenario": "Users on a social media platform edit the exact same item simultaneously inside two DynamoDB Global Table replicas (`us-east-1` and `eu-west-1`) within 10 milliseconds of each other, creating concurrent update propagation across regions.",
                "question": "How does DynamoDB Global Tables reconcile simultaneous multi-Region writes on the same item?",
                "correct": "DynamoDB Global Tables resolve concurrent regional updates deterministically via last-writer-wins using item update timestamps.",
                "distractors": [
                    ("DynamoDB rejects conflicting edits with ConditionalCheckFailedException pending manual cleanup.", "Automatic active-active Global Tables never stall writes waiting for manual resolution across async regional edges."),
                    ("DynamoDB prioritizes whichever replica sits alphabetically earliest inside AWS Region naming.", "Global Tables reconcile concurrent edits by timestamp causality (last-writer-wins) rather than arbitrary Region alphabet order."),
                    ("DynamoDB spawns duplicate conflicting item records inside a temporary DynamoDB Streams DLQ table automatically.", "No secondary conflict DLQ items are created; the newest reconciliation timestamp overwrites identically across every replica.")
                ],
                "why": "Because Global Tables replicate writes asynchronously across Regions (~1 second), concurrent mutations on the same item resolve cleanly using **last-writer-wins** timestamp reconciliation across every replica.",
                "summary": "DynamoDB Global Tables resolve multi-region concurrent write conflicts automatically using a last-writer-wins timestamp policy.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html",
                "cheat": ["Conflict resolution in DynamoDB Global Tables: Last-writer-wins (LWW). Keep strong conditional checks intra-region if strict serialization needed."]
            },
            {
                "examSet": "set-3",
                "title": "Synchronizing Capacity Modes Across DynamoDB Global Table Replicas",
                "scenario": "A global retail team upgrades an existing 10 TB regional DynamoDB table into a multi-region Global Table (`2019.11.21` version) spanning `us-east-1` and `us-west-2` and wants writes in one Region never to fail replication from throttling on a slower replica.",
                "question": "Which capacity configuration must remain uniform across every replica table inside a DynamoDB Global Table?",
                "correct": "Configure all replicas identically in On-Demand mode or matching Auto Scaling capacity settings.",
                "distractors": [
                    ("Configure the primary us-east-1 replica as On-Demand while setting us-west-2 fixed at 5 WCU Provisioned mode.", "Mixing On-Demand with tiny fixed Provisioned WCU replicas causes replication throttling and is disallowed/strongly unsupported across v2 replicas."),
                    ("Enable Amazon S3 Versioning across attached backup buckets before regional DynamoDB Streams replicate items.", "S3 Versioning protects S3 object storage; DynamoDB Global Tables propagate updates directly via internal replication infrastructure."),
                    ("Run an AWS Glue crawler continuously across both Regions checking primary key partitions every 5 minutes.", "Glue Crawlers inspect analytics metadata schemas rather than maintaining sub-second operational DynamoDB table capacity alignment.")
                ],
                "why": "Under current DynamoDB Global Tables (version `2019.11.21`), all regional replicas share synchronized capacity configuration (either On-Demand everywhere or Provisioned Auto Scaling everywhere—and DynamoDB Streams with `NEW_AND_OLD_IMAGES` when reading streams or using legacy v1 tables).",
                "summary": "Ensure all DynamoDB Global Table replicas use matching On-Demand or Provisioned Auto Scaling capacity modes so writes replicate cleanly.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_reqs_bestpractices.html",
                "cheat": ["v2 Global Tables (2019.11.21): Synchronized On-Demand OR Provisioned Auto Scaling settings; add replicas onto populated tables anytime."]
            },
            {
                "examSet": "set-4",
                "title": "Microsecond Read Caching for DynamoDB via DAX",
                "scenario": "An e-commerce product catalog backed by Amazon DynamoDB serves 1 million read requests per second with repeated hot-item reads during flash sales. Engineering must drop read response times from single-digit milliseconds to microseconds and reduce RCU consumption without rewriting existing DynamoDB API application calls.",
                "question": "Which managed caching tier delivers microsecond DynamoDB read latency with full API compatibility?",
                "correct": "Deploy an Amazon DynamoDB Accelerator (DAX) cluster inside the VPC and point the DynamoDB SDK client to DAX.",
                "distractors": [
                    ("Place an Amazon ElastiCache for Valkey cluster in front of DynamoDB using custom cache-aside application code.", "ElastiCache requires rewriting application reads and writes with explicit cache-aside/invalidation logic rather than drop-in DynamoDB API compatibility."),
                    ("Enable Amazon DynamoDB Global Tables across three Regions and distribute reads round-robin via Route 53.", "Global Tables replicate tables across Regions at single-digit millisecond local latency rather than providing an in-memory microsecond VPC cache."),
                    ("Front the DynamoDB table directly with an Amazon CloudFront distribution caching GetItem POST bodies at edges.", "CloudFront does not speak AWS SigV4-signed DynamoDB SDK GetItem/Query endpoints natively inside private VPC tiers.")
                ],
                "why": "Amazon DynamoDB Accelerator (DAX) is a fully managed, write-through, in-memory cache built specifically for DynamoDB that cuts read latency to microseconds and offloads hot RCUs with zero application API rewrites (using the DAX SDK client).",
                "summary": "Use Amazon DynamoDB Accelerator (DAX) for microsecond DynamoDB read caching and RCU offloading with API compatibility.",
                "doc": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html",
                "cheat": ["DAX: Microsecond DynamoDB cache, DynamoDB-API-compatible, write-through (not for strongly consistent reads or write-heavy apps)."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 48. Amazon ElastiCache for Redis (Sessions, ZSET Leaderboards, Multi-AZ, Sharding)
    # -------------------------------------------------------------------------
    {
        "id": 48,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon ElastiCache", "Valkey / Redis OSS", "In-Memory Caching"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Stateless Web Auto Scaling by Externalizing Sessions to Valkey/Redis",
                "scenario": "An e-commerce app runs behind an Application Load Balancer inside an Auto Scaling Group. Shopping carts live inside local EC2 instance RAM under ALB Sticky Sessions—meaning shoppers lose entire carts whenever scale-in terminates instances.",
                "question": "Which design change enables zero-data-loss horizontal auto scaling for web fleets?",
                "correct": "Store user shopping cart session data inside a Multi-AZ ElastiCache for Valkey (or Redis OSS) cluster keeping EC2 stateless.",
                "distractors": [
                    ("Update the ALB Sticky Session cookie lifetime from 1 day to 7 days inside the target group settings.", "Longer sticky cookies cannot preserve in-memory RAM sessions once Auto Scaling shuts down or replaces an unhealthy EC2 target."),
                    ("Store user session payloads on each EC2 node's locally attached gp3 EBS volume using higher IOPS.", "EBS volumes bind strictly to individual EC2 instances inside one AZ and cannot share live RAM sessions across dynamic auto-scaled instances."),
                    ("Replace the Application Load Balancer with an AWS Global Accelerator endpoint caching active shopping carts at edge PoPs.", "Global Accelerator routes TCP/UDP traffic at edge Anycast routers without storing mutable application shopping cart state.")
                ],
                "why": "Externalizing ephemeral user sessions into a shared Multi-AZ ElastiCache for Redis replication group decouples web tiers completely, letting EC2 Auto Scaling scale in, terminate, or fail over any Availability Zone with zero lost shopping carts.",
                "summary": "Externalize HTTP session state to Multi-AZ ElastiCache for Redis so web fleets stay 100% stateless during Auto Scaling.",
                "doc": "https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/WhatIs.html",
                "cheat": ["Session state problem on Auto Scaling? -> Externalize to ElastiCache (Redis) or DynamoDB!"]
            },
            {
                "examSet": "set-2",
                "title": "Real-Time Ranked Gaming Leaderboards with Redis Sorted Sets",
                "scenario": "A mobile gaming studio runs global esports tournaments updating player scores thousands of times per second while millions of users poll top-100 live leaderboard rankings at sub-millisecond latency without bogging down SQL `ORDER BY` queries.",
                "question": "Which managed in-memory store and native data structure accelerate real-time ranked leaderboards?",
                "correct": "Run Amazon ElastiCache for Redis and store tournament rankings natively in Sorted Sets (ZSET).",
                "distractors": [
                    ("Deploy ElastiCache for Memcached utilizing simple key-value strings scanned repeatedly by workers.", "Memcached supports flat string keys only—forcing client servers to scan and re-sort millions of score entries repeatedly on every leaderboard read."),
                    ("Store rankings inside an Amazon S3 bucket queried continuously by Amazon Athena SQL ORDER BY jobs.", "Amazon Athena executes asynchronous analytics queries in seconds rather than sub-millisecond live gaming scores."),
                    ("Store every score update straight into Amazon Aurora RDS running real-time ORDER BY LIMIT queries.", "High-frequency score writes plus uncached SQL sorting across millions of rows saturates relational DB CPU quickly.")
                ],
                "why": "ElastiCache for Redis includes native `ZSET` (Sorted Sets) storing unique player scores ordered cleanly in O(log N) memory structures—serving real-time rank lookups and top-100 ranges in microseconds.",
                "summary": "Use Amazon ElastiCache for Redis Sorted Sets (ZSET) for real-time sorted leaderboards at microsecond latency.",
                "doc": "https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/WhatIs.html",
                "cheat": ["Redis supports rich structures (Sorted Sets/ZSET, Hashes, Lists, Geospatial, Pub/Sub, Persistence, Multi-AZ failover)."]
            },
            {
                "examSet": "set-3",
                "title": "High-Availability ElastiCache for Redis Surviving AZ Loss",
                "scenario": "A fintech analytics portal stores computed fraud score state inside Amazon ElastiCache for Redis. Loss of an individual cache server or entire Availability Zone outage must trigger automated sub-second replica promotion without manual DBA restarts.",
                "question": "Which ElastiCache for Redis configuration enforces automated multi-AZ failover protection?",
                "correct": "Deploy a Redis Replication Group across AZs with Multi-AZ and Auto-Failover turned on.",
                "distractors": [
                    ("Switch ElastiCache for Redis to an ElastiCache for Memcached cluster configured across three subnets.", "ElastiCache for Memcached offers zero native data replication or automated failover when a node dies."),
                    ("Attach an Application Load Balancer in front of a single-AZ Redis node targeting EC2 alarms.", "Application Load Balancers inspect HTTP web traffic only and cannot speak native Redis RESP protocols or promote cache replicas."),
                    ("Run manual RDB backups every 12 hours into S3 Glacier Instant Retrieval on single-node caches.", "Manual snapshots cannot prevent downtime or lose hours of volatile in-memory state when a single cache node fails.")
                ],
                "why": "Activating Multi-AZ with Automatic Failover inside a Redis Replication Group promotes an up-to-date read replica inside another Availability Zone seamlessly and swaps DNS seamlessly when the primary fails.",
                "summary": "Enable Multi-AZ with Automatic Failover inside ElastiCache for Redis replication groups for resilient cache uptime.",
                "doc": "https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/AutoFailover.html",
                "cheat": ["Redis Multi-AZ Auto-Failover: Promotes replica in another AZ automatically and updates Primary Endpoint DNS."]
            },
            {
                "examSet": "set-4",
                "title": "Scaling Redis Writes Horizontally via Cluster Mode Enabled",
                "scenario": "A viral trading analytics service pushes 2 TB of active cache datasets plus 500,000 cache writes per second—exceeding both RAM capacity and single-primary write throughput of a single Redis shard.",
                "question": "Which ElastiCache for Valkey or Redis OSS topology partitions memory and writes horizontally across shards?",
                "correct": "Configure Cluster Mode Enabled across multiple shards on Amazon ElastiCache for Valkey or Redis OSS.",
                "distractors": [
                    ("Attach 5 read replicas inside a Cluster Mode Disabled Redis replication group to split writes horizontally.", "With Cluster Mode Disabled, ALL write operations strictly hit ONE single primary shard; read replicas handle reads only."),
                    ("Attach a 2 TB Amazon EFS General Purpose share directly onto a small Redis primary as virtual RAM.", "Redis performs strictly in-memory operations rather than extending primary memory horizontally onto network NFS disk shares."),
                    ("Switch the caching tier directly onto an Amazon S3 Standard bucket fronted by S3 Gateway Endpoints.", "Amazon S3 delivers tens-of-milliseconds object HTTP latencies rather than sub-millisecond partitioned in-memory caching.")
                ],
                "why": "Cluster Mode Enabled (CME) distributes Redis's 16,384 hash slots across multiple independent primary shards (each optionally having Multi-AZ read replicas), scaling total write throughput and memory capacity horizontally.",
                "summary": "Enable Redis Cluster Mode (Cluster Mode Enabled) when datasets or write throughput exceed what one primary shard handles.",
                "doc": "https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Replication.Redis.Groups.html",
                "cheat": ["Cluster Mode Disabled: 1 Shard (1 Primary writes + up to 5 Replicas reads).", "Cluster Mode Enabled: Multiple Shards (horizontal partitioning of RAM AND writes across shards!)."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 49. Amazon ElastiCache for Memcached (Multithreaded, Auto Discovery, Cache-Aside)
    # -------------------------------------------------------------------------
    {
        "id": 49,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon ElastiCache", "Memcached", "Amazon API Gateway", "Performance Optimization"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Simple Multithreaded HTML Caching via ElastiCache Memcached",
                "scenario": "A high-traffic news site caches pre-rendered HTML article snippets in RAM. Cached snippets regenerate easily from Aurora upon cold start without needing persistence, Multi-AZ failover, or sorted data structures—requiring pure multithreaded node efficiency.",
                "question": "Which in-memory cache engine delivers simple, multithreaded key-value scaling cleanly?",
                "correct": "Provision an Amazon ElastiCache for Memcached cluster scaling horizontally across multiple nodes.",
                "distractors": [
                    ("Deploy a multi-shard Redis Cluster Mode replication group with Append-Only File (AOF) persistence and backup exports.", "Redis AOF persistence, complex replication groups, and snapshots add unnecessary overhead for purely transient reconstructible HTML caches."),
                    ("Configure an Amazon DynamoDB table in On-Demand capacity mode streaming updates into DynamoDB Streams.", "DynamoDB is a durable NoSQL disk database (single-digit ms) rather than a sub-millisecond multithreaded in-memory RAM cache."),
                    ("Launch an Amazon Aurora Serverless v2 cluster holding rendered HTML CLOB blobs inside InnoDB tables.", "Relaying flat cached HTML blobs through a SQL engine adds heavy connection and query parsing latency versus pure Memcached RAM.")
                ],
                "why": "Amazon ElastiCache for Memcached excels at pure, transient object caching: it runs **multithreaded** (saturating multiple vCPUs per node cleanly), scales horizontally up to 20 nodes simply, and skips persistence/failover complexity.",
                "summary": "Pick ElastiCache for Memcached when caching simple volatile objects needing multithreaded scale without persistence or complex structures.",
                "doc": "https://docs.aws.amazon.com/AmazonElastiCache/latest/mem-ug/WhatIs.html",
                "cheat": ["Memcached = Multithreaded, pure key-value object cache, zero persistence/failover.", "Redis = Single/I/O-threaded engine, Multi-AZ failover, persistence, rich ZSET/List structures."]
            },
            {
                "examSet": "set-2",
                "title": "Dynamic Node Detection via ElastiCache Auto Discovery",
                "scenario": "A web cluster distributes keys across a 10-node ElastiCache for Memcached ring. Operations often adds or removes cache nodes dynamically to track traffic without deploying code or restarting dozens of web app containers manually.",
                "question": "Which in-memory cache discovery mechanism updates active cluster topology seamlessly on clients?",
                "correct": "Deploy the ElastiCache Cluster Client using Auto Discovery pointed directly at the Configuration Endpoint.",
                "distractors": [
                    ("Store every individual cache node IP address inside EC2 env files refreshed via SSM Run Command.", "Static node IP lists break cache partitioning consistency whenever clusters scale out or heal replaced nodes."),
                    ("Place a Network Load Balancer in front of all 10 Memcached nodes to distribute hashes round-robin.", "Sending key lookups blindly round-robin via NLB breaks Memcached consistent client-side key hashing, slashing cache hit ratios to 10%."),
                    ("Store active node addresses inside an Amazon Route 53 private hosted zone with weighted A records.", "Standard DNS weighted records cannot distribute consistent-hash slot maps cleanly without ElastiCache Auto Discovery.")
                ],
                "why": "ElastiCache Auto Discovery exposes a persistent **Configuration Endpoint** letting Memcached Cluster Client SDKs detect added or removed nodes automatically without modifying application configuration or restarting nodes.",
                "summary": "Pair ElastiCache for Memcached with Auto Discovery client libraries pointed at the Configuration Endpoint to track scaling seamlessly.",
                "doc": "https://docs.aws.amazon.com/AmazonElastiCache/latest/mem-ug/AutoDiscovery.html",
                "cheat": ["Memcached Auto Discovery uses a Configuration Endpoint so clients discover new/removed cache nodes without hardcoding node lists."]
            },
            {
                "examSet": "set-3",
                "title": "Exploiting Multi-Core Cache Throughput in Memcached vs Redis",
                "scenario": "Architects benchmark large `cache.r6g.8xlarge` (32 vCPU) nodes storing 200 GB of simple serialized key-value API objects under heavy parallel CPU decryption/packet parsing—avoiding complex cluster sharding overhead when scaling up bigger single nodes.",
                "question": "Which caching engine should the architects choose to maximize vertical multi-vCPU throughput with minimal clustering overhead?",
                "correct": "Deploy Amazon ElastiCache for Memcached because its multithreaded engine scales across vCPUs, whereas Redis is mostly single-threaded.",
                "distractors": [
                    ("Deploy Amazon ElastiCache for Redis because it provides Sorted Sets and Lua scripting on multi-core cache nodes.", "Redis supports Sorted Sets and Lua scripting, but its main command execution remains mostly single-threaded per shard rather than scaling across 32 vCPUs."),
                    ("Deploy Amazon ElastiCache for Redis in Cluster Mode Disabled across a single cache.r6g.8xlarge primary node.", "Cluster Mode Disabled keeps a single-shard primary that cannot saturate 32 vCPUs for command processing like multithreaded Memcached."),
                    ("Deploy Amazon DynamoDB Accelerator (DAX) as a general-purpose API object cache for relational PostgreSQL query results.", "DAX is tightly coupled to the DynamoDB API protocol and cannot serve generic key-value objects in front of PostgreSQL.")
                ],
                "why": "Because Memcached utilizes a multi-core multithreaded architecture, scaling vertically onto larger multi-vCPU cache instances scales command processing directly—whereas Redis command execution remains predominantly single-threaded per shard.",
                "summary": "Memcached leverages multithreaded execution across multiple vCPUs per node for simple, vertically and horizontally scalable key-value caching.",
                "doc": "https://docs.aws.amazon.com/AmazonElastiCache/latest/mem-ug/SelectEngine.html",
                "cheat": ["Vertical CPU scaling on single node = Memcached wins (multithreaded).", "Data types / Persistence / Multi-AZ HA = Redis wins."]
            },
            {
                "examSet": "set-4",
                "title": "Tiered Partner Rate Limiting & Response Caching with API Gateway REST API",
                "scenario": "A fintech company exposes a serverless AWS Lambda REST API to hundreds of external B2B partners. Product owners need per-partner API keys, Silver/Gold request throttling and monthly usage quotas, built-in response caching to cut Lambda invocations, and AWS WAF protection—with minimal custom code.",
                "question": "Which serverless API front end satisfies per-partner usage plans, response caching, and WAF integration natively?",
                "correct": "Expose the Lambda functions through an Amazon API Gateway REST API with Usage Plans, API Keys, stage caching, and AWS WAF.",
                "distractors": [
                    ("Deploy an Amazon API Gateway HTTP API configured with JWT authorizers and custom Lambda DynamoDB quota counters.", "HTTP APIs are cheaper and lower-latency for simple OIDC proxies, but lack built-in Usage Plans, API Keys, stage response caching, and direct AWS WAF attachment."),
                    ("Place an Application Load Balancer directly in front of the Lambda target group using custom Lua header throttling.", "ALBs do not execute native per-partner Usage Plans, monthly request quotas, or built-in API response caching."),
                    ("Front the Lambda Function URL directly with Amazon CloudFront, AWS WAF, and custom Lambda@Edge quota counters.", "Writing custom Lambda@Edge quota counters adds operational complexity and duplicates built-in API Gateway Usage Plans.")
                ],
                "why": "Unlike HTTP APIs (which omit Usage Plans, API Keys, edge stage caching, and direct WAF association), **Amazon API Gateway REST APIs** natively support API Keys + Usage Plans (per-partner throttling & monthly quotas), built-in response caching, and AWS WAF.",
                "summary": "Choose Amazon API Gateway REST API when you need Usage Plans, API Keys, built-in stage caching, or AWS WAF.",
                "doc": "https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html",
                "cheat": ["API Gateway HTTP API: Cheaper (~70%) & faster, JWT/OIDC, NO Usage Plans/API Keys/Cache/WAF.", "API Gateway REST API: Usage Plans, API Keys, Cache, WAF, Request/Response transform."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 51. Kinesis Data Streams (Enhanced Fan-Out, SubscribeToShard HTTP/2, Sharding)
    # -------------------------------------------------------------------------
    {
        "id": 51,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon Kinesis", "Streaming Data", "Real-Time Analytics"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Dedicated Per-Consumer Throughput via Kinesis Enhanced Fan-Out",
                "scenario": "A connected-vehicle platform ingests telemetry from 500,000 cars into Amazon Kinesis Data Streams. Five independent microservices read every shard simultaneously—and HTTP GET polling contention causes `ReadProvisionedThroughputExceeded` throttling and 300ms delays.",
                "question": "Which Kinesis consumer architecture stops consumer throttling and delivers sub-100ms end-to-end streaming?",
                "correct": "Configure five Enhanced Fan-Out consumers receiving dedicated 2 MB/s per-shard HTTP/2 stream pushes.",
                "distractors": [
                    ("Provision 5x more Kinesis shards while keeping standard GetRecords polling enabled.", "Even with 5x shards, 5 competing standard polling consumers still split the 2 MB/sec read pipe per shard and suffer polling propagation latency."),
                    ("Deploy an Amazon SQS standard queue directly ahead of Kinesis shards to absorb GetRecords polling traffic.", "Placing SQS in front of Kinesis breaks chronological streaming order and fails to accelerate Kinesis consumer reads."),
                    ("Route incoming telemetry into Amazon Data Firehose targeting five separate DynamoDB tables instead.", "Data Firehose buffers for at least 60 seconds and cannot push directly into DynamoDB at sub-100ms streaming latency."),
                ],
                "why": "Kinesis Enhanced Fan-Out registers each consumer independently, dedicating **2 MB/s per shard** pushed over HTTP/2 (~70 ms propagation latency) rather than forcing 5 consumers to contend over one shared 2 MB/s GetRecords pull pipe.",
                "summary": "Use Kinesis Enhanced Fan-Out whenever >=3 concurrent consumers read the same stream or latency must stay under 100ms.",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html",
                "cheat": ["Standard consumer: 2 MB/s/shard SHARED across all consumers (~200ms).", "Enhanced Fan-Out: 2 MB/s/shard DEDICATED per consumer via HTTP/2 push (~70ms)."]
            },
            {
                "examSet": "set-2",
                "title": "Eliminating Polling Loops with Kinesis SubscribeToShard API",
                "scenario": "A real-time credit card fraud engine needs streaming transactions pushed immediately from Amazon Kinesis Data Streams with ~70 ms end-to-end latency rather than polling repeatedly every 200–1,000 ms via `GetRecords`.",
                "question": "Which Kinesis API streams records via persistent HTTP/2 server push upon consumer registration?",
                "correct": "Use the Enhanced Fan-Out SubscribeToShard API over a persistent HTTP/2 stream connection.",
                "distractors": [
                    ("Run the standard GetRecords REST API in a tight multi-threaded sleep(10ms) loop from EC2 workers.", "Kinesis limits GetRecords polling to 5 transactions/sec per shard—tight 10ms loops trigger immediate ProvisionedThroughputExceeded errors."),
                    ("Use Amazon EventBridge Pipes pulling DynamoDB Streams on 60-second micro-batch windows.", "Moving through DynamoDB and 60-second EventBridge windows pushes detection far beyond sub-100ms requirements."),
                    ("Configure S3 Event Notifications streaming objects via SQS every time Amazon Data Firehose flushes.", "Data Firehose minimum buffer intervals (60s or 1 MB) introduce minute-scale batch delays unacceptable for live fraud detection.")
                ],
                "why": "Once an Enhanced Fan-Out consumer is registered via `RegisterStreamConsumer`, invoking `SubscribeToShard` opens a persistent HTTP/2 channel where Kinesis pushes new shard records within ~70 ms as they arrive.",
                "summary": "Enhanced Fan-Out replaces polling via the persistent HTTP/2 SubscribeToShard push API (~70ms latency).",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html",
                "cheat": ["SubscribeToShard (HTTP/2 server push) eliminates the 5 calls/sec GetRecords polling limit completely."]
            },
            {
                "examSet": "set-3",
                "title": "Right-Sizing Shard Capacity for Peak 20 MB/s Ingestion",
                "scenario": "A real-time clickstream ingestion stream in Provisioned mode absorbs 10 MB/s baseline writes (1,500 KB-sized records/sec) and bursts daily up to 20 MB/s peak writes (10,000 records/sec). Under Kinesis shard limits, engineers must avoid `WriteProvisionedThroughputExceeded` exceptions.",
                "question": "Which Provisioned shard count satisfies the 20 MB/s and 10,000 records/sec ingestion peak?",
                "correct": "Provision 20 or more open shards (or switch the stream to Kinesis On-Demand mode) to sustain 20 MB/s peak.",
                "distractors": [
                    ("Provision 10 open shards because every Kinesis shard ingests up to 2 MB/sec of write traffic continuously.", "2 MB/sec is the READ quota per shard; Kinesis shard WRITE limits cap strictly at 1 MB/sec (or 1,000 records/sec)."),
                    ("Provision 5 open shards with KMS server-side encryption enabled to double shard ingestion compression headroom.", "Server-side KMS encryption secures payload bytes at rest without raising the 1 MB/s / 1,000 PUTs/s shard ingestion limit."),
                    ("Enable Enhanced Fan-Out on the producer SDK so write ingestion doubles from 1 MB/s to 2 MB/s per shard.", "Enhanced Fan-Out exclusively expands consumer READ pipes (2 MB/s per consumer); producer ingestion remains strictly 1 MB/s per shard.")
                ],
                "why": "Every Kinesis Provisioned shard ingests **1 MB/sec** OR **1,000 records/sec** (whichever hits first) and reads **2 MB/sec** (`20 MB/s / 1 = 20 shards`, and `10,000 rec/s / 1,000 = 10`, so `max(20, 10) = 20 shards`), or On-Demand scales shards automatically.",
                "summary": "Each Kinesis shard ingests max 1 MB/s or 1,000 records/sec (reads 2 MB/s); size shard counts around peak `max(MB/s, rec/s/1000)` or use On-Demand.",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/building-producers.html",
                "cheat": ["Kinesis Shard Limits: WRITE = 1 MB/s or 1,000 PUT/s; READ = 2 MB/s."]
            },
            {
                "examSet": "set-4",
                "title": "Consuming Dedicated Fan-Out Shards via KCL 2.0",
                "scenario": "An engineering team adopts Kinesis Client Library (KCL) 2.0 across an Auto Scaling EC2 consumer cluster to leverage Kinesis Enhanced Fan-Out reliably while tracking shard checkpoints across worker restarts automatically.",
                "question": "How should the team configure KCL 2.0 consumers to consume Enhanced Fan-Out shards resiliently across worker restarts?",
                "correct": "Configure KCL 2.0 using HTTP/2 SubscribeToShard pushes while persisting worker lease checkpoints in Amazon DynamoDB.",
                "distractors": [
                    ("KCL 2.0 uses GetRecords polling while storing shard lease locks on Amazon EFS disks.", "KCL 2.0 defaults to Enhanced Fan-Out (HTTP/2 SubscribeToShard) and manages worker shard leases inside an auto-created DynamoDB table—never EFS."),
                    ("KCL 2.0 converts Kinesis shards automatically into SQS FIFO queues avoiding leases.", "KCL reads directly from Kinesis shards rather than converting streams silently into SQS FIFO queues."),
                    ("KCL 2.0 runs inside AWS Lambda exclusively without supporting persistent EC2 consumer container fleets.", "KCL is specifically a runtime library executed inside persistent EC2/ECS/EKS consumer worker processes (AWS Lambda polls natively without KCL).")
                ],
                "why": "KCL 2.0 automatically uses the Enhanced Fan-Out `SubscribeToShard` HTTP/2 push transport and coordinates shard worker assignments plus sequence-number checkpoints inside a dedicated Amazon DynamoDB lease table.",
                "summary": "KCL 2.0 uses HTTP/2 Enhanced Fan-Out pushes paired with an automatic DynamoDB checkpoint lease table for resilient worker fleets.",
                "doc": "https://docs.aws.amazon.com/streams/latest/dev/developing-custom-consumers-with-kcl.html",
                "cheat": ["KCL uses a DynamoDB table internally to track worker leases & shard checkpoints automatically."]
            }
        ]
    },

    # -------------------------------------------------------------------------
    # 52. Amazon Data Firehose Streaming ETL (S3 Parquet, OpenSearch, Redshift, Lambda Transform)
    # -------------------------------------------------------------------------
    {
        "id": 52,
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon Data Firehose", "Amazon S3", "Amazon Redshift"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Serverless Streaming JSON-to-Parquet Delivery via Data Firehose",
                "scenario": "A clickstream pipeline emits millions of raw JSON events hourly. Analytics needs records automatically converted into Apache Parquet columnar files partitioned cleanly by `year/month/day` in an Amazon S3 data lake—operating serverlessly with zero cluster administration.",
                "question": "Which AWS streaming delivery service performs inline Parquet conversion and dynamic partitioning?",
                "correct": "Configure Data Firehose to convert JSON to Apache Parquet with dynamic S3 partitioning.",
                "distractors": [
                    ("Deploy a 24/7 Amazon EMR Spark Streaming cluster polling SQS and writing Parquet into S3.", "Maintaining continuous EMR clusters adds heavy cluster tuning, patching, and 24/7 EC2 billing overhead."),
                    ("Create AWS Glue ETL PySpark jobs every 60 seconds converting tiny raw JSON files in S3.", "Glue jobs require provisioning DPUs taking multiple minutes startup, making 1-minute streaming cadence inefficient and costly."),
                    ("Run an AWS Lambda function on every S3 PutObject converting JSON blobs individually to Parquet.", "Generating millions of tiny 1 KB Parquet files ruins downstream Athena read performance and escalates S3 PUT fees.")
                ],
                "why": "Amazon Data Firehose buffers streaming ingestion records automatically, converts JSON to Parquet/ORC inline using Glue Data Catalog schemas, applies Dynamic Partitioning prefixes, and writes large optimized files to S3 serverlessly.",
                "summary": "Use Amazon Data Firehose for serverless near-real-time buffering, JSON-to-Parquet conversion, and dynamic S3 partitioning.",
                "doc": "https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html",
                "cheat": ["Data Firehose: Serverless streaming ETL -> S3, Redshift, OpenSearch, Splunk, HTTP endpoints.", "Native features: JSON -> Parquet/ORC conversion, Gzip/Snappy compression, Dynamic Partitioning."]
            },
            {
                "examSet": "set-2",
                "title": "Streaming Real-Time Security Telemetry into Amazon OpenSearch",
                "scenario": "A cybersecurity pipeline collects continuous application access logs and VPC Flow Logs for near-real-time SOC dashboarding and full-text Kibana/OpenSearch searches without maintaining custom Logstash fleet pipelines.",
                "question": "Which managed AWS service buffers and delivers streaming logs natively into Amazon OpenSearch Service?",
                "correct": "Configure a Data Firehose delivery stream targeting Amazon OpenSearch with S3 error backups.",
                "distractors": [
                    ("Configure an Amazon EventBridge Bus with S3 Event Notifications to forward raw log streams into OpenSearch indexes.", "EventBridge rules lack native high-throughput OpenSearch bulk index buffering and automated S3 failed-record backup like Data Firehose."),
                    ("Publish every raw log event to Amazon SQS FIFO queues polled continuously by OpenSearch.", "OpenSearch Service domains do not natively poll SQS FIFO queues directly without deploying external workers or Firehose."),
                    ("Deploy AWS DataSync agents on application servers to copy local rotating log files straight into OpenSearch Service indexes.", "AWS DataSync transfers files to S3, EFS, and FSx; it does not index streaming JSON documents into OpenSearch Service.")
                ],
                "why": "Amazon Data Firehose delivers streaming logs directly into Amazon OpenSearch Service (with automated index rotation, buffering size/time tuning, and automatic S3 backup of failed/all records) codelessly.",
                "summary": "Deliver logs into Amazon OpenSearch Service effortlessly using Amazon Data Firehose with automated S3 backup options.",
                "doc": "https://docs.aws.amazon.com/firehose/latest/dev/create-destination.html",
                "cheat": ["Data Firehose primary destinations: Amazon S3, Amazon Redshift, Amazon OpenSearch Service, Snowflake/Splunk/Datadog/HTTP."]
            },
            {
                "examSet": "set-3",
                "title": "Staging Mechanism Behind Firehose-to-Redshift Ingestion",
                "scenario": "A BI team streams clickstream payloads into an Amazon Data Firehose stream targeting an Amazon Redshift cluster. Security auditors ask how Firehose loads records into Redshift cleanly across private VPCs without starving Redshift OLTP slots.",
                "question": "How does Amazon Data Firehose load buffered streaming data into Amazon Redshift efficiently without starving OLTP slots?",
                "correct": "Firehose buffers records, stages compressed batches in Amazon S3, and executes a bulk Redshift COPY command.",
                "distractors": [
                    ("Firehose runs thousands of individual row-by-row SQL INSERT calls directly against Redshift leaders.", "Individual row-by-row SQL INSERT statements quickly overwhelm Redshift's leader node, stalling analytical queries."),
                    ("Firehose opens an AWS DMS CDC link replicating DynamoDB shard tables silently into Redshift RA3.", "Firehose uses intermediate Amazon S3 batch staging plus `COPY`, rather than running AWS DMS Change Data Capture."),
                    ("Firehose streams individual uncompressed JSON payloads directly into Redshift Managed Storage via AWS PrivateLink.", "Firehose always stages buffered batches into an intermediate S3 bucket and triggers a Redshift `COPY` rather than bypassing S3.")
                ],
                "why": "Amazon Data Firehose buffers incoming data first, flushes batch files into your designated staging S3 bucket, and then automatically executes a parallel bulk `Redshift COPY` command—the highest-throughput way to load Redshift.",
                "summary": "Amazon Data Firehose delivers into Redshift by staging buffered batches inside Amazon S3 first and issuing a bulk `COPY` command.",
                "doc": "https://docs.aws.amazon.com/firehose/latest/dev/create-destination.html#create-destination-redshift",
                "cheat": ["Firehose -> Redshift flow: Ingest -> Buffer -> Intermediate S3 Bucket -> Redshift COPY command!"]
            },
            {
                "examSet": "set-4",
                "title": "In-Flight Enrichment & PII Masking in Firehose Delivery",
                "scenario": "A fintech streaming pipeline sends payment telemetry into an S3 data lake via Amazon Data Firehose. Security regulations require masking customer account fields and appending branch location attributes *before* files land inside S3.",
                "question": "Which Firehose capability executes in-line record enrichment and masking prior to S3 persistence?",
                "correct": "Attach Firehose Data Transformation using an AWS Lambda function to mask sensitive PII inline.",
                "distractors": [
                    ("Enable AWS Macie jobs on S3 to redact files after Firehose writes raw plaintext.", "Amazon Macie flags PII presence post-write rather than redacting JSON records inline; storing plaintext first already violates rules."),
                    ("Deploy an Amazon ElastiCache Redis cluster inline inside Firehose buffers to run masking triggers.", "Firehose does not execute custom database triggers inside ElastiCache; native inline transforms use attached AWS Lambda blueprints."),
                    ("Configure AWS Config remediation scripts via EventBridge whenever S3 PutObject receives unmasked logs.", "Reactive EventBridge remediation lets raw unmasked PII sit briefly inside S3 rather than scrubbing records in flight.")
                ],
                "why": "Amazon Data Firehose Data Transformation passes buffered record batches synchronously through your AWS Lambda transformation function—masking sensitive attributes or enriching lookups inline before converting to Parquet/storing in S3.",
                "summary": "Enable Data Transformation with an AWS Lambda function inside Data Firehose to mask PII or enrich records in-flight prior to storage.",
                "doc": "https://docs.aws.amazon.com/firehose/latest/dev/data-transformation.html",
                "cheat": ["Firehose inline Lambda Transform: Executes before Parquet conversion and S3 write (keep Lambda fast + <= 6 MB response batch!)."]
            }
        ]
    }
]

print(f"Domain 3 catalog loaded with {len(domain3_topics)} SC topics.")
