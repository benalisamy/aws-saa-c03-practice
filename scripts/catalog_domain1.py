# scripts/catalog_domain1.py
# Domain 1: Design Secure Architectures (18 Single-Choice Topics x 4 Sets = 72 SC + 8 MC = 80 Questions)
# SAA-C03 Domain 1 represents ~30% of the exam (20 of 65 questions per set = 30.8%).
# Notice: Topics 2 and 14 are implemented as Multi-Choice questions in multichoice_catalog.py.

domain1_topics = [
    {
        "id": 1,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon S3", "AWS KMS", "IAM"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "S3 SSE-KMS Key ARN Enforcement at Upload",
                "scenario": "A healthtech company stores electronic health records (EHR) in an Amazon S3 bucket. Compliance mandates that every uploaded object must be encrypted using a specific AWS KMS customer managed key (CMK). Any PutObject request that uses SSE-S3 or a different KMS key must be rejected immediately.",
                "question": "Which bucket configuration enforces this encryption rule with the least operational overhead?",
                "correct": "Configure an S3 bucket policy denying s3:PutObject unless s3:x-amz-server-side-encryption-aws-kms-key-id equals the approved KMS Key ARN.",
                "distractors": [
                    ("Turn on S3 Default Encryption using SSE-S3 and activate S3 Block Public Access across all member accounts in AWS Organizations.", "SSE-S3 relies on Amazon S3-managed keys rather than your designated KMS customer managed key ARN."),
                    ("Run an AWS Config rule every 15 minutes invoking AWS Lambda to re-encrypt unencrypted bucket objects with the approved KMS key.", "AWS Config acts reactively after unencrypted uploads succeed rather than blocking non-compliant PutObject calls inline."),
                    ("Configure IAM users s3:PutObject permissions conditional on matching kms:KeyArn inside their attached inline identity policies.", "Identity-based policies fail to govern external IAM principals, federated sessions, or new roles added later.")
                ],
                "why": "Using an explicit Deny statement in the S3 bucket policy with the s3:x-amz-server-side-encryption-aws-kms-key-id condition rejects every non-compliant PutObject request at upload time.",
                "summary": "S3 bucket policies can enforce a exact KMS customer managed key ARN inline via s3:x-amz-server-side-encryption-aws-kms-key-id.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html",
                "cheat": ["Enforce specific CMK: evaluate s3:x-amz-server-side-encryption-aws-kms-key-id in an explicit Deny.", "Bucket policy conditions apply uniformly across all uploaders.", "Bucket default encryption alone only sets a fallback when headers omit encryption."]
            },
            {
                "examSet": "set-2",
                "title": "Requiring SSE-KMS on Partner S3 Uploads",
                "scenario": "A media studio receives raw 8K video uploads from third-party partners into a shared Amazon S3 intake bucket. Security governance requires partners to specify AWS KMS encryption on every upload header and reject unencrypted or SSE-S3 uploads synchronously.",
                "question": "Which S3 bucket policy statement enforces SSE-KMS encryption for all partner uploads?",
                "correct": "Configure a bucket policy Deny rule on s3:PutObject whenever the s3:x-amz-server-side-encryption key does not match aws:kms.",
                "distractors": [
                    ("Configure S3 bucket default encryption to SSE-KMS so Amazon S3 silently converts unencrypted partner PUT requests upon receipt.", "Default bucket encryption allows uploads omitting encryption headers to succeed rather than rejecting non-compliant PUT calls."),
                    ("Configure an Amazon EventBridge rule on CloudTrail PutObject events to delete non-compliant partner uploads.", "Post-upload deletion via EventBridge introduces exposure windows where plaintext objects temporarily exist in S3."),
                    ("Attach an S3 Object Lock Compliance retention policy of 30 days to prevent partners from uploading plaintext video assets.", "S3 Object Lock enforces write-once-read-many immutability against deletion; it does not validate upload encryption headers.")
                ],
                "why": "Evaluating s3:x-amz-server-side-encryption != aws:kms in an explicit Deny bucket policy blocks every upload request that omits SSE-KMS or attempts SSE-S3.",
                "summary": "S3 bucket policies evaluating s3:x-amz-server-side-encryption reject uploads that fail to specify aws:kms.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html",
                "cheat": ["s3:x-amz-server-side-encryption: Checks whether the header specifies 'aws:kms' or 'AES256'.", "Explicit Deny always overrides Allow statements across partner accounts."]
            },
            {
                "examSet": "set-3",
                "title": "Restricting S3 Object Decryption via KMS Key Policy",
                "scenario": "A global retailer stores employee payroll files in Amazon S3 encrypted with an AWS KMS customer managed key. Storage administrators hold s3:* permissions in their IAM policies for bucket management, yet compliance mandates that only the Payroll Processing IAM role may decrypt plaintext payroll data.",
                "question": "How should the solutions architect restrict object decryption strictly to the Payroll Processing role?",
                "correct": "Update the KMS key policy to grant kms:Decrypt solely to the Payroll Processing IAM role while omitting storage administrators.",
                "distractors": [
                    ("Switch the bucket encryption to SSE-S3 so storage administrators lose direct visibility into payroll key management permissions.", "With SSE-S3, anyone granted s3:GetObject via s3:* can automatically decrypt and read objects without a separate KMS permission check."),
                    ("Apply S3 Block Public Access on the bucket and modify the storage administrator group to remove s3:ListBucket permissions.", "Removing s3:ListBucket does not block s3:GetObject on known keys, and administrators still retain s3:* wildcard access."),
                    ("Configure an S3 bucket policy denying s3:GetObject to storage administrators while leaving SSE-S3 encryption enabled on the bucket.", "An explicit bucket policy Deny against administrators can be removed by admins holding s3:PutBucketPolicy unless KMS key policy separation is enforced."),
                ],
                "why": "Decrypting SSE-KMS objects requires both S3 object permissions and kms:Decrypt permission on the KMS key. Omitting storage administrators from the KMS key policy stops them from reading plaintext even with s3:*.",
                "summary": "SSE-KMS separates storage administration from data decryption by requiring explicit kms:Decrypt authorization on the KMS key policy.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html",
                "cheat": ["SSE-KMS enforces dual control: S3 read permission + kms:Decrypt authorization.", "SSE-S3 checks only S3 permissions, letting any s3:* admin read sensitive files."]
            },
            {
                "examSet": "set-4",
                "title": "Multi-Region KMS Key Decryption for Replicated S3 Data",
                "scenario": "A fintech platform operates active-active across us-east-1 and eu-west-1. Transaction files encrypted with SSE-KMS in us-east-1 are replicated to S3 in eu-west-1. European services need to decrypt replicated files locally in eu-west-1 using the same Key ID with minimal cross-region latency.",
                "question": "Which AWS KMS key architecture satisfies these cross-region latency and operational criteria?",
                "correct": "Provision an AWS KMS multi-Region primary key in us-east-1 and create a matching multi-Region replica key inside eu-west-1.",
                "distractors": [
                    ("Configure European compute roles cross-region kms:Decrypt permissions targeting the single-Region KMS key located in us-east-1.", "Calling a single-Region KMS key in us-east-1 from Europe adds cross-Atlantic latency and fails if us-east-1 experiences a regional disruption."),
                    ("Create two unrelated single-Region KMS keys in us-east-1 and eu-west-1 and configure application logic to attempt both keys per read.", "Two independent keys possess distinct key material and ARNs, forcing replication re-encryption and adding complex client-side key lookup logic."),
                    ("Migrate transaction objects from SSE-KMS to AWS-managed aws/s3 keys so replication transparently shares identical key material worldwide.", "AWS-managed aws/s3 keys are still single-Region keys isolated per Region and provide no multi-Region key policy customization.")
                ],
                "why": "AWS KMS multi-Region keys share identical Key IDs and cryptographic key material across Regions, allowing eu-west-1 applications to decrypt data encrypted in us-east-1 locally without cross-region API calls or re-encryption.",
                "summary": "AWS KMS multi-Region primary and replica keys share the same Key ID and key material for low-latency local decryption across Regions.",
                "doc": "https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html",
                "cheat": ["Multi-Region keys share the same key ID (mrk-...) and identical underlying key material.", "Ideal for active-active S3 replication, client-side encryption, and regional DR."]
            }
        ]
    },
    {
        "id": 3,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon S3", "S3 Object Lock", "AWS KMS"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "S3 Object Lock Compliance Mode for SEC Rule 17a-4",
                "scenario": "A brokerage firm must retain electronic trade audit logs in Amazon S3 for 7 years under SEC Rule 17a-4 and FINRA mandates. Once written, audit objects must remain unalterable and undeletable by any principal\u2014including the AWS account root user\u2014until expiration.",
                "question": "Which Amazon S3 configuration satisfies this strict non-erasable WORM requirement?",
                "correct": "Configure S3 Object Lock on the versioning-enabled bucket using Compliance mode with a 7-year default retention period.",
                "distractors": [
                    ("Enable S3 Object Lock in Governance mode with a 7-year default retention duration and block all public bucket policies.", "Governance mode allows privileged IAM roles holding s3:BypassGovernanceRetention to shorten retention or delete protected versions."),
                    ("Turn on S3 Versioning and attach a bucket policy denying s3:DeleteObjectVersion to every IAM role in the account.", "Administrative roles or the AWS account root user can delete or rewrite bucket policies to remove deletion protections."),
                    ("Configure S3 Versioning with MFA Delete using a hardware MFA device locked in a corporate physical safe.", "Root credentials can disable MFA Delete or use the MFA device to bypass version protection; SEC 17a-4 Compliance requires S3 Object Lock Compliance mode.")
                ],
                "why": "S3 Object Lock in Compliance mode enforces strict Write Once, Read Many (WORM) storage where no user, including the AWS account root user, can overwrite or delete protected versions before retention expires.",
                "summary": "S3 Object Lock in Compliance mode prevents deletion or retention reduction by every user, including root, meeting SEC Rule 17a-4.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-overview.html",
                "cheat": ["Compliance Mode: Cannot be deleted or shortened by ANYONE (even root).", "Requires S3 Versioning on the bucket.", "Evaluated strictly per object version."]
            },
            {
                "examSet": "set-2",
                "title": "S3 Object Lock Legal Hold for Litigation Preservation",
                "scenario": "A corporation's legal team receives a litigation preservation notice covering thousands of documents stored in an S3 Object Lock-enabled bucket. The court hold has no predetermined end date, and protected files must stay immune to existing S3 Lifecycle expiration rules.",
                "question": "Which preservation mechanism protects the relevant documents indefinitely until litigation ends?",
                "correct": "Place an S3 Object Lock Legal Hold on each relevant object version until legal counsel explicitly lifts the hold.",
                "distractors": [
                    ("Apply a 10-year Governance mode retention date via S3 batch operations across all litigation document prefixes across all corporate accounts.", "A fixed retention date requires guessing case duration and allows authorized principals with bypass permissions to delete evidence prematurely."),
                    ("Disable existing S3 Lifecycle rules bucket-wide so no automated expiration processes run on any object versions.", "Suspending lifecycle rules removes cost optimization across unrelated prefixes and fails to prevent manual API deletion of evidence."),
                    ("Tag all relevant documents with LegalHold=true and attach an S3 bucket policy denying s3:DeleteObject on tagged files.", "Administrators can alter object tags or bucket policies unless native S3 Object Lock Legal Hold blocks deletion independently.")
                ],
                "why": "An S3 Object Lock Legal Hold imposes WORM protection on an object version with no fixed expiration date, blocking overwrite or deletion until an authorized user holding s3:PutObjectLegalHold explicitly clears it.",
                "summary": "S3 Object Lock Legal Hold freezes object versions indefinitely without an expiration date until explicitly removed.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-overview.html",
                "cheat": ["Legal Hold has NO expiration timestamp (independent of Retention Period).", "Managed via s3:PutObjectLegalHold permission.", "Overrides Lifecycle expiration actions while held."]
            },
            {
                "examSet": "set-3",
                "title": "S3 Object Lock Governance Mode with Privileged Bypass",
                "scenario": "An enterprise wants to safeguard confidential HR policy files in Amazon S3 from accidental deletion during standard operations. However, designated senior compliance officers must retain authority to shorten retention dates or purge obsolete documents after executive review.",
                "question": "Which S3 Object Lock configuration delivers both accidental deletion safety and authorized override control?",
                "correct": "Configure S3 Object Lock in Governance mode and grant s3:BypassGovernanceRetention solely to senior compliance roles.",
                "distractors": [
                    ("Enable S3 Object Lock in Compliance mode and grant s3:BypassGovernanceRetention exclusively to senior compliance officers.", "Compliance mode cannot be bypassed by any IAM user, role, or root user\u2014even with s3:BypassGovernanceRetention granted."),
                    ("Turn on S3 Replication Time Control to copy HR documents to a secondary bucket managed solely by compliance officers.", "S3 Replication guarantees rapid cross-region copying within 15 minutes; it does not enforce accidental deletion locks on active objects."),
                    ("Apply an S3 Access Point policy permitting only senior compliance officers to call GetObject and PutObject on HR keys.", "Access Point policies limit permissions on that endpoint only; users holding direct bucket access can still delete objects.")
                ],
                "why": "Governance mode protects objects against overwrite and deletion for ordinary principals while allowing users holding the s3:BypassGovernanceRetention permission and explicit x-amz-bypass-governance-retention header to override retention.",
                "summary": "Governance mode provides deletion protection with controlled override capability for principals granted s3:BypassGovernanceRetention.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-overview.html",
                "cheat": ["Governance Mode: Blocks standard deletes; allows bypass with s3:BypassGovernanceRetention.", "Useful for testing WORM policies or allowing authorized executive purges."]
            },
            {
                "examSet": "set-4",
                "title": "Combining S3 Object Lock Default Retention and Legal Hold",
                "scenario": "A government archive stores national census PDFs in an Amazon S3 bucket protected by a 10-year Object Lock Governance default retention period. During an active congressional inquiry, select census files must remain immune even to privileged users holding s3:BypassGovernanceRetention permissions without altering the bucket's default retention policy.",
                "question": "Which S3 Object Lock control blocks even privileged Governance bypass deletions on selected records with minimal operational effort?",
                "correct": "Place an S3 Object Lock Legal Hold on the selected census object versions.",
                "distractors": [
                    ("Switch the entire bucket default retention mode immediately from Governance mode to S3 Object Lock Compliance mode.", "Changing the bucket default retention affects future uploads only and does not upgrade existing object versions or lift on inquiry close."),
                    ("Attach an IAM Permissions Boundary removing s3:DeleteObject from every administrator role across the AWS Organization.", "Modifying organization-wide Permissions Boundaries is broad, blocks routine non-protected bucket cleanup, and is reversible by security admins."),
                    ("Transition the selected census objects immediately to S3 Glacier Deep Archive using S3 Lifecycle rules.", "Transitioning storage classes lowers monthly GB cost, but Lifecycle transitions do not block authorized admins from deleting objects.")
                ],
                "why": "An S3 Object Lock Legal Hold operates independently of Retention Period and Mode (Governance or Compliance): while active on an object version, no principal—including admins with `s3:BypassGovernanceRetention`—can overwrite or delete that version until `s3:PutObjectLegalHold` removes the hold.",
                "summary": "S3 Object Lock Legal Hold overrides Governance bypass privileges on specific object versions independently of retention dates.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-overview.html",
                "cheat": ["Legal Hold blocks deletion even under Governance mode with `s3:BypassGovernanceRetention`.", "Independent of Retention Period; cleared via `s3:PutObjectLegalHold`."]
            }
        ]
    },
    {
        "id": 4,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon S3", "AWS KMS", "S3 Replication"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "S3 Cross-Region Replication with SSE-KMS CMK Encryption",
                "scenario": "A financial firm stores sensitive reports in an S3 bucket in us-east-1 encrypted with a KMS customer managed key (CMK). After configuring S3 Cross-Region Replication (CRR) to us-west-2 for disaster recovery, all newly uploaded SSE-KMS objects fail to replicate.",
                "question": "Which replication configuration resolves this failure while preserving CMK encryption and least privilege?",
                "correct": "Enable KMS object replication, set a us-west-2 KMS key in the rule, and grant the role kms:Decrypt and kms:Encrypt on the respective keys.",
                "distractors": [
                    ("Switch source bucket default encryption from SSE-KMS to SSE-S3 and re-upload files so Amazon S3 replicates objects automatically across member accounts.", "Dropping KMS customer managed keys breaks security requirements mandates around key custody and annual rotation auditing."),
                    ("Update the existing single-Region CMK in us-east-1 to Global mode and configure the replication role to call kms:ReEncrypt globally.", "Existing single-Region KMS keys cannot be converted in place to multi-Region keys, and S3 CRR still needs explicit replica key mapping."),
                    ("Configure the destination account root user s3:ReplicateObject permission via the destination bucket policy to authorize KMS decryption.", "Granting root bucket access violates least privilege and fails because the S3 replication IAM role itself requires source kms:Decrypt and destination kms:Encrypt.")
                ],
                "why": "S3 Replication skips KMS-encrypted objects by default. You must opt into KMS replication in the rule, designate a destination KMS key in us-west-2, and grant the S3 replication role kms:Decrypt on the source key and kms:Encrypt on the target key.",
                "summary": "S3 CRR skips KMS objects unless enabled in the rule with explicit source kms:Decrypt and destination kms:Encrypt IAM permissions.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-config-for-kms-objects.html",
                "cheat": ["CRR skips SSE-KMS objects by default.", "Replication role needs kms:Decrypt (source key) and kms:Encrypt (target key).", "Versioning must be enabled on both source and destination buckets."]
            },
            {
                "examSet": "set-2",
                "title": "S3 Replication Time Control (S3 RTC) for Strict SLAs",
                "scenario": "A healthcare provider replicates patient imaging metadata between S3 buckets in us-east-1 and us-west-2. Regulatory rules require predictable replication speed delivering almost all new uploads within 15 minutes, accompanied by real-time Amazon CloudWatch metrics monitoring replication lag.",
                "question": "Which Amazon S3 replication feature fulfills this predictable SLA and observability requirement?",
                "correct": "Configure S3 Replication Time Control (S3 RTC) inside the CRR rule and monitor pending byte and operation latency metrics in CloudWatch.",
                "distractors": [
                    ("Turn on S3 Transfer Acceleration on the source bucket and configure AWS CloudTrail data event alarms for cross-region transfers.", "S3 Transfer Acceleration speeds client uploads to edge locations via CloudFront; it has no effect on background bucket-to-bucket CRR speed."),
                    ("Update the source bucket PUT concurrency quota and subscribe Amazon SQS queues to s3:Replication:OperationCompleted events.", "Replication completion events track individual statuses after the fact without offering predictable 15-minute replication SLA guarantees or pending lag metrics."),
                    ("Deploy AWS DataSync tasks running every 15 minutes between the two regional S3 buckets using EC2 intermediary worker agents.", "Running scheduled DataSync scans incurs extra task charges and operational orchestration when native S3 RTC is built directly into CRR.")
                ],
                "why": "S3 Replication Time Control (S3 RTC) replicates most objects in seconds and 99.99% within 15 minutes (backed by an SLA covering 99.9% within 15 minutes), automatically publishing replication latency metrics to CloudWatch.",
                "summary": "S3 Replication Time Control (S3 RTC) ensures predictable replication within 15 minutes (99.99% target / 99.9% SLA) with CloudWatch metrics.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html",
                "cheat": ["S3 RTC: Replicates 99.99% of objects within 15 minutes (backed by 99.9% SLA).", "Automatically enables S3 Replication Metrics (OperationsPendingReplication, ReplicationLatency)."]
            },
            {
                "examSet": "set-3",
                "title": "Cross-Account S3 Replication with Replica Ownership Override",
                "scenario": "Account A replicates daily financial settlement logs into an audit archive S3 bucket owned by Account B. Auditors in Account B require full ownership of every replicated object so Account A cannot retain object ACL rights or restrict Account B access.",
                "question": "Which cross-account replication setting transfers object ownership automatically to Account B?",
                "correct": "Configure destination ownership override in Account A's replication rule to transfer replica ownership to Account B's bucket owner.",
                "distractors": [
                    ("Grant Account B the IAM pass-role permission on Account A's replication service role so Account B can assume ownership manually.", "Passing Account A's role does not alter S3's default behavior where cross-account replicated objects remain owned by the source account."),
                    ("Configure an S3 Lifecycle rule on the destination bucket to transition replicated logs to Glacier Instant Retrieval after 1 day.", "Lifecycle storage class transitions adjust billing tiers and do not change underlying canonical AWS account ownership of objects."),
                    ("Attach an S3 bucket policy in Account B granting s3:PutObjectAcl to Account A with an explicit Allow on public-read ACLs.", "Per-object ACL grants leave original ownership with Account A unless replica ownership override (or Bucket Owner Enforced Object Ownership) is configured.")
                ],
                "why": "By default, cross-account replicated objects remain owned by the source account. Enabling Ownership Override (`Account B`) in the replication configuration makes Account B the exclusive owner of all replicated objects.",
                "summary": "S3 replication Ownership Override transfers cross-account replica ownership to the destination bucket owner.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-change-owner.html",
                "cheat": ["Cross-account replication keeps source account ownership by default.", "Enable Ownership Override (or Bucket Owner Enforced S3 Object Ownership) to give target account ownership."]
            },
            {
                "examSet": "set-4",
                "title": "S3 Same-Region Replication (SRR) Across Accounts",
                "scenario": "A fintech team maintains production S3 logs in us-east-1 and must continuously mirror newly uploaded logs to an analytics S3 bucket inside a separate AWS account in the same us-east-1 Region. All compliance metadata and storage tiers can be remapped during copying without writing ETL jobs.",
                "question": "Which replication approach fulfills this intra-region cross-account copy requirement with minimal effort?",
                "correct": "Set S3 Same-Region Replication (SRR) with a cross-account IAM role and target storage mapping.",
                "distractors": [
                    ("Deploy AWS Glue daily batch jobs triggered by EventBridge to scan both accounts and copy new objects via Python Boto3 scripts.", "Batch Glue jobs introduce multi-hour synchronization lag and compute costs compared to real-time asynchronous S3 Same-Region Replication."),
                    ("Configure S3 Cross-Region Replication (CRR) targeting a newly created analytics bucket provisioned inside eu-west-1.", "Replicating to eu-west-1 violates data residency within us-east-1 and incurs unnecessary cross-region replication data transfer fees."),
                    ("Run an Amazon EMR cluster reading S3 Access Logs and issuing cross-account s3:CopyObject requests continuously.", "Maintaining a persistent EMR cluster for simple bucket mirroring adds significant operational overhead and cost.")
                ],
                "why": "S3 Same-Region Replication (SRR) automatically replicates live objects across buckets\u2014even across different AWS accounts\u2014within the same AWS Region while optionally changing ownership or destination storage classes.",
                "summary": "S3 Same-Region Replication (SRR) asynchronously copies objects between buckets (and accounts) in the same AWS Region.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html",
                "cheat": ["SRR: Replicates between buckets in the SAME Region (ideal for log aggregation or live dev/prod sync across accounts).", "Both SRR and CRR support cross-account targets and storage class changes."]
            }
        ]
    },
    {
        "id": 5,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon S3", "Amazon VPC", "VPC Endpoints", "AWS Verified Access"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Restricting S3 Bucket Access to a Corporate VPC",
                "scenario": "An enterprise stores proprietary engineering blueprints in an Amazon S3 bucket. The CISO mandates that API requests to the bucket may only originate from compute instances inside corporate VPC (ID vpc-12345678), blocking any internet or external VPC access regardless of valid IAM credentials.",
                "question": "Which policy enforces this strict VPC boundary at the bucket perimeter?",
                "correct": "Configure an S3 bucket policy with an explicit Deny on s3:* actions whenever aws:SourceVpc does not equal vpc-12345678.",
                "distractors": [
                    ("Attach an EC2 security group directly onto the S3 bucket allowing HTTPS port 443 solely from private VPC subnet CIDR ranges.", "Security Groups cannot attach to regional S3 buckets; bucket network boundaries are enforced using bucket policies with VPC condition keys."),
                    ("Deploy an AWS WAF Web ACL associated with the S3 bucket restricting HTTP access to corporate VPC NAT Gateway IPs.", "AWS WAF cannot associate directly with S3 buckets, and blocking NAT Gateway public IPs still fails if traffic routes privately via Gateway Endpoints."),
                    ("Remove public Internet Gateways from every VPC and restrict EC2 IAM instance profiles to read-only S3 bucket permissions.", "Read-only IAM policies inside EC2 still permit leaked credentials to download blueprints from arbitrary external internet locations.")
                ],
                "why": "When EC2 instances reach S3 through a Gateway VPC Endpoint, S3 evaluates the caller's VPC ID. An explicit Deny bucket policy evaluating aws:SourceVpc != vpc-12345678 blocks all requests outside that VPC\u2014even from holders of admin keys.",
                "summary": "An S3 bucket policy checking aws:SourceVpc in a Deny statement enforces strict VPC-only bucket access.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html",
                "cheat": ["aws:SourceVpc: Requires requests to originate via a Gateway Endpoint in that VPC.", "Be cautious with Deny policies so AWS console access / CloudFormation aren't locked out unintentionally."]
            },
            {
                "examSet": "set-2",
                "title": "Enforcing S3 Access via a Specific Gateway VPC Endpoint",
                "scenario": "A security audit requires a sensitive finance S3 bucket to accept requests only if routed through an approved S3 Gateway VPC Endpoint (vpce-98765432). Requests arriving from any other VPC endpoint or public internet path must be rejected immediately.",
                "question": "Which bucket policy condition meets this specific endpoint enforcement requirement?",
                "correct": "Attach an S3 bucket policy denying all s3:* operations when the aws:SourceVpce condition does not match vpce-98765432.",
                "distractors": [
                    ("Attach an S3 bucket policy denying all actions when aws:SourceVpc equals the VPC ID without naming any endpoint.", "Checking aws:SourceVpc permits access from any endpoint inside the VPC, whereas aws:SourceVpce pins access to one exact endpoint ID."),
                    ("Configure a Network ACL rule on private subnets denying outbound port 443 to all regional IP prefixes outside vpce-98765432.", "Network ACLs filter subnet IP/ports and cannot prevent authorized internet callers outside the VPC from accessing the S3 bucket directly."),
                    ("Replace the Gateway VPC Endpoint with a custom Amazon Route 53 private hosted zone pointing s3.amazonaws.com to localhost.", "Overriding regional S3 service DNS breaks AWS SDK calls and fails to enforce bucket-side authorization rules.")
                ],
                "why": "Evaluating aws:SourceVpce in an explicit Deny bucket policy locks down access specifically to traffic traversing vpce-98765432 (note: exclude s3:* or include aws:PrincipalIsAWSService if console/AWS services need exceptions).",
                "summary": "The aws:SourceVpce condition key restricts S3 bucket requests to traffic traversing a single designated VPC endpoint ID.",
                "doc": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html",
                "cheat": ["aws:SourceVpce matches exact VPC Endpoint ID (vpce-...).", "aws:SourceVpc matches VPC ID (vpc-...).", "Does not rely on private IP addresses (which can overlap across VPCs)."]
            },
            {
                "examSet": "set-3",
                "title": "Preventing Data Exfiltration via VPC Endpoint Policies",
                "scenario": "A quantitative trading firm allows research EC2 instances in private subnets (with zero Internet Gateway route) to read market feeds from a Gateway VPC Endpoint. Security must prevent insiders from exfiltrating proprietary code by uploading to personal external S3 buckets via that same endpoint.",
                "question": "Which control stops researchers from writing to external S3 buckets without disrupting company bucket access?",
                "correct": "Attach a VPC Endpoint Policy on the S3 Gateway VPC Endpoint permitting access strictly to corporate AWS Organization bucket ARNs.",
                "distractors": [
                    ("Configure an outbound Security Group rule allowing HTTPS traffic solely to the S3 managed prefix list CIDR blocks.", "Prefix list IPs cover all S3 buckets in the Region, meaning researchers could still upload data to external third-party buckets."),
                    ("Enable Amazon S3 Block Public Access on every S3 bucket owned by the firm's corporate AWS Organization to satisfy corporate security standards.", "Block Public Access restricts external public reads on corporate buckets; it cannot stop EC2 instances from uploading data to an attacker's personal bucket."),
                    ("Deploy an S3 bucket policy denying s3:PutObject unless the aws:SourceOrgID condition matches the corporate Organization ID.", "Checking aws:SourceOrgID on corporate buckets still permits researchers inside your org to issue PutObject calls toward external personal S3 buckets.")
                ],
                "why": "Attaching a restrictive VPC Endpoint Policy to the Gateway Endpoint constrains which S3 bucket ARNs (or aws:ResourceOrgID principals) can be accessed through that VPC, preventing uploads to unauthorized external buckets.",
                "summary": "VPC Endpoint Policies restrict which destination S3 buckets or AWS Organizations accounts principals in a VPC can access.",
                "doc": "https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html",
                "cheat": ["VPC Endpoint Policy = resource-based IAM policy attached to the VPC endpoint itself.", "Use aws:ResourceOrgID or specific bucket ARNs inside the endpoint policy to prevent S3 exfiltration."]
            },
            {
                "examSet": "set-4",
                "title": "Zero-Trust VPN-Less Corporate App Access via AWS Verified Access",
                "scenario": "A distributed enterprise wants remote engineers to access internal HR and billing HTTPS web applications hosted behind private ALBs without managing client VPN software or bastion hosts. Every HTTP request must be evaluated continuously against AWS IAM Identity Center identity claims and corporate CrowdStrike device-posture trust signals.",
                "question": "Which zero-trust AWS networking service provides VPN-less per-request application access with the least operational overhead?",
                "correct": "Deploy AWS Verified Access endpoints mapped to the private ALBs with IAM Identity Center and device-trust policies.",
                "distractors": [
                    ("Deploy AWS Client VPN endpoints in public subnets with mutual TLS certificates and route all corporate HTTP requests through split tunnels.", "Client VPN requires installing and maintaining VPN client software, distributing certificates, and grants network-level tunnel access rather than per-request app policy evaluation."),
                    ("Configure an Amazon S3 Gateway VPC Endpoint alongside VPC Peering linking employee home ISP networks directly to private ALBs.", "Gateway VPC Endpoints work only for S3 and DynamoDB inside a VPC and cannot peer with external employee ISP networks."),
                    ("Provision an Auto Scaling fleet of EC2 SSH bastion hosts in public subnets running SOCKS5 proxies authenticated via local Linux PAM.", "Maintaining bastion hosts and SOCKS5 proxies creates manual OS patching overhead and lacks native per-HTTP-request device-posture evaluation.")
                ],
                "why": "AWS Verified Access implements AWS Zero Trust principles to grant VPN-less browser access to private corporate applications (ALBs, NLBs, ENIs), evaluating every request in real time against IAM Identity Center user claims and integrated device-trust providers.",
                "summary": "Use AWS Verified Access for VPN-less, zero-trust per-request access to private web apps evaluated against identity and device posture.",
                "doc": "https://docs.aws.amazon.com/verified-access/latest/ug/what-is-verified-access.html",
                "cheat": ["AWS Verified Access = Zero-Trust VPN-less corporate HTTP app access (evaluates User Identity + Device Posture per request)."]
            }
        ]
    },
    {
        "id": 6,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon CloudFront", "Amazon S3", "AWS KMS"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Preventing Direct S3 Access with CloudFront OAC",
                "scenario": "A media company serves video assets through Amazon CloudFront backed by an S3 origin. Security testing reveals viewers can discover the underlying S3 URL and download content directly, bypassing CloudFront geographic controls and AWS WAF rules.",
                "question": "Which configuration ensures users can access S3 objects solely through the CloudFront distribution?",
                "correct": "Configure CloudFront Origin Access Control (OAC) and update the S3 bucket policy to permit reads solely from the CloudFront service principal.",
                "distractors": [
                    ("Enable Amazon S3 Block Public Access and delete every public DNS CNAME record pointing toward the CloudFront edge distribution.", "Deleting DNS records breaks end-user access to CloudFront itself while failing to authenticate CloudFront origin requests cryptographically."),
                    ("Attach an S3 bucket policy permitting anonymous s3:GetObject requests from all viewers when requests contain a custom HTTP Referer header.", "Custom Referer headers are easily forged by attackers and still leave the underlying S3 bucket exposed on public URLs."),
                    ("Provision an S3 Gateway VPC Endpoint and route global CloudFront edge node fetches through customer private subnets.", "CloudFront edge servers reside globally outside customer VPCs and cannot attach to VPC Gateway Endpoints.")
                ],
                "why": "Origin Access Control (OAC) cryptographically signs CloudFront requests using SigV4 so S3 can verify the request came exclusively from the authorized distribution, blocking all direct S3 access.",
                "summary": "CloudFront Origin Access Control (OAC) restricts private S3 bucket access to requests signed by the CloudFront distribution.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html",
                "cheat": ["OAC is the modern AWS standard replacing legacy OAI.", "Bucket policy uses Principal Service: cloudfront.amazonaws.com + Condition AWS:SourceArn."]
            },
            {
                "examSet": "set-2",
                "title": "Migrating CloudFront OAI to OAC for SSE-KMS S3 Origins",
                "scenario": "An enterprise delivers financial documents stored in Amazon S3 via CloudFront using a legacy Origin Access Identity (OAI). After enforcing SSE-KMS encryption with a KMS customer managed key on the S3 bucket, edge users begin receiving HTTP 403 Forbidden errors.",
                "question": "How should the solutions architect resolve this SSE-KMS compatibility error with the least effort?",
                "correct": "Replace Origin Access Identity (OAI) with Origin Access Control (OAC) and permit CloudFront kms:Decrypt access on the KMS key policy.",
                "distractors": [
                    ("Switch the Amazon S3 bucket encryption back to SSE-S3 AES-256 keys so the legacy CloudFront OAI can resume object reads.", "Downgrading from SSE-KMS customer managed keys violates the enterprise encryption compliance mandate."),
                    ("Attach an IAM role to the CloudFront Origin Access Identity granting kms:Decrypt privileges on the KMS key.", "Legacy Origin Access Identities do not support IAM roles or SigV4 SSE-KMS authentication headers; migrating to OAC is required."),
                    ("Configure the encrypted S3 bucket temporarily public while adding an AWS WAF rule on CloudFront checking KMS headers across accounts.", "Opening an S3 bucket publicly bypasses CloudFront perimeter protection and does not resolve OAI's inability to authenticate against KMS.")
                ],
                "why": "Legacy OAI cannot sign origin requests for objects encrypted with AWS KMS customer managed keys (SSE-KMS). Origin Access Control (OAC) uses SigV4 signing and supports SSE-KMS when the KMS key policy allows the CloudFront service principal to call kms:Decrypt (and GenerateDataKey* for PUTs).",
                "summary": "CloudFront Origin Access Control (OAC) supports SSE-KMS customer managed keys on S3 origins, whereas legacy OAI returns HTTP 403 errors.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html",
                "cheat": ["Legacy OAI cannot decrypt SSE-KMS objects in S3.", "OAC + KMS key policy grant to cloudfront.amazonaws.com solves SSE-KMS HTTP 403 errors."]
            },
            {
                "examSet": "set-3",
                "title": "Preventing Cross-Account Confusion on CloudFront OAC Bucket Policies",
                "scenario": "A security architect reviews an S3 bucket policy for a CloudFront OAC setup. The policy currently allows s3:GetObject from Service Principal cloudfront.amazonaws.com without any condition block, risking that a CloudFront distribution in an external AWS account could point to the bucket.",
                "question": "Which condition key prevents unauthorized CloudFront distributions from reading the S3 bucket?",
                "correct": "Configure a StringEquals Condition block requiring aws:SourceArn to match the company's specific CloudFront distribution ARN.",
                "distractors": [
                    ("Configure a Condition checking aws:SourceVpc to restrict requests to the VPC containing the enterprise web portal.", "CloudFront communicates from global edge POPs rather than inside a customer VPC, so aws:SourceVpc will block valid distribution traffic."),
                    ("Set a StringLike condition matching aws:Referer to the CloudFront distribution domain name instead of an ARN check.", "HTTP Referer headers can be spoofed across HTTP clients and are not cryptographically signed by AWS like aws:SourceArn."),
                    ("Configure S3 Object Lock Governance mode on all files so external CloudFront distributions receive HTTP 403 errors.", "Object Lock guards against object deletion and modification; it never controls read permissions for external service principals.")
                ],
                "why": "Because Service Principals span all AWS customers, pairing cloudfront.amazonaws.com with a Condition checking `aws:SourceArn` guarantees only your exact distribution ARN can read objects (preventing the confused deputy problem).",
                "summary": "Include an aws:SourceArn condition on the CloudFront S3 bucket policy to ensure only your designated distribution accesses the bucket.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html",
                "cheat": ["Never allow cloudfront.amazonaws.com without aws:SourceArn (or aws:SourceAccount).", "Mitigates cross-tenant confused deputy attacks against S3 origins."]
            },
            {
                "examSet": "set-4",
                "title": "CloudFront Field-Level Encryption for PCI-DSS Forms",
                "scenario": "A fintech web application collects payment card PAN numbers through HTTPS POST forms routed via CloudFront to origin microservices. PCI-DSS rules mandate encrypting specific sensitive form fields at the CloudFront edge so application load balancers and intermediate proxies never handle plaintext card data.",
                "question": "Which CloudFront capability protects individual sensitive form fields end to end beyond HTTPS termination?",
                "correct": "Configure CloudFront Field-Level Encryption with an asymmetric public key linked to cache behaviors.",
                "distractors": [
                    ("Update the CloudFront distribution Viewer Protocol Policy to HTTPS Only and upgrade the origin SSL policy to TLSv1.2_2021.", "HTTPS and TLS encrypt transport in transit, but CloudFront and origin proxies still inspect plaintext HTTP POST fields after TLS termination."),
                    ("Deploy AWS WAF Managed Core Rule Set rules to inspect and mask payment card numbers inside HTTP POST bodies.", "AWS WAF inspects and blocks malicious payloads; it cannot asymmetrically encrypt sensitive POST fields for private origin decryption."),
                    ("Enable CloudFront Origin Access Control (OAC) paired with AWS KMS SSE-KMS encryption on an Amazon S3 origin bucket.", "OAC + SSE-KMS protects stored S3 objects at rest and origin fetches, rather than encrypting incoming viewer HTTP POST fields before they reach ALBs.")
                ],
                "why": "CloudFront Field-Level Encryption asymmetrically encrypts designated form POST fields (such as credit card numbers or SSNs) directly at edge POPs using a public key; only backend services possessing the private key can decrypt those fields.",
                "summary": "CloudFront Field-Level Encryption encrypts specific POST payload fields at the edge so intermediate tiers never see plaintext.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html",
                "cheat": ["TLS protects the connection; Field-Level Encryption protects specific form fields inside the POST payload through the whole backend stack.", "Uses RSA public/private key pairs uploaded to CloudFront."]
            }
        ]
    },
    {
        "id": 7,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon CloudFront", "CloudFront Functions", "Amazon S3", "Security"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "CloudFront Signed URLs for Single Premium File Downloads",
                "scenario": "An online learning portal sells individual downloadable technical handbooks stored in private Amazon S3 and delivered globally via CloudFront. After payment, each buyer must receive a time-limited link valid for 60 minutes for that specific handbook.",
                "question": "Which delivery mechanism secures individual paid handbook downloads across global CloudFront edges?",
                "correct": "Use CloudFront Signed URLs scoped to the specific handbook path using a CloudFront Key Group with a 60-minute expiration.",
                "distractors": [
                    ("Create Amazon S3 presigned URLs directly to buyers so downloads traverse the S3 regional bucket endpoint over the internet.", "S3 presigned URLs bypass CloudFront edge caching and CloudFront WAF protections, degrading global speed and increasing S3 data-out fees."),
                    ("Attach CloudFront Signed Cookies containing wildcard access to the entire handbook repository for 60 minutes.", "Signed cookies grant directory-wide access; for single individual downloadable files, Signed URLs are the purpose-built CloudFront control."),
                    ("Configure an AWS WAF rule matching an authenticated session header on CloudFront to authorize every handbook file.", "Session headers are easily copied without cryptographic signature expiry binding an expiration epoch to one file.")
                ],
                "why": "CloudFront Signed URLs restrict access to individual file URLs with cryptographic expiration timestamps while keeping traffic cached at CloudFront edge locations worldwide.",
                "summary": "Use CloudFront Signed URLs to grant time-limited, globally cached access to individual private files.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html",
                "cheat": ["Signed URL = Access to ONE specific file.", "S3 Presigned URL = Bypasses CloudFront; use CloudFront Signed URL when delivering globally via CDN."]
            },
            {
                "examSet": "set-2",
                "title": "CloudFront Signed Cookies for Multi-Segment HLS Streaming",
                "scenario": "A video platform delivers encrypted HTTP Live Streaming (HLS) movies via Amazon CloudFront. Each movie comprises hundreds of .ts video chunks under a protected directory path. Players must authenticate once without modifying segment manifests or rewriting query strings per chunk.",
                "question": "Which CloudFront private content mechanism authorizes multi-file streaming without changing URLs?",
                "correct": "Configure CloudFront Signed Cookies using a custom policy granting access to all objects under the movie URI directory.",
                "distractors": [
                    ("Create hundreds of individual CloudFront Signed URLs and dynamically rewrite the HLS playlist file for every subscriber request.", "Rewriting manifest files per subscriber adds severe compute overhead and defeats edge caching of shared HLS manifests."),
                    ("Enable CloudFront Origin Access Control (OAC) solely on the video S3 bucket without user-level credential verification.", "OAC ensures CloudFront alone reaches S3, but does not differentiate paid subscribers from unauthenticated public users requesting CloudFront URLs."),
                    ("Replace CloudFront with S3 presigned POST URLs sent directly from Amazon API Gateway to the browser media player.", "Presigned POST URLs allow file uploads to S3 rather than authorized playback of private HLS media segments.")
                ],
                "why": "CloudFront Signed Cookies authorize access to multiple restricted files (such as all segments matching `/movies/123/*`) seamlessly in the browser or player without changing individual segment URLs.",
                "summary": "CloudFront Signed Cookies authorize multi-file access (such as HLS segments or subscriber-only sections) without rewriting URLs.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-cookies.html",
                "cheat": ["Signed Cookies = Access to MULTIPLE files without changing URLs.", "Ideal for HLS video segments, paid member portals, and subscriber site directories."]
            },
            {
                "examSet": "set-3",
                "title": "Replacing Root CloudFront Key Pairs with Key Groups",
                "scenario": "A security compliance audit reveals a legacy signing application relies on AWS account root user CloudFront key pairs to issue Signed URLs. Governance strictly forbids creating or keeping cryptographic access keys on the AWS account root user.",
                "question": "Which modern CloudFront configuration removes reliance on root CloudFront key pairs?",
                "correct": "Store an RSA public key into a CloudFront Key Group and configure the distribution behavior to verify signatures via trusted key groups.",
                "distractors": [
                    ("Store the root CloudFront key pair inside AWS Secrets Manager and trigger monthly rotation via AWS Lambda without requiring architectural change.", "Storing root CloudFront keys inside Secrets Manager still violates compliance by keeping active AWS root cryptographic keys in existence."),
                    ("Switch distribution private content signing from asymmetric RSA keys to symmetric AWS KMS customer managed keys.", "CloudFront Signed URLs and Cookies require asymmetric RSA public/private key pairs registered in CloudFront Key Groups rather than KMS CMKs."),
                    ("Configure CloudFront key creation to an IAM user Administrator role so root credentials are never entered manually.", "IAM users cannot create legacy CloudFront key pairs\u2014only the AWS root account could; IAM roles manage CloudFront Key Groups instead.")
                ],
                "why": "CloudFront Key Groups replace deprecated root-owned CloudFront key pairs, allowing IAM principals to upload RSA public keys, rotate keys via API/CI-CD, and enforce least privilege without root credentials.",
                "summary": "Always use CloudFront Key Groups managed via IAM rather than legacy AWS account root CloudFront key pairs.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-trusted-signers.html",
                "cheat": ["Key Groups = AWS best practice (IAM-manageable, zero root user dependency, scriptable key rotation)."]
            },
            {
                "examSet": "set-4",
                "title": "Sub-Millisecond Edge Header & URL Rewrites via CloudFront Functions",
                "scenario": "A global media portal delivers static web assets through Amazon CloudFront at 2 million viewer requests per second. Architects must inspect incoming JWT header syntax, normalize URI query parameters for higher cache-hit ratios, and inject security HTTP response headers on every viewer request with sub-millisecond latency and the lowest compute cost.",
                "question": "Which edge compute option satisfies these lightweight high-scale HTTP manipulation requirements most cost-effectively?",
                "correct": "Deploy lightweight JavaScript CloudFront Functions on the viewer request and viewer response cache behavior triggers.",
                "distractors": [
                    ("Deploy Node.js Lambda@Edge functions on both viewer request and viewer response triggers across all Regional Edge Caches.", "Lambda@Edge executes in regional Node.js/Python containers at roughly 6x higher invocation pricing and higher cold-start latency than CloudFront Functions for simple header/URL rewrites."),
                    ("Route all 2 million requests/sec through an AWS Fargate microservice behind an Application Load Balancer to inject response headers.", "Bypassing CloudFront edge execution to hit regional Fargate origins adds massive latency and loses CDN edge scalability."),
                    ("Attach an AWS WAF Web ACL custom rule to rewrite incoming URI query parameters and append security response headers.", "AWS WAF inspects and blocks or rate-limits HTTP requests; it does not normalize cache-key query strings or inject full response headers like CloudFront Functions.")
                ],
                "why": "CloudFront Functions run native JavaScript across all 600+ CloudFront edge locations in under 1 ms (max 1 ms execution, 2 MB RAM) at ~1/6th the cost of Lambda@Edge, making them ideal for high-volume viewer request/response header injection, URL rewrites, and cache-key normalization.",
                "summary": "Choose CloudFront Functions over Lambda@Edge for sub-millisecond, high-scale viewer HTTP header, redirect, and cache-key manipulations.",
                "doc": "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html",
                "cheat": ["CloudFront Functions: Viewer request/response ONLY, <1ms, JS only, no network/body access (~1/6 cost of Lambda@Edge).", "Lambda@Edge: Viewer OR Origin triggers, Node/Python, up to 5-30s, network calls & body inspection."]
            }
        ]
    },
    {
        "id": 8,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS KMS", "AWS CloudTrail", "Security"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Automated Custom-Interval Rotation for Symmetric KMS Keys",
                "scenario": "A defense contractor must satisfy updated NIST 800-53 controls requiring symmetric AWS KMS customer managed keys to rotate automatically every 180 days. Previously encrypted Aurora databases and S3 objects must remain transparently decryptable without running batch re-encryption jobs.",
                "question": "Which approach satisfies automated 180-day key rotation with the least operational overhead?",
                "correct": "Enable automatic key rotation on the symmetric AWS KMS key and set RotationPeriodInDays to 180.",
                "distractors": [
                    ("Provision a fresh KMS key every 180 days via AWS Lambda and run batch jobs re-encrypting every historical database record.", "Creating manual new keys forces costly full-dataset re-encryption and alias cutovers, whereas KMS automatic rotation retains prior backing keys transparently."),
                    ("Migrate all workloads to AWS CloudHSM clusters running custom cron scripts to cycle AES-256 key slots every 180 days.", "CloudHSM requires managing dedicated hardware cluster appliances, client daemons, and custom rotation tooling at much higher cost."),
                    ("Store cryptographic key material inside AWS Secrets Manager configured with a 180-day Lambda rotation schedule.", "Secrets Manager manages application credentials (DB passwords, API tokens), not symmetric AWS KMS cryptographic HSM keys.")
                ],
                "why": "AWS KMS automatic rotation for symmetric customer managed keys supports configurable rotation periods from 90 to 2,560 days (default 365 days), generating fresh backing key material while retaining older backing keys under the same Key ARN so historical ciphertext decrypts seamlessly.",
                "summary": "AWS KMS automatic rotation rotates symmetric CMK material on a custom 90–2,560 day schedule (default 365) while keeping old ciphertext decryptable.",
                "doc": "https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html",
                "cheat": ["AWS-managed keys (aws/*): Rotate automatically every 1 year (non-configurable).", "Symmetric CMKs: Opt-in automatic rotation (custom 90–2,560 days, default 365 days; preserves Key ARN and old backing material)."]
            },
            {
                "examSet": "set-2",
                "title": "Rotating Asymmetric or Imported KMS Keys via Aliases",
                "scenario": "A security team configures an asymmetric AWS KMS key pair for digital document signing and notices that automatic key rotation is disabled in the KMS console. Compliance mandates rotating the signing key annually without rewriting application code.",
                "question": "How should the security team rotate the asymmetric signing key annually without modifying application code?",
                "correct": "Provision a new asymmetric KMS key annually and repoint a persistent KMS Key Alias used by applications, as auto-rotation applies only to symmetric keys.",
                "distractors": [
                    ("Enable AWS CloudTrail Insights on KMS management events and toggle annual automatic key rotation on the asymmetric key via the AWS CLI.", "CloudTrail logs key API calls, and neither the console nor CLI supports automatic key rotation on asymmetric or imported-material KMS keys."),
                    ("Attach an Amazon EventBridge schedule invoking the kms:RotateKeyOnDemand API annually against the asymmetric signing key.", "On-demand rotation (RotateKeyOnDemand) also applies exclusively to symmetric encryption KMS keys with KMS-generated material."),
                    ("Export the private key from AWS KMS into AWS Secrets Manager so an AWS Lambda function can regenerate RSA key pairs annually.", "AWS KMS never allows private asymmetric key material created inside HSMs to be exported.")
                ],
                "why": "AWS KMS automatic rotation (and on-demand rotation) is only supported for symmetric encryption KMS keys created with AWS KMS-generated key material. Asymmetric keys and imported-material keys must be rotated manually by provisioning a new key and updating a KMS Key Alias.",
                "summary": "Asymmetric and imported-material KMS keys do not support automatic rotation; rotate them manually by updating a KMS Key Alias.",
                "doc": "https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html",
                "cheat": ["Auto-rotation unsupported for: Asymmetric KMS keys, HMAC keys, and Imported key material CMKs.", "Rotate manually using KMS Key Aliases (`alias/my-signing-key`)."]
            },
            {
                "examSet": "set-3",
                "title": "Cryptographic Key Usage Auditing with AWS CloudTrail",
                "scenario": "During an annual SOX audit of sensitive S3 buckets, external auditors demand a complete chronological log showing every IAM role, timestamp, and source IP that decrypted data over the past 12 months. The security team also needs to distinguish KMS usage vs S3 access.",
                "question": "Which AWS logging service delivers this detailed cryptographic key usage audit trail?",
                "correct": "Use AWS CloudTrail event logs for KMS management and data API calls including kms:Decrypt and kms:GenerateDataKey.",
                "distractors": [
                    ("Use Amazon CloudWatch Agent host metrics on application EC2 instances for open cryptographic library socket calls.", "Host OS metrics count CPU and memory activity; they do not record centralized AWS KMS API authorization calls or IAM principals."),
                    ("Use Amazon GuardDuty threat findings archived in Security Hub over the past 12 months for unusual KMS decrypt volume.", "GuardDuty surfaces suspicious anomaly findings only, rather than providing an exhaustive audit log of every legitimate decryption request."),
                    ("Use S3 Server Access Logs to inspect SSE-S3 AES-256 cryptographic key rotation timestamps across every object.", "S3 Server Access Logs record HTTP object requests, whereas SSE-S3 lacks KMS key usage CloudTrail auditing and IAM principal granularity.")
                ],
                "why": "Every API invocation to AWS KMS (including `Decrypt`, `Encrypt`, and `GenerateDataKey`) is captured as an AWS CloudTrail event identifying the IAM principal, timestamp, source IP, and Key ID.",
                "summary": "AWS CloudTrail records every AWS KMS cryptographic API operation with caller identity and key details for audit compliance.",
                "doc": "https://docs.aws.amazon.com/kms/latest/developerguide/logging-using-cloudtrail.html",
                "cheat": ["KMS + CloudTrail = Complete audit trail of all kms:Decrypt and kms:GenerateDataKey calls."]
            },
            {
                "examSet": "set-4",
                "title": "Immediate Revocation of Compromised KMS Keys",
                "scenario": "Security incident responders discover an unauthorized microservice has obtained temporary credentials permitting access to an AWS KMS customer managed key. The incident commander needs an immediate, reversible control to halt all decryption across all AWS services using that key during forensics.",
                "question": "Which KMS operation immediately blocks all cryptographic activity while preserving data recovery capability?",
                "correct": "Use the KMS DisableKey API on the compromised key immediately rather than scheduling key deletion across member accounts.",
                "distractors": [
                    ("Run ScheduleKeyDeletion with the minimum 7-day waiting period so AWS KMS wipes key material as rapidly as possible.", "Although scheduling deletion blocks key usage during the waiting window, completing deletion permanently destroys encrypted customer data."),
                    ("Revoke the compromised IAM role from AWS IAM Identity Center permission sets without modifying the KMS key policy.", "Revoking IAM Identity Center sets leaves existing STS tokens valid until expiry and fails to stop other principals sharing the key."),
                    ("Update the KMS key using on-demand rotation to overwrite previous backing key material inside AWS KMS HSMs.", "KMS rotation deliberately retains older backing key material to keep old ciphertext decryptable, so it does not revoke access to existing data.")
                ],
                "why": "Disabling a KMS key via DisableKey takes effect almost immediately, halting all Encrypt, Decrypt, and GenerateDataKey operations across every account and service while keeping key material recoverable once forensics finish.",
                "summary": "Disable a compromised KMS key via DisableKey to halt all encryption/decryption immediately and reversibly without risking permanent data loss.",
                "doc": "https://docs.aws.amazon.com/kms/latest/developerguide/enabling-and-disabling-keys.html",
                "cheat": ["DisableKey: Immediate, reversible stoppage of all cryptographic operations.", "ScheduleKeyDeletion: Irreversible after 7-30 day waiting period\u2014causes permanent data loss!"]
            }
        ]
    },
    {
        "id": 9,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS Secrets Manager", "Amazon RDS", "AWS Lambda"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Automated 30-Day RDS Password Rotation",
                "scenario": "A SaaS platform connects to an Amazon RDS PostgreSQL database. Regulatory compliance requires rotating database master and application passwords every 30 days automatically without disconnecting active sessions or requiring manual Lambda script authoring.",
                "question": "Which solution implements automated RDS credential rotation with the least operational overhead?",
                "correct": "Store credentials in AWS Secrets Manager and activate automatic 30-day rotation using the built-in RDS rotation Lambda template.",
                "distractors": [
                    ("Store database passwords inside SSM Parameter Store as SecureString values with a weekly EventBridge trigger to satisfy corporate security standards.", "SSM Parameter Store does not include built-in turnkey Lambda rotation templates for RDS; teams must write and maintain custom rotation logic."),
                    ("Turn on IAM Database Authentication across RDS PostgreSQL and eliminate password rotation requirements across all microservices.", "IAM DB Auth uses short-lived tokens rather than password rotation and has connection rate limits (up to 256 new connections/sec) plus incompatible apps."),
                    ("Store database credentials inside an S3 bucket and configure S3 Lifecycle rules to regenerate credential objects monthly.", "S3 Lifecycle transitions manage object storage tiers and cannot modify live user passwords inside PostgreSQL.")
                ],
                "why": "AWS Secrets Manager natively integrates with Amazon RDS, provisioning managed Lambda rotation functions that rotate passwords automatically on a 30-day schedule using single-user or alternating-user zero-downtime strategies.",
                "summary": "AWS Secrets Manager provides turnkey scheduled credential rotation for Amazon RDS via built-in Lambda rotation functions.",
                "doc": "https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets.html",
                "cheat": ["Secrets Manager: Turnkey RDS/Aurora/Redshift/DocumentDB password rotation.", "Uses alternating users so active sessions never drop during rotation."]
            },
            {
                "examSet": "set-2",
                "title": "Zero-Restart Credential Consumption in ECS Microservices",
                "scenario": "A mobile banking backend on Amazon ECS communicates with an Amazon Aurora MySQL cluster. Security requires rotating database passwords every 14 days without restarting containers or redeploying ECS task definitions whenever passwords change.",
                "question": "How should the microservices architecture fetch updated credentials with zero container restarts?",
                "correct": "Configure Secrets Manager 14-day rotation and update application code to retrieve credentials dynamically with short local caching.",
                "distractors": [
                    ("Store Secrets Manager credentials strictly as static ECS task definition environment variables read once at container startup.", "Task definition environment variables are frozen at launch, forcing application failures upon rotation until ECS tasks restart."),
                    ("Store rotated credentials in AWS Systems Manager Parameter Store and configure EC2 cron jobs to send SIGHUP reloads.", "Containerized ECS tasks on Fargate lack shared host cron hooks and Parameter Store still requires custom database rotation automation."),
                    ("Configure Amazon Aurora to accept the exact same cached connection string forever by disabling password aging in MySQL.", "Ignoring password expiration violates the strict 14-day credential rotation security requirement.")
                ],
                "why": "While Secrets Manager executes alternating-user rotation seamlessly in Aurora, containers that only read environment variables at boot fail after old passwords expire; fetching via the Secrets Manager SDK/cache agent dynamically picks up new secrets with zero restarts.",
                "summary": "Applications must retrieve Secrets Manager values dynamically (with SDK caching and error-triggered refresh) to handle rotations without restarting.",
                "doc": "https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets.html",
                "cheat": ["Static env vars freeze secrets at task start.", "Dynamic SDK / Secrets Extension calls automatically refresh rotated credentials on AuthFailure."]
            },
            {
                "examSet": "set-3",
                "title": "Rotating Credentials for On-Premises Hybrid Databases",
                "scenario": "An enterprise runs an on-premises Oracle database reachable over AWS Direct Connect before next year's cloud migration. Security mandates automated 30-day rotation of application service account passwords using the same cloud tooling intended for Amazon RDS.",
                "question": "Which AWS secrets architecture automates password rotation for both on-premises and cloud Oracle databases?",
                "correct": "Store credentials in Secrets Manager and attach the Secrets Manager rotation Lambda function inside VPC subnets routed via Direct Connect.",
                "distractors": [
                    ("Configure IAM Database Authentication against the on-premises Oracle cluster so clients obtain temporary 15-minute STS tokens.", "IAM Database Authentication supports Amazon RDS/Aurora MySQL, PostgreSQL, and MariaDB only\u2014not Oracle or on-premises databases."),
                    ("Deploy AWS Systems Manager Parameter Store to manage local database password expiration directly on the corporate Oracle host.", "SSM Parameter Store is a parameter repository that does not offer built-in database password rotation orchestration."),
                    ("Store Oracle application credentials inside an Amazon S3 bucket protected by S3 Object Lock Compliance retention rules.", "S3 Object Lock prevents object modification\u2014making periodic credential rotation impossible\u2014and provides no Oracle password reset hook.")
                ],
                "why": "AWS Secrets Manager can run its rotation Lambda function inside customer VPC private subnets with network connectivity over Direct Connect or VPN, rotating credentials on supported on-premises Oracle servers just like RDS.",
                "summary": "VPC-attached Secrets Manager rotation Lambda functions can connect over Direct Connect or VPN to rotate credentials for on-premises databases.",
                "doc": "https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_turn-on-for-other.html",
                "cheat": ["Secrets Manager rotation Lambdas run inside your VPC to reach private RDS or on-premises databases via DX/VPN.", "IAM DB Auth works ONLY on cloud RDS/Aurora (MySQL, Postgres, MariaDB)."]
            },
            {
                "examSet": "set-4",
                "title": "Centralized Cross-Account API Secret Sharing",
                "scenario": "A conglomerate operates three separate AWS accounts under AWS Organizations that must consume a partner payment gateway API key. Governance requires maintaining one central rotated secret with unified KMS encryption and CloudTrail auditability.",
                "question": "Which configuration securely shares the centralized secret across all three AWS accounts?",
                "correct": "Store the secret in one central AWS account and attach a resource-based secret policy granting read access to the member account roles.",
                "distractors": [
                    ("Store identical copies of the partner API key manually into Secrets Manager inside each member account monthly across all designated enterprise VPCs.", "Duplicating credentials across three accounts triples monthly secret costs, creates stale drift during rotation, and fragments auditing."),
                    ("Store the shared API key in SSM Parameter Store Standard tier inside the central account and share it via IAM permission boundaries.", "SSM Parameter Store does not support cross-account resource policies directly; cross-account consumers would require cross-account role assumption."),
                    ("Deploy encrypted copies via Amazon S3 Pre-Signed URLs generated daily using an AWS Lambda management function.", "Building custom S3 distribution pipelines adds operational complexity and exposes raw credentials whenever pre-signed links circulate.")
                ],
                "why": "AWS Secrets Manager supports resource-based policies directly on secrets (plus customer managed KMS key sharing) so authorized IAM roles in external AWS accounts can call `GetSecretValue` securely without duplicating secrets.",
                "summary": "Secrets Manager resource-based policies allow external AWS accounts to read centralized secrets securely (requires a customer managed KMS key).",
                "doc": "https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_examples_cross.html",
                "cheat": ["Cross-account Secrets Manager sharing requires: (1) Secret resource policy + (2) Customer Managed KMS key policy allowing the external account."]
            }
        ]
    },
    {
        "id": 10,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS Systems Manager", "SSM Parameter Store", "AWS KMS"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Lowest-Cost Storage for Static Encrypted App Parameters",
                "scenario": "A containerized microservices platform requires storing 400 API endpoints and non-rotating partner tokens fetched strictly on startup. The finance team requests an architecture offering KMS encryption at rest at the lowest possible monthly cost.",
                "question": "Which AWS service satisfies these configuration storage and cost requirements?",
                "correct": "Store all 400 entries in AWS Systems Manager Parameter Store Standard tier using KMS-encrypted SecureString parameters.",
                "distractors": [
                    ("Store all 400 tokens in AWS Secrets Manager with 30-day automatic rotation disabled across the production region.", "AWS Secrets Manager bills $0.40 per secret per month ($160/month for 400 secrets), whereas SSM Parameter Store Standard parameters are free."),
                    ("Store all configuration keys inside a provisioned Amazon DynamoDB table configured with 1,000 RCUs and PITR backups.", "Provisioned DynamoDB tables incur continuous hourly capacity and backup charges, raising cost compared to free SSM Standard parameters."),
                    ("Store 400 individual JSON parameter files to Amazon S3 Glacier Instant Retrieval with SSE-KMS bucket encryption.", "Glacier Instant Retrieval imposes minimum 128 KB billing sizes, 90-day minimum storage duration charges, and retrieval fees per request.")
                ],
                "why": "AWS Systems Manager Parameter Store Standard tier supports up to 10,000 parameters per account per Region at zero storage cost and zero standard API fees, while supporting KMS encryption via SecureString.",
                "summary": "SSM Parameter Store Standard tier stores up to 10,000 parameters\u2014including KMS-encrypted SecureStrings\u2014at zero monthly storage cost.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html",
                "cheat": ["SSM Parameter Store Standard: FREE (up to 10,000 params, max 4 KB each).", "Advanced tier: Pays $0.05/param/month for up to 100k params, 8 KB size, expiration policies."]
            },
            {
                "examSet": "set-2",
                "title": "Bootstrapping License Keys to EC2 Without Secret Fees",
                "scenario": "A systems team administers software license strings across 200 Linux EC2 instances. During launch via cloud-init, instances must pull current license values dynamically without baking license keys into AMIs or incurring per-secret monthly charges.",
                "question": "Which AWS configuration distributes bootstrap parameters cleanly at zero secret storage cost?",
                "correct": "Store the license keys as SSM Parameter Store Standard SecureStrings and allow read access on the EC2 instance IAM role.",
                "distractors": [
                    ("Store static license keys directly into plaintext EC2 User Data launch scripts encrypted only at the hypervisor level across member accounts.", "Hardcoding license keys inside EC2 User Data makes rotation difficult and leaves keys readable in metadata across instance lifetimes."),
                    ("Create AWS Secrets Manager entries for each license key and subscribe EC2 instances via AWS Step Functions.", "Secrets Manager incurs monthly per-secret charges and Step Functions orchestration is unnecessary for static software license reads."),
                    ("Configure Amazon Cognito Identity Pools on every EC2 instance to mint temporary license retrieval tokens at launch.", "Cognito Identity Pools are built for federating mobile/web end-user applications rather than internal server EC2 instance IAM roles.")
                ],
                "why": "EC2 instance profiles can natively query SSM Parameter Store (`ssm:GetParameter`) during initialization using SecureString encryption with zero storage fees on Standard parameters.",
                "summary": "EC2 instance roles can retrieve encrypted bootstrap license values from free SSM Parameter Store Standard SecureStrings.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html",
                "cheat": ["Standard Parameter Store + EC2 Instance Profile = Free, IAM-audited, updatable bootstrap parameters."]
            },
            {
                "examSet": "set-3",
                "title": "Hierarchical Parameter Paths and IAM Scoping",
                "scenario": "A platform engineering group manages configuration settings across dev, staging, and prod tiers. Compliance mandates strictly isolating credentials so developers in staging can read `/staging/*` parameters by API without ever querying `/production/*` values.",
                "question": "Which capability natively supports hierarchical path-based organization and granular IAM permissions?",
                "correct": "Use keys with hierarchical slash-delimited names in SSM Parameter Store and scope IAM resource ARNs by path prefix.",
                "distractors": [
                    ("Store environment JSON blobs inside Amazon ElastiCache for Redis keys and enforce Redis ACL paths inside VPC security groups.", "Security groups filter TCP ports rather than Redis key names, and storing master configuration in transient caches risks eviction loss."),
                    ("Store environment configurations inside AWS CloudFormation nested stacks and restrict access via S3 Bucket ACLs.", "CloudFormation parameters are static at stack update time and cannot provide granular path-prefix runtime secret lookups like Parameter Store."),
                    ("Configure Amazon Route 53 private DNS TXT records for each service setting and filter queries using Route 53 Resolver rules.", "DNS TXT records store configuration strings in unencrypted plaintext and lack per-path IAM authorization controls.")
                ],
                "why": "SSM Parameter Store allows organizing parameters hierarchically (e.g., `/production/db/host`, `/staging/db/host`) and restricting IAM `Resource` ARNs cleanly down to specific environment prefixes.",
                "summary": "SSM Parameter Store supports hierarchical slash paths enabling clean environment segmentation and path-scoped IAM policies.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-hierarchies.html",
                "cheat": ["Hierarchical paths allow calling GetParametersByPath on '/prod/app/' and restricting IAM permissions per subtree."]
            },
            {
                "examSet": "set-4",
                "title": "Event-Driven Notifications on Parameter Updates",
                "scenario": "A distributed web fleet reads feature flags and service endpoints from SSM Parameter Store. When operations updates a parameter string, downstream microservices need immediate asynchronous notification to refresh cached values without polling Parameter Store continuously.",
                "question": "Which event-driven AWS integration pushes automated notifications whenever a parameter changes?",
                "correct": "Configure an Amazon EventBridge rule matching Parameter Store Change events and route matches to Amazon SNS across accounts.",
                "distractors": [
                    ("Enable Parameter Store high-throughput mode and schedule an AWS Lambda cron job to diff parameter versions every 30 seconds.", "Continuous polling introduces unnecessary API calls, polling latency, and custom state tracking when EventBridge pushes updates natively."),
                    ("Attach an S3 Event Notification on SSM Parameter Store parameters to publish Change events directly to an SQS queue.", "S3 Event Notifications monitor Amazon S3 bucket object events only; they have no visibility into Systems Manager Parameter Store updates."),
                    ("Configure AWS Secrets Manager rotation callbacks to broadcast Parameter Store modification alerts across Amazon SES.", "Secrets Manager rotation triggers execute for managed Secrets Manager entities rather than monitoring SSM Parameter Store parameter edits.")
                ],
                "why": "AWS Systems Manager automatically emits Parameter Store State Change (`Parameter Store Change`) events to Amazon EventBridge, which can immediately fan out notifications via Amazon SNS, SQS, or AWS Lambda.",
                "summary": "Parameter Store emits Parameter Store Change events natively to EventBridge for event-driven cache refreshes without polling.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-cwe.html",
                "cheat": ["EventBridge integrates natively with Parameter Store Change events (Update, Delete, Label Change)."]
            }
        ]
    },
    {
        "id": 11,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS IAM", "AWS STS", "Cross-Account"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Mitigating the Confused Deputy Problem via sts:ExternalId",
                "scenario": "A customer onboarded a third-party SaaS cost-analytics vendor by creating a read-only IAM role trusting the vendor's AWS account. Security reviewers warn another SaaS tenant who guesses the customer's Role ARN could register it inside their SaaS dashboard to inspect customer resources.",
                "question": "Which IAM role configuration blocks this cross-tenant confused deputy attack?",
                "correct": "Configure a unique sts:ExternalId condition inside the customer IAM role trust policy shared solely with the SaaS vendor.",
                "distractors": [
                    ("Attach an IAM Permissions Boundary restricting the third-party vendor role strictly to read-only AWS Billing metrics.", "Permissions boundaries bound maximum actions of the role, but do not stop another SaaS tenant from abusing the role trust relationship."),
                    ("Provision an IAM user with static access keys for the vendor and rotate keys quarterly via AWS Secrets Manager.", "Long-term IAM access keys violate temporary-credential best practices and create static credential management risks."),
                    ("Attach an AWS Organizations Service Control Policy denying sts:AssumeRole across all member accounts in the organization.", "Denying sts:AssumeRole globally blocks legitimate vendor monitoring as well as internal cross-account administration.")
                ],
                "why": "Adding a secret, vendor-assigned `sts:ExternalId` condition to the IAM role trust policy ensures AWS STS grants credentials only when the SaaS platform presents the exact tenant identifier assigned to that customer.",
                "summary": "Require a unique sts:ExternalId in third-party IAM role trust policies to eliminate confused deputy cross-tenant vulnerabilities.",
                "doc": "https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html",
                "cheat": ["Confused Deputy protection: sts:ExternalId Condition on IAM trust policy.", "Generated by the 3rd-party SaaS vendor uniquely per customer tenant."]
            },
            {
                "examSet": "set-2",
                "title": "Centralized Cross-Account Security Auditing with AWS STS",
                "scenario": "A multinational firm operates a dedicated Security Audit AWS account alongside 15 application member accounts. Security auditors need temporary read-only access into all 15 subsidiary accounts without provisioning separate IAM users in every single account.",
                "question": "Which IAM architecture provides centralized cross-account audit access with minimal administration?",
                "correct": "Create an audit IAM role in each member account trusting the Security Audit account so auditors switch roles via AWS STS.",
                "distractors": [
                    ("Create matching IAM user accounts and passwords across all 15 member accounts synchronized nightly by a custom script.", "Synchronizing long-lived IAM users across 15 accounts multiplies credential sprawl and fails federated temporary-session best practices."),
                    ("Attach a shared Amazon S3 Bucket Policy to every account's CloudTrail bucket permitting public-read access for auditors.", "Opening audit logs publicly exposes sensitive metadata across the internet and fails to inspect non-S3 AWS resource settings."),
                    ("Deploy VPC Peering meshes linking the Security Audit VPC directly into all 15 production VPCs to permit API browsing.", "IAM AWS API console and CLI authorization operates over AWS control plane endpoints rather than Layer 3 VPC routing.")
                ],
                "why": "Cross-account IAM roles trusted by a central identity account (or managed via IAM Identity Center permission sets) issue short-lived AWS STS credentials without creating redundant local IAM users.",
                "summary": "Cross-account IAM roles assumed via AWS STS eliminate duplicate IAM users across multi-account environments.",
                "doc": "https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html",
                "cheat": ["AssumeRole via STS returns temporary AccessKeyId, SecretAccessKey, and SessionToken.", "Single identity in central account -> switch roles across member accounts."]
            },
            {
                "examSet": "set-3",
                "title": "Cross-Account CI/CD Deployment via AssumeRole",
                "scenario": "A DevOps organization builds container images in a central Shared Services AWS account using CodeBuild and must push production deployments into an isolated Production AWS account without saving static production credentials inside build scripts.",
                "question": "Which IAM pattern enables secure cross-account production deployments with least privilege?",
                "correct": "Create an IAM deployment role in Production trusting the Shared Services CodeBuild role and assume it via sts:AssumeRole.",
                "distractors": [
                    ("Embed long-lived IAM user access keys from Production inside AWS Secrets Manager in Shared Services and inject them at build.", "Storing static IAM user keys introduces manual credential rotation overhead and persistent blast-radius risk if exposed."),
                    ("Attach an IAM Identity Center permission set directly to the CodeBuild service role inside the Production member account.", "IAM Identity Center permission sets govern human workforce identities; automated workloads authenticate via STS AssumeRole."),
                    ("Deploy an AWS Site-to-Site VPN linking both accounts' VPCs so CodeBuild deploys bypassing IAM authorization checks.", "VPN connectivity carries IP packets within VPCs; AWS deployment APIs always validate IAM authorization signatures.")
                ],
                "why": "Having the Shared Services CodeBuild service role call `sts:AssumeRole` on a scoped deployment role inside Production provides temporary, audited credentials restricted specifically to deployment actions.",
                "summary": "CI/CD pipelines across AWS accounts should call sts:AssumeRole on scoped deployment roles rather than embedding static access keys.",
                "doc": "https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html",
                "cheat": ["CI/CD cross-account pattern: Shared Tools Role -> sts:AssumeRole -> Target Env Deployment Role."]
            },
            {
                "examSet": "set-4",
                "title": "Workforce Federation Across Accounts with IAM Identity Center",
                "scenario": "An enterprise onboards 40 external auditors who authenticate through the company's external SAML 2.0 Identity Provider and need scoped temporary read-only access across 25 AWS Organizations member accounts. Security forbids creating local IAM users inside any AWS account.",
                "question": "Which centralized access architecture grants scoped temporary multi-account access with the least operational overhead?",
                "correct": "Connect the external SAML 2.0 IdP to AWS IAM Identity Center and assign least-privilege Permission Sets across the 25 accounts.",
                "distractors": [
                    ("Provision individual IAM users per auditor across all 25 accounts with 14-day programmatic expiration tags attached via Lambda.", "AWS IAM does not auto-delete IAM users via tags, and maintaining local IAM users across 25 accounts violates centralized federation."),
                    ("Generate Amazon S3 presigned URLs valid for 14 days covering audit buckets in every member account.", "Presigned URLs expire in at most 7 days (even less from STS roles) and only grant access to specific S3 objects rather than multi-account console/API auditing."),
                    ("Configure an S3 bucket policy permitting anonymous access restricted to the consulting firm's corporate egress IP ranges.", "IP-restricted anonymous access skips individual identity auditing and fails to grant scoped read access to non-S3 AWS resources.")
                ],
                "why": "AWS IAM Identity Center integrates directly with external SAML 2.0 / OIDC Identity Providers and deploys short-lived STS-backed Permission Sets across multiple AWS Organizations accounts from one central console without creating local IAM users.",
                "summary": "AWS IAM Identity Center federates external IdP users across AWS Organizations accounts using centralized Permission Sets and temporary STS tokens.",
                "doc": "https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html",
                "cheat": ["AWS IAM Identity Center (successor to AWS SSO): Recommended multi-account workforce federation with SAML 2.0 / SCIM + Permission Sets.", "Avoid creating local IAM users across member accounts."]
            }
        ]
    },
    {
        "id": 12,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS IAM", "Security Governance", "Compliance"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Preventing Privilege Escalation with IAM Permissions Boundaries",
                "scenario": "An enterprise lets lead developers create IAM execution roles for AWS Lambda functions in shared accounts. Security engineers must guarantee developers can attach DynamoDB and SQS rights while ensuring developers can never create a role possessing IAM or administrative permissions.",
                "question": "Which IAM guardrail enforces this maximum permission ceiling on developer-created roles?",
                "correct": "Configure developer roles via IAM conditions to attach a defined IAM Permissions Boundary onto every newly created Lambda role.",
                "distractors": [
                    ("Attach an AWS Organizations Service Control Policy directly onto developer IAM roles denying iam:CreatePolicy.", "SCPs can be attached solely to AWS Organizations Roots, OUs, or accounts\u2014never directly to individual IAM users or roles."),
                    ("Enable AWS Config rules polling IAM role changes hourly and invoking AWS Lambda to strip AdministratorAccess attachments.", "Reactive AWS Config checks leave an open privilege-escalation window in which developers can create and assume admin roles immediately."),
                    ("Attach an IAM Session Policy expiring every 60 minutes onto developer web console sessions during role creation.", "Session policies bound temporary STS sessions only and cannot enforce persistent ceilings on newly created permanent IAM roles.")
                ],
                "why": "By denying `iam:CreateRole` unless the developer attaches an approved `iam:PermissionsBoundary` policy ARN, developers are safely empowered to provision roles whose maximum possible privileges are capped by the security team's boundary.",
                "summary": "IAM Permissions Boundaries let developers create IAM roles safely by capping the maximum effective permissions those roles can exercise.",
                "doc": "https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html",
                "cheat": ["Permissions Boundary: Defines MAXIMUM permissions, grants ZERO permissions alone.", "Delegation pattern: Allow iam:CreateRole ONLY IF condition iam:PermissionsBoundary equals approved boundary ARN."]
            },
            {
                "examSet": "set-2",
                "title": "Blocking PHI Bucket Access in Delegated Team Administration",
                "scenario": "A healthcare SaaS firm delegates application IAM role creation to project managers. The CISO mandates that no manager-created role may ever permit reading Amazon S3 buckets holding Protected Health Information (PHI), regardless of identity policies attached.",
                "question": "How should the security team enforce this non-bypassable ceiling across delegated roles?",
                "correct": "Attach an IAM Permissions Boundary explicitly omitting S3 PHI actions and enforce its attachment on every delegated role.",
                "distractors": [
                    ("Configure project managers read-only IAM permissions and route every role-creation ticket manually through centralized InfoSec staff.", "Centralized manual ticketing violates the delegated self-service mandate and creates severe deployment bottlenecks."),
                    ("Enable S3 Versioning and Object Lock across PHI buckets to restrict project managers from discovering bucket names.", "Versioning and Object Lock stop file overwrites and deletions; they neither restrict read actions nor stop delegated role creation."),
                    ("Configure Amazon GuardDuty to alert operations whenever any project manager edits an inline S3 identity policy.", "GuardDuty provides post-event security findings rather than preventing unauthorized S3 PHI permission delegation in real time.")
                ],
                "why": "Even if a project manager attaches `s3:*` inside an identity policy on a new role, the intersection with a Permissions Boundary that excludes S3 PHI bucket ARNs (or explicitly denies them) guarantees effective access stays blocked.",
                "summary": "IAM Permissions Boundaries block access to sensitive resources even when delegated builders grant broad identity policies.",
                "doc": "https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html",
                "cheat": ["Effective permissions = Identity Policy INTERSECT Permissions Boundary (unless resource policy explicitly differs for cross-account)."]
            },
            {
                "examSet": "set-3",
                "title": "Safely Delegating Sandbox Role Provisioning to Interns",
                "scenario": "Engineering teams allow summer interns to deploy prototype serverless microservices requiring custom IAM roles inside a shared dev AWS account. Security requires preventing interns from assigning AdministratorAccess or modifying existing boundary guardrails.",
                "question": "Which preventive control guarantees interns cannot escalate permissions beyond sandbox limits?",
                "correct": "Configure an IAM Permissions Boundary gating allowed services and deny interns from editing boundary policies or creating unbounded roles.",
                "distractors": [
                    ("Attach an IAM Policy granting AdministratorAccess to intern roles combined with an explicit Deny only on iam:DeleteUser.", "Explicitly denying DeleteUser leaves dozens of other escalation paths open (e.g., AttachUserPolicy, CreateAccessKey, Lambda deployment)."),
                    ("Configure Amazon Inspector vulnerability scans every night across the sandbox account to flag over-privileged roles.", "Amazon Inspector inspects OS/container CVEs and network reachability; it does not enforce preventive IAM policy boundaries."),
                    ("Configure AWS Trusted Advisor checks for IAM security risks and email weekly summary alerts to senior engineering directors.", "Trusted Advisor provides weekly best-practice alerts only and cannot block privilege escalation attempts at API call time.")
                ],
                "why": "Requiring the `iam:PermissionsBoundary` condition on `CreateRole` AND explicitly denying interns from modifying the boundary or creating roles without it eliminates privilege-escalation paths proactively.",
                "summary": "Combine mandatory Permissions Boundary enforcement with IAM denies on boundary modification to prevent sandbox privilege escalation.",
                "doc": "https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html",
                "cheat": ["Always deny modifying/detaching the boundary itself (iam:DeleteRolePermissionsBoundary, etc.) so delegated creators cannot remove guardrails!"]
            },
            {
                "examSet": "set-4",
                "title": "Evaluating Effective Permissions Across Boundaries and Policies",
                "scenario": "An IAM role carries an Identity-Based Policy allowing `s3:*`, `ec2:*`, and `dynamodb:*`, alongside a Permissions Boundary allowing `s3:GetObject` and `rds:*`. Developers observe DynamoDB calls fail even though no explicit Deny exists anywhere in either policy.",
                "question": "How should the IAM configuration be updated so the role can perform the required DynamoDB operations?",
                "correct": "Update the attached IAM Permissions Boundary to allow the required dynamodb:* actions so the boundary and identity policy intersect.",
                "distractors": [
                    ("Attach a second IAM Identity-Based Policy allowing AdministratorAccess directly to the role while keeping the current Permissions Boundary unchanged.", "Adding broader identity policies cannot widen effective permissions past the ceiling enforced by an attached Permissions Boundary."),
                    ("Configure an AWS KMS key policy granting kms:Decrypt on the DynamoDB table key directly to the IAM role without changing the boundary.", "KMS key authorization does not override an IAM Permissions Boundary intersection blocking dynamodb:* actions."),
                    ("Attach an AWS Organizations Service Control Policy allowing dynamodb:* at the account root OU while leaving the role Permissions Boundary intact.", "SCPs set account-level guardrails and never override a narrower Permissions Boundary attached directly to an IAM role.")
                ],
                "why": "In AWS IAM evaluation, when a Permissions Boundary is attached to an entity, an operation is permitted only if it is allowed by BOTH the identity-based policy AND the permissions boundary (logical AND / intersection).",
                "summary": "Effective IAM role permissions equal the intersection (logical AND) of the identity-based policy and the permissions boundary.",
                "doc": "https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html",
                "cheat": ["Evaluation chain: Explicit Deny -> SCP -> Resource/Identity intersection -> Permissions Boundary intersection -> Session Policy intersection."]
            }
        ]
    },
    {
        "id": 13,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS Organizations", "Service Control Policies", "AWS CloudTrail"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Enforcing Regional Sovereignty via AWS Organizations SCP",
                "scenario": "A European financial conglomerate governs 200 AWS member accounts using AWS Organizations. Data residency regulations prohibit provisioning compute or storage outside eu-west-1 and eu-central-1\u2014even by member account root users or Administrators.",
                "question": "Which governance control enforces this regional restriction across all 200 accounts with minimal overhead?",
                "correct": "Attach an Organizations Service Control Policy at the Root denying actions when aws:RequestedRegion is outside approved EU Regions.",
                "distractors": [
                    ("Create IAM Permissions Boundaries inside all 200 accounts and attach them manually to every local IAM user and role.", "Permissions Boundaries cannot restrict the member account root user and impose heavy maintenance across 200 separate AWS accounts."),
                    ("Deploy AWS Config rules across every Region worldwide to detect non-compliant launches and terminate them via AWS Lambda.", "AWS Config acts reactively after unauthorized resources launch, exposing temporary data residency breaches and extra charges."),
                    ("Use in to all 200 member accounts as root and delete default VPCs outside eu-west-1 and eu-central-1 across all corporate accounts.", "Deleting default VPCs neither prevents administrators from creating new VPCs nor restricts regional serverless services like S3 or DynamoDB.")
                ],
                "why": "AWS Organizations Service Control Policies (SCPs) act as organization-wide guardrails applying to all principals\u2014including member account root users. Evaluating `aws:RequestedRegion` proactively blocks unauthorized regional launches.",
                "summary": "Apply an AWS Organizations SCP evaluating aws:RequestedRegion to enforce regional sovereignty across all accounts (including root users).",
                "doc": "https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html",
                "cheat": ["SCPs restrict member account Administrators AND the member account root user.", "SCPs do NOT restrict the AWS Organizations management account itself."]
            },
            {
                "examSet": "set-2",
                "title": "OU-Scoped Sovereignty Restrictions with SCPs",
                "scenario": "A Canadian public-sector enterprise maintains separate Production, Finance, and Global Marketing Organizational Units (OUs) in commercial AWS Organizations. National compliance mandates that resources inside the Public Sector OU may operate exclusively inside ca-central-1, without blocking Marketing OUs from US regions.",
                "question": "Where and how should the administrator enforce this targeted geographical boundary?",
                "correct": "Attach an SCP denying non-global actions where aws:RequestedRegion != ca-central-1 directly to the Public Sector OU.",
                "distractors": [
                    ("Attach the ca-central-1 region restriction SCP onto the Organization Root node so every account inherits unified enforcement.", "Attaching the restriction at the Organization Root would break Global Marketing OU workloads running legitimately in US Regions."),
                    ("Update AWS IAM Identity Center permission sets for Public Sector engineers with a Deny condition on aws:RequestedRegion.", "IAM Identity Center policies fail to constrain local IAM users, service-linked roles, or member account root users inside that OU."),
                    ("Enable Amazon GuardDuty in ca-central-1 only so member accounts automatically lose API tokens inside unauthorized Regions.", "GuardDuty detects security threats; disabling or enabling it in a Region never blocks IAM resource provisioning elsewhere.")
                ],
                "why": "SCPs can target specific Organizational Units (OUs). Attaching the `aws:RequestedRegion` SCP to the Public Sector OU isolates compliance to its accounts while leaving sibling OUs unaffected.",
                "summary": "Apply region-restriction SCPs at the Organizational Unit (OU) level to enforce sovereignty rules without disrupting unrelated business units.",
                "doc": "https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples.html",
                "cheat": ["Attach SCPs at Organization Root, specific OU, or individual Account.", "OUs isolate compliance boundaries cleanly by department or regulation."]
            },
            {
                "examSet": "set-3",
                "title": "Protecting CloudTrail & Security Services with SCPs",
                "scenario": "A security audit discovers administrators in several AWS Organizations member accounts disabled AWS CloudTrail logging and stopped AWS Config recorders to lower monthly costs. The CISO forbids any user or administrator in member accounts from tampering with core security monitoring.",
                "question": "Which preventive control guarantees member accounts cannot disable CloudTrail or AWS Config?",
                "correct": "Attach an Organizations SCP at the Root explicitly denying cloudtrail:StopLogging, cloudtrail:DeleteTrail, and config:StopConfigurationRecorder.",
                "distractors": [
                    ("Attach inline IAM Deny policies blocking cloudtrail:StopLogging directly onto the root user inside every member account across all designated enterprise VPCs.", "IAM identity policies cannot attach to an AWS account root user; only Organizations SCPs constrain member account root users."),
                    ("Enable CloudTrail Log File Digest Validation and configure SNS email alerts whenever a logging configuration changes.", "Log file validation detects tampering after logs write, and SNS notifies post-event\u2014neither prevents an admin from stopping the trail."),
                    ("Attach an Amazon EventBridge rule to GuardDuty alerts that invokes Lambda to re-enable stopped CloudTrail trails.", "Automated reactive restarts leave security blind spots while logging is paused, and rogue admins could delete the Lambda rule itself.")
                ],
                "why": "Explicit Deny statements in an Organization Root SCP override all local Allow permissions\u2014including member account root credentials\u2014making it impossible for member accounts to stop CloudTrail or AWS Config.",
                "summary": "Use explicit Deny SCPs on actions like cloudtrail:StopLogging and config:StopConfigurationRecorder to protect centralized security tools.",
                "doc": "https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_security.html",
                "cheat": ["Protect security foundations via SCP: CloudTrail, Config, GuardDuty, S3 Account Public Access Block.", "Management account is immune to SCPs\u2014keep workloads out of it!"]
            },
            {
                "examSet": "set-4",
                "title": "Preserving Global Control-Plane Services in Regional SCPs",
                "scenario": "After applying a strict SCP denying all actions whenever `aws:RequestedRegion` is outside eu-west-1, engineers report that IAM user management, Route 53 DNS updates, and CloudFront distribution changes suddenly fail with AccessDenied errors.",
                "question": "How should the solutions architect revise the regional SCP to restore global control-plane functionality?",
                "correct": "Use a NotAction element inside the regional Deny SCP to exempt global services such as IAM, Route 53, and CloudFront.",
                "distractors": [
                    ("Configure us-east-1 inside the allowed aws:RequestedRegion list unconditionally for all regional Amazon EC2 and Amazon RDS deployments.", "Allowing us-east-1 globally opens full compute and data deployment in Virginia, violating European residency compliance rules."),
                    ("Switch the SCP strategy to an Allow-only list without attaching FullAWSAccess to member accounts across the Organization.", "Removing FullAWSAccess breaks explicit IAM inheritance unless an identical Allow statement duplicates permissions safely."),
                    ("Migrate all IAM and Route 53 administrative operations into private VPC Interface Endpoints inside eu-west-1.", "IAM, Route 53, and CloudFront control planes terminate globally in us-east-1; VPC endpoints do not move control-plane routing out of us-east-1.")
                ],
                "why": "Global AWS control-plane services (IAM, STS, Route 53, CloudFront, AWS Organizations, Billing) operate from the global us-east-1 control-plane endpoint. Regional SCPs must exempt them via `NotAction` so EU accounts can still administer IAM, DNS, and CDN controls.",
                "summary": "Regional aws:RequestedRegion SCPs must exclude global AWS control-plane services (such as IAM, Route 53, and CloudFront) using NotAction.",
                "doc": "https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html",
                "cheat": ["Global services execute in us-east-1 control plane -> Exempt them with NotAction inside aws:RequestedRegion SCPs."]
            }
        ]
    },
    {
        "id": 15,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS Security Hub", "Amazon GuardDuty", "AWS Organizations"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Centralized Security Findings Aggregation with Security Hub",
                "scenario": "A multinational financial firm operates hundreds of AWS accounts across multiple Regions via AWS Organizations. The CISO needs a unified dashboard aggregating and prioritizing alerts from GuardDuty, Inspector, and IAM Access Analyzer with event-driven remediation and minimal operational overhead.",
                "question": "Which architecture satisfies these security governance requirements with the least effort?",
                "correct": "Deploy AWS Security Hub with a delegated admin across Organizations and route findings via EventBridge to Lambda for remediation.",
                "distractors": [
                    ("Deploy an Amazon OpenSearch cluster running custom Python polling scripts every 15 minutes across all regional security APIs.", "Managing OpenSearch clusters and custom polling scripts adds heavy operational overhead and delays alert visibility."),
                    ("Route CloudWatch logs cross-account into a central S3 bucket and query findings daily with Amazon Athena SQL views.", "Athena batch queries on S3 logs provide retrospective reporting rather than live finding normalization, prioritization, and automated triggers."),
                    ("Attach an Organizations SCP forbidding member accounts from modifying CloudTrail or VPC Flow Log delivery configurations across accounts.", "SCPs establish preventive configuration guardrails; they do not aggregate, deduplicate, or remediate findings from GuardDuty or Inspector.")
                ],
                "why": "AWS Security Hub natively aggregates findings from GuardDuty, Inspector, Macie, and Access Analyzer into standardized AWS Security Finding Format (ASFF) via an Organizations delegated admin, publishing live events directly to EventBridge.",
                "summary": "AWS Security Hub centralizes multi-account security findings in ASFF format and emits events to EventBridge for automated remediation.",
                "doc": "https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html",
                "cheat": ["Security Hub aggregates GuardDuty, Inspector, Macie, IAM Access Analyzer, Firewall Manager.", "Format: ASFF (AWS Security Finding Format)."]
            },
            {
                "examSet": "set-2",
                "title": "Cross-Region CIS & AWS Security Benchmark Auditing",
                "scenario": "A healthcare SaaS provider must audit multi-region AWS resources continuously against the CIS AWS Foundations Benchmark and AWS Foundational Security Best Practices. Security engineers require a unified regional view highlighting non-compliant configurations across all active Regions.",
                "question": "Which solution fulfills these automated security posture standards with minimal configuration?",
                "correct": "Enable AWS Security Hub with cross-Region aggregation and enable the CIS AWS Foundations and AWS Foundational Security standards.",
                "distractors": [
                    ("Deploy dozens of custom AWS Config periodic rules across every Region with Systems Manager Automation calculating compliance scores.", "Authoring and maintaining custom Config rules for hundreds of CIS checks imposes heavy administrative overhead compared to built-in standards."),
                    ("Associate AWS WAF Web ACLs with Managed Rule Groups onto all Application Load Balancers across active Regions.", "AWS WAF inspects incoming HTTP application traffic rather than auditing account IAM, encryption, and network configuration posture."),
                    ("Enable Amazon GuardDuty in each Region and subscribe Amazon SNS email alerts for non-compliant resource inventories across accounts.", "GuardDuty analyzes threat telemetry (CloudTrail, DNS, VPC Flows) rather than evaluating configuration compliance against CIS benchmarks.")
                ],
                "why": "AWS Security Hub includes turnkey security standards (CIS AWS Foundations Benchmark, AWS Foundational Security Best Practices, PCI-DSS) and natively consolidates multi-Region findings into a single aggregation Region.",
                "summary": "AWS Security Hub runs automated CIS and AWS Best Practices posture checks and aggregates findings into one home Region.",
                "doc": "https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards.html",
                "cheat": ["Cross-Region aggregation designates one central Region to view global Security Hub posture.", "Built-in standards rely on AWS Config behind the scenes automatically."]
            },
            {
                "examSet": "set-3",
                "title": "Normalizing Security Findings into ASFF for SIEM Ingestion",
                "scenario": "A fintech enterprise uses GuardDuty, Macie, and Inspector across its cloud estate. Findings from all three tools must be normalized into one uniform JSON schema automatically and streamed in near-real time into an external third-party SIEM platform.",
                "question": "How should the solutions architect normalize and stream findings with the least custom parsing code?",
                "correct": "Route findings into AWS Security Hub for ASFF normalization and forward EventBridge events via Amazon Data Firehose to the SIEM.",
                "distractors": [
                    ("Route each service's native logs separately into S3 and build an AWS Lambda parser rewriting schemas before SIEM delivery.", "Writing and updating custom JSON parsers across multiple security services introduces fragile code maintenance and schema drift."),
                    ("Deploy AWS Network Firewall in public subnets and stream Suricata stateful inspection logs straight to the external SIEM.", "Network Firewall inspects VPC network packets rather than collecting vulnerability, PII, or IAM threat findings from Inspector or Macie."),
                    ("Route alerts to SQS FIFO queues per AWS account and configure the external SIEM to poll every account over public APIs.", "Polling independent SQS queues per account scales poorly, leaves alerts un-normalized, and increases integration complexity.")
                ],
                "why": "Security Hub converts findings from diverse AWS and partner security tools into the standardized AWS Security Finding Format (ASFF), enabling EventBridge + Data Firehose to stream uniform events into third-party SIEMs codelessly.",
                "summary": "AWS Security Hub normalizes multi-tool security alerts into ASFF format for seamless EventBridge-to-SIEM streaming.",
                "doc": "https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-format.html",
                "cheat": ["ASFF (AWS Security Finding Format) removes custom ETL parsing across GuardDuty, Macie, and Inspector."]
            },
            {
                "examSet": "set-4",
                "title": "Automated Security Hub Remediation of Public S3 Buckets",
                "scenario": "A 50-account enterprise requires near-instant automated remediation when any member account creates or opens a publicly accessible S3 bucket. As soon as Security Hub flags the violation, S3 Block Public Access must be enforced immediately without manual ticket handling.",
                "question": "Which architecture implements real-time automated remediation of public S3 findings?",
                "correct": "Route Security Hub public-S3 findings via EventBridge to an SSM Automation runbook or Lambda.",
                "distractors": [
                    ("Schedule an AWS Lambda function every 5 minutes via EventBridge cron to poll GetBucketAcl across every Amazon S3 bucket.", "Scheduled API polling introduces up to 5-minute remediation gaps and hits S3 API rate limits across large bucket counts."),
                    ("Configure Amazon Athena queries on CloudTrail Lake notifying account root owners by Amazon SNS for manual ACL correction.", "Requiring manual root intervention slows response times, violates root security best practices, and fails full automation."),
                    ("Apply an Organizations SCP denying s3:PutBucketPolicy entirely across all member IAM roles in the organization.", "Denying s3:PutBucketPolicy altogether breaks legitimate application updates and leaves pre-existing public buckets exposed.")
                ],
                "why": "Security Hub publishes every finding to Amazon EventBridge automatically. An EventBridge rule matching Security Hub control findings triggers a Systems Manager Automation runbook or Lambda function within seconds to block public access.",
                "summary": "Pair AWS Security Hub with Amazon EventBridge and SSM Automation or Lambda for automated real-time security remediation.",
                "doc": "https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-cwe-integration.html",
                "cheat": ["Pattern: Security Hub Finding -> EventBridge Rule -> Systems Manager Automation / Lambda target."]
            }
        ]
    },
    {
        "id": 16,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS WAF", "AWS Network Firewall", "Amazon CloudFront", "Application Load Balancer"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Blocking SQL Injection Attacks Inline with AWS WAF",
                "scenario": "A financial news website hosted on EC2 instances behind an Application Load Balancer fails a penetration test showing search query parameters are vulnerable to SQL injection (SQLi). Engineering needs two weeks to refactor SQL bindings, requiring immediate inline protection today.",
                "question": "Which security control mitigates SQL injection vulnerabilities immediately with zero application changes?",
                "correct": "Associate an AWS WAF Web ACL with the ALB and turn on the AWS Managed Rules Core Rule Set and SQL database rule group.",
                "distractors": [
                    ("Enable Amazon GuardDuty in the Amazon VPC and monitor VPC Flow Logs for anomalous SQL database query strings.", "GuardDuty analyzes network and API metadata asynchronously; it does not inspect HTTP URL query payloads or block attacks inline."),
                    ("Configure Amazon Inspector to scan running EC2 instances continuously and terminate any instance showing OS vulnerabilities.", "Terminating EC2 instances degrades uptime without inspecting incoming HTTP request query strings for SQLi exploits."),
                    ("Deploy an AWS Network Firewall inline inside public subnets with Layer 4 TCP stateful rules dropping search requests.", "Network Firewall handles Layer 3/4 network inspection and cannot reliably parse HTTP encoding variants like dedicated Layer 7 AWS WAF SQLi rules.")
                ],
                "why": "Associating an AWS WAF Web ACL directly onto the Application Load Balancer with AWS Managed Rules (`AWSManagedRulesSQLiRuleSet` and Core Rule Set) drops HTTP SQLi payloads at the load balancer before they reach EC2.",
                "summary": "AWS WAF Managed Rule Groups (SQL database + Common Rule Set) block SQL injection requests inline at ALB, API Gateway, or CloudFront.",
                "doc": "https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-list.html",
                "cheat": ["SQL database rule group (AWSManagedRulesSQLiRuleSet) blocks SQLi patterns.", "Supports ALB, CloudFront, API Gateway, AppSync, Cognito, Verified Access."]
            },
            {
                "examSet": "set-2",
                "title": "Centralized Egress Domain Filtering & IPS with AWS Network Firewall",
                "scenario": "A regulated bank operates 30 spoke VPCs connected to a central AWS Transit Gateway. Compliance mandates inspecting all outbound internet-bound TLS/TCP traffic through a centralized Inspection VPC, enforcing stateful FQDN domain allowlists (e.g., `*.partnerbank.com`) and Suricata intrusion prevention rules with high availability.",
                "question": "Which managed AWS networking firewall architecture satisfies centralized stateful domain filtering and IPS across all spoke VPCs?",
                "correct": "Deploy AWS Network Firewall in a centralized Inspection VPC attached to Transit Gateway with stateful Suricata and FQDN rules.",
                "distractors": [
                    ("Associate an AWS WAF Web ACL directly onto the AWS Transit Gateway attachment to block unauthorized outbound domain names.", "AWS WAF inspects inbound Layer 7 HTTP endpoints (CloudFront, ALB, API Gateway) and cannot attach to Transit Gateway or inspect arbitrary outbound VPC flows."),
                    ("Configure VPC Network ACLs across every spoke VPC subnet to filter outbound HTTPS requests by partner FQDN wildcard domain names.", "Network ACLs are stateless Layer 3/4 IP-CIDR filters only and cannot resolve or inspect dynamic TLS SNI or HTTP Host FQDN domain names."),
                    ("Enable Amazon GuardDuty DNS protection across all spoke VPCs to drop unauthorized outbound TLS sessions inline.", "GuardDuty generates threat alerts asynchronously from DNS/Flow logs rather than blocking unauthorized outbound connections inline.")
                ],
                "why": "AWS Network Firewall deploys managed, auto-scaling stateful Layer 3–7 firewall endpoints inside an Inspection VPC (backed by Gateway Load Balancer under the hood), supporting TLS SNI / HTTP Host FQDN domain allowlists and Suricata-compatible IPS signatures centrally via Transit Gateway.",
                "summary": "Use AWS Network Firewall inside a Transit Gateway Inspection VPC for centralized stateful FQDN filtering and Suricata IPS.",
                "doc": "https://docs.aws.amazon.com/network-firewall/latest/developerguide/what-is-aws-network-firewall.html",
                "cheat": ["AWS Network Firewall: Stateful VPC L3–L7 filtering, FQDN allow/deny (TLS SNI/HTTP Host), Suricata IPS rules, TGW Inspection VPC."]
            },
            {
                "examSet": "set-3",
                "title": "OWASP Baseline + Geographic Origin Filtering in AWS WAF",
                "scenario": "An online banking portal operating solely in North America suffers both OWASP Top 10 automated vulnerability probes and brute-force traffic from countries where the bank holds no customers. Management requires unified OWASP filtering plus country-level request blocking.",
                "question": "Which AWS WAF configuration implements baseline OWASP protection and geographic blocking cleanly?",
                "correct": "Configure a Web ACL enabling the Common Rule Set, Known Bad Inputs, and a Geographic Match statement blocking disallowed countries.",
                "distractors": [
                    ("Configure Amazon Route 53 Geolocation DNS records returning NXDOMAIN for disallowed countries outside North America.", "Attackers can still bypass DNS directly by hitting load balancer IPs or using public DNS resolvers located inside allowed countries."),
                    ("Deploy custom Lambda@Edge functions checking MaxMind IP databases and inspecting request JSON inputs globally across all active enterprise Regions.", "Maintaining custom Lambda@Edge code and IP databases creates heavy operational burden and costs compared to managed AWS WAF rules."),
                    ("Enable Network ACL rules on ALB public subnets explicitly denying external consumer ISP IP address blocks worldwide.", "Maintained NACL rule limits (max 20-40 rules) cannot track dynamic national IP ranges globally without hitting rule quotas immediately.")
                ],
                "why": "AWS WAF combines managed OWASP rule groups (Core Rule Set + Known Bad Inputs) with a built-in Geographic Match rule evaluating client source IP countries inline inside one Web ACL.",
                "summary": "AWS WAF supports Geographic Match rules alongside Managed Rule Groups to filter both OWASP exploits and unauthorized countries.",
                "doc": "https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-type-geo-match.html",
                "cheat": ["WAF Geo Match: Evaluates country from client IP (or custom X-Forwarded-For IP header)."]
            },
            {
                "examSet": "set-4",
                "title": "Edge Placement of AWS WAF for Earliest Attack Mitigation",
                "scenario": "A global gaming platform serves APIs through Amazon CloudFront in front of Application Load Balancers in two Regions. Malicious actors transmit malformed HTTP headers crashing backend nodes. Architects want AWS WAF to drop malformed requests closest to attackers to reduce origin load.",
                "question": "Where should the AWS WAF Web ACL be attached to drop malicious requests closest to clients?",
                "correct": "Associate the AWS WAF Web ACL directly with the Amazon CloudFront distribution rather than solely on regional load balancers.",
                "distractors": [
                    ("Attach the Web ACL exclusively on each regional Application Load Balancer with custom CloudFront origin secret headers.", "Inspecting only at regional ALBs wastes CloudFront bandwidth, still consumes origin ALB capacity, and multiplies regional ACL management."),
                    ("Deploy AWS WAF onto an AWS Transit Gateway inspection VPC inspecting all inbound public ingress packets centrally.", "AWS WAF cannot attach directly to AWS Transit Gateway; it integrates with CloudFront, ALB, API Gateway, AppSync, or Cognito."),
                    ("Associate the Web ACL directly with Amazon EC2 target instance ENIs inside private subnets to isolate origin hosts.", "AWS WAF is a managed perimeter service that cannot attach to EC2 instance network interfaces.")
                ],
                "why": "Deploying a CloudFront-scoped AWS WAF Web ACL runs inspection across global AWS edge locations, dropping malicious requests before they traverse the internet to regional Application Load Balancers.",
                "summary": "Attach AWS WAF directly to Amazon CloudFront to filter malicious HTTP attacks globally at AWS edge locations.",
                "doc": "https://docs.aws.amazon.com/waf/latest/developerguide/cloudfront-features.html",
                "cheat": ["Global AWS WAF ACL (us-east-1) -> CloudFront edge POPs.", "Regional AWS WAF ACL -> ALB, API Gateway, AppSync, Cognito."]
            }
        ]
    },
    {
        "id": 17,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon Cognito", "AWS IAM", "Security"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Cognito User Pools and Identity Pools for Mobile S3 Uploads",
                "scenario": "A mobile ridesharing app needs customer sign-up, password reset, and Google/Apple login. After authenticating, drivers must obtain temporary scoped AWS credentials allowing direct photo uploads exclusively to their personal Amazon S3 prefix.",
                "question": "Which AWS authentication and authorization combination satisfies both social login and scoped S3 access?",
                "correct": "Use an Amazon Cognito User Pool for login/social federation and a Cognito Identity Pool to issue scoped temporary IAM tokens.",
                "distractors": [
                    ("Provision an individual IAM user with static access keys for each registered driver saved inside the mobile app storage.", "Creating millions of IAM users hits hard AWS IAM account quotas and storing long-term access keys on mobile phones poses critical risk."),
                    ("Use an Amazon Cognito Identity Pool alone to store driver passwords, manage sign-up emails, and enforce SAML workflows.", "Cognito Identity Pools do not host user directories, registration flows, or password recovery; those belong to Cognito User Pools."),
                    ("Deploy AWS IAM Identity Center with corporate federation so mobile drivers authenticate through employee portals.", "IAM Identity Center targets corporate workforce employees accessing AWS consoles and internal tools rather than public mobile consumer apps.")
                ],
                "why": "Amazon Cognito User Pools handle consumer sign-up, login, and OIDC/social federation returning JWTs, while Cognito Identity Pools exchange those JWTs for temporary AWS STS credentials scoped to `${cognito-identity.amazonaws.com:sub}` S3 prefixes.",
                "summary": "Pair Cognito User Pools (authentication/JWTs) with Cognito Identity Pools (temporary AWS STS credentials for direct S3/DynamoDB access).",
                "doc": "https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html",
                "cheat": ["User Pool = Authentication (directory, sign-in, OIDC/SAML -> JWT).", "Identity Pool = Authorization (exchanges tokens -> AWS STS IAM credentials)."]
            },
            {
                "examSet": "set-2",
                "title": "Enterprise SAML 2.0 Web SaaS Federation with Cognito User Pools",
                "scenario": "A B2B web SaaS platform needs customer tenant employees to sign in via corporate SAML 2.0 federation (Microsoft Entra ID / Okta) and obtain standard JWTs to authorize calls against an Amazon API Gateway REST API.",
                "question": "Which Amazon Cognito setup fulfills SAML federation and REST API authorization cleanly?",
                "correct": "Configure an Amazon Cognito User Pool with SAML 2.0 identity provider federation paired with a Cognito API Gateway Authorizer.",
                "distractors": [
                    ("Provision an Amazon Cognito Identity Pool directly connected to API Gateway IAM authorizers without any User Pool.", "While Identity Pools accept SAML directly, issuing JWTs for standard OIDC/Cognito Authorizers on API Gateway requires a Cognito User Pool."),
                    ("Deploy EC2 proxy instances running open-source LDAP services issuing custom proprietary bearer tokens to API Gateway across accounts.", "Managing self-hosted LDAP clusters and custom token validators adds heavy compute upkeep over serverless Cognito User Pools."),
                    ("Configure enterprise tenants to deploy AWS Direct Connect into the SaaS VPC so API Gateway trusts private IP ranges.", "Private network connectivity does not establish user identity or per-user OAuth/JWT authorization claims on REST APIs.")
                ],
                "why": "Amazon Cognito User Pools natively federate external SAML 2.0 and OIDC corporate identity providers, minting standard OIDC JWT tokens verified directly by an API Gateway Cognito Authorizer.",
                "summary": "Cognito User Pools support SAML 2.0 enterprise IdP federation and integrate seamlessly with API Gateway Cognito Authorizers.",
                "doc": "https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-saml-idp.html",
                "cheat": ["API Gateway supports Cognito User Pool Authorizers natively using Bearer JWT ID/Access tokens."]
            },
            {
                "examSet": "set-3",
                "title": "Guest Access Transitioning to Authenticated Profiles",
                "scenario": "A mobile gaming app allows anonymous guest players to save match progress in DynamoDB before registering. Once a guest creates a permanent account using Apple Sign-In, all existing guest DynamoDB progress must stay associated seamlessly with their identity.",
                "question": "Which Amazon Cognito feature supports unauthenticated guest play with seamless upgrade to permanent accounts?",
                "correct": "Configure unauthenticated access inside a Cognito Identity Pool and link the guest identity to the authenticated User Pool token.",
                "distractors": [
                    ("Create shared default IAM user keys embedded inside the mobile app binary for anonymous guest sessions before registration.", "Shipping hardcoded IAM user keys inside mobile app code invites immediate extraction and compromise across the AWS account."),
                    ("Create temporary Cognito User Pool accounts using random emails before login and delete them on Apple Sign-In registration.", "Fake auto-generated accounts clutter user pools with orphan records and lose original identity IDs during third-party sign-in."),
                    ("Store anonymous guest data in public S3 objects tagged with device MAC addresses prior to user account migration.", "Exposing unauthenticated public S3 buckets creates data privacy leaks and fails mobile identity portability across OS versions.")
                ],
                "why": "Cognito Identity Pools support unauthenticated guest identities generating an `IdentityId`. When the player authenticates via a User Pool login, the same `IdentityId` transitions seamlessly into an authenticated identity without losing mapped data.",
                "summary": "Cognito Identity Pools allow unauthenticated guest identities that merge smoothly when users later sign in with a User Pool.",
                "doc": "https://docs.aws.amazon.com/cognito/latest/developerguide/identity-pools.html",
                "cheat": ["Guest Identity -> Cognito Identity Pool unauthenticated role -> Preserved IdentityId on sign-up."]
            },
            {
                "examSet": "set-4",
                "title": "Adaptive Risk-Based MFA Against Credential Stuffing",
                "scenario": "An online consumer portal protected by Amazon Cognito User Pools suffers automated credential-stuffing login attempts from compromised password lists. Security wants to challenge suspicious login attempts with MFA automatically without prompting trusted returning users on every login.",
                "question": "Which Amazon Cognito feature enforces automated risk-based authentication challenges?",
                "correct": "Deploy Amazon Cognito Threat Protection (Advanced Security Features) with adaptive authentication triggered on anomalous risk scores.",
                "distractors": [
                    ("Enable SMS MFA on Mandatory mode globally across every user inside the Cognito User Pool directory settings.", "Mandatory MFA prompts even low-risk trusted sessions every single login, failing the smooth UX requirement for returning users."),
                    ("Configure an Amazon EventBridge rule analyzing CloudTrail console sign-in logs hourly and resetting compromised passwords.", "CloudTrail tracks AWS IAM console logins rather than end-user application authentications inside Cognito User Pools."),
                    ("Attach an AWS WAF SQLi rule group directly onto the Cognito User Pool API endpoint to reject credential stuffing.", "While AWS WAF can protect Cognito User Pools against brute-force IP floods, adaptive risk scoring and compromised-credential checks reside inside Cognito Threat Protection.")
                ],
                "why": "Amazon Cognito Threat Protection (formerly Advanced Security Features) evaluates login risk signals (device changes, anomalous IPs, known compromised credentials) and dynamically challenges suspicious attempts with MFA or blocks them.",
                "summary": "Amazon Cognito Threat Protection evaluates sign-in risk in real time to enforce adaptive MFA on suspicious logins.",
                "doc": "https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html",
                "cheat": ["Cognito Threat Protection: Adaptive Auth (risk-based MFA) + Compromised Credential checks."]
            }
        ]
    },
    {
        "id": 18,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon GuardDuty", "AWS Organizations", "Amazon EventBridge"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Agentless Threat Detection with Amazon GuardDuty",
                "scenario": "A fintech firm requires continuous threat detection across 50 AWS accounts to spot cryptocurrency mining EC2 traffic, DNS exfiltration, and unusual IAM API behavior from unrecognized geolocations\u2014without deploying or maintaining third-party security agents on EC2 instances.",
                "question": "Which AWS security service delivers this agentless behavioral threat detection?",
                "correct": "Deploy Amazon GuardDuty across all accounts to analyze CloudTrail events, VPC Flow Logs, and DNS logs continuously.",
                "distractors": [
                    ("Deploy the unified Amazon CloudWatch Agent across EC2 instances and define CloudWatch alarms on CPU and network spikes.", "The CloudWatch Agent requires host agent management and cannot correlate DNS queries or VPC Flow Logs against global threat intelligence."),
                    ("Run Amazon Inspector assessments across all accounts to capture malicious network traffic patterns.", "Amazon Inspector checks installed software CVEs and network port exposure rather than behavioral DNS or CloudTrail threat activity."),
                    ("Deploy AWS Config rules evaluating EC2 security groups hourly to detect outbound connections toward crypto mining pools.", "AWS Config tracks static resource configuration snapshots rather than monitoring real-time outbound socket flows or DNS resolutions.")
                ],
                "why": "Amazon GuardDuty is a completely agentless service that ingests AWS CloudTrail management/S3 logs, VPC Flow Logs, and Route 53 DNS logs directly on the AWS control plane using machine learning and threat intelligence.",
                "summary": "Amazon GuardDuty provides agentless threat detection by continuously analyzing CloudTrail, VPC Flow Logs, and DNS logs.",
                "doc": "https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html",
                "cheat": ["GuardDuty = Agentless threat detection (ML + Threat Intel).", "Reads CloudTrail, VPC Flow Logs, DNS logs automatically\u2014zero manual log setup needed!"]
            },
            {
                "examSet": "set-2",
                "title": "Kubernetes Audit & Runtime Protection in GuardDuty",
                "scenario": "A platform team runs containerized microservices on Amazon EKS across multi-AZ clusters. Security operations must detect suspicious privileged container escapes, malicious runtime binaries inside pods, and anomalous Kubernetes API commands originating from unexpected IPs.",
                "question": "Which managed AWS security capability detects Kubernetes audit anomalies and container runtime threats?",
                "correct": "Enable Amazon GuardDuty EKS Protection with both Kubernetes Audit Log Monitoring and EKS Runtime Monitoring enabled.",
                "distractors": [
                    ("Associate an AWS WAF Web ACL directly onto the EKS Kubernetes API server endpoint to block privileged pods.", "AWS WAF inspects HTTP web application traffic (SQLi/XSS), not internal Kubernetes RBAC audit trails or Linux kernel syscalls."),
                    ("Configure Amazon Inspector ECR scanning alone so newly pushed Docker container images receive static CVE assessments.", "Static ECR image scanning evaluates known software CVEs at push/rest time, missing active runtime process exploits inside running pods."),
                    ("Route EKS node /var/log messages into Amazon S3 Glacier Flexible Retrieval and review weekly Athena query extracts.", "Archiving raw syslog files into Glacier prevents real-time detection of active container escapes or privileged API intrusions.")
                ],
                "why": "GuardDuty EKS Protection analyzes Kubernetes audit logs automatically (agentless) to flag anomalous API calls and uses lightweight managed EKS Runtime Monitoring to detect runtime malware and privilege escalation inside containers.",
                "summary": "GuardDuty EKS Protection combines Kubernetes audit log analytics with EKS runtime monitoring for container threat detection.",
                "doc": "https://docs.aws.amazon.com/guardduty/latest/ug/eks-protection.html",
                "cheat": ["GuardDuty EKS Audit Monitoring: Agentless control-plane log analysis.", "GuardDuty Runtime Monitoring: Detects live threats inside containers/EC2."]
            },
            {
                "examSet": "set-3",
                "title": "Automated Quarantine Remediation on GuardDuty Findings",
                "scenario": "A security operations center wants immediate automated containment whenever Amazon GuardDuty reports an EC2 instance communicating with a known command-and-control server. The remediation must isolate the instance network immediately while preserving memory and disk for forensic analysis.",
                "question": "Which event-driven architecture isolates compromised EC2 instances automatically without destroying forensic evidence?",
                "correct": "Route GuardDuty findings through EventBridge to an AWS Lambda function swapping the instance into a restrictive quarantine Security Group.",
                "distractors": [
                    ("Configure an Amazon EC2 Auto Scaling alarm targeting GuardDuty alerts to terminate and replace infected instances immediately.", "Terminating infected EC2 instances immediately destroys volatile memory and root volume forensic evidence needed for root-cause investigation."),
                    ("Run an AWS Config rule hourly to detach the EC2 instance IAM profile once GuardDuty alerts reach High severity.", "Detaching IAM roles stops AWS API calls, but leaves network C2 sockets open, and hourly polling creates dangerous quarantine delays."),
                    ("Update VPC Subnet Network ACLs manually when SNS emails arrive from GuardDuty to drop all traffic inside that subnet.", "Denying traffic on the entire subnet Network ACL breaks healthy neighboring workloads and introduces slow manual response.")
                ],
                "why": "Routing GuardDuty findings from EventBridge to Lambda allows replacing the instance's Security Group with an isolated empty-ingress/empty-egress forensic SG within seconds\u2014severing network access while keeping RAM and EBS intact.",
                "summary": "Integrate GuardDuty with EventBridge and Lambda to swap compromised instances into a quarantine Security Group immediately.",
                "doc": "https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_cloudwatch.html",
                "cheat": ["Quarantine best practice: Replace Security Group (cuts network) + Take EBS snapshot; avoid terminating before forensics!"]
            },
            {
                "examSet": "set-4",
                "title": "Multi-Account GuardDuty Administration via Organizations",
                "scenario": "A healthcare group continuously spins up new AWS accounts under AWS Organizations. Security operations needs GuardDuty findings across every existing and newly added account consolidated into a single centralized security account without running manual enrollment scripts.",
                "question": "Which administrative model automates multi-account GuardDuty governance across Organizations?",
                "correct": "Designate a GuardDuty delegated administrator in Organizations with Auto-enable turned on.",
                "distractors": [
                    ("Create cross-account SNS topics inside every member account forwarding daily email digests toward the security inbox.", "Cross-account SNS emails lack automated new-account enrollment, deduplication, and centralized suppression filtering."),
                    ("Run Terraform pipelines nightly from the management account using root credentials to accept member GuardDuty invitations.", "Delegating administration avoids management-account workloads and Auto-enable handles newly provisioned accounts without root scripts."),
                    ("Route GuardDuty findings into individual S3 buckets per account and merge JSON logs monthly using AWS Glue.", "Batch merging in S3 introduces weeks of visibility latency and fails native GuardDuty console administration.")
                ],
                "why": "Delegating GuardDuty administration inside AWS Organizations empowers a dedicated Security account to collect findings across all accounts and automatically enroll future member accounts (`Auto-enable`).",
                "summary": "Designate a GuardDuty delegated administrator with Auto-enable in AWS Organizations for hands-free multi-account threat visibility.",
                "doc": "https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_organizations.html",
                "cheat": ["Organizations Delegated Admin + Auto-enable keeps GuardDuty active on every new member account automatically."]
            }
        ]
    },
    {
        "id": 19,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon Macie", "Amazon S3", "Data Privacy"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Automated PII Discovery in Unstructured S3 Objects",
                "scenario": "An insurer holds hundreds of terabytes of PDF customer policy scans and insurance claim attachments in Amazon S3. Data governance teams must automatically discover and classify sensitive PII\u2014such as passport IDs and credit card numbers\u2014across buckets to meet GDPR rules.",
                "question": "Which managed AWS service automates sensitive PII discovery across unstructured S3 files?",
                "correct": "Deploy Amazon Macie across the target S3 buckets and configure sensitive data discovery jobs to identify and report PII.",
                "distractors": [
                    ("Schedule Amazon Athena SQL regex queries daily across raw PDF files and scanned images stored in the S3 buckets.", "Amazon Athena queries structured tabular formats (Parquet, CSV, JSON) and cannot inspect binary PDF documents or images for PII."),
                    ("Run AWS Glue Crawlers over all claim buckets to tag columns containing PII keywords automatically in the Data Catalog across accounts.", "Glue Crawlers infer structural schemas on structured datasets; they do not classify unstructured text documents for passports or credit cards."),
                    ("Enable Amazon GuardDuty S3 Protection to inspect uploaded claim files for credit card digits and passport formats.", "GuardDuty S3 Protection monitors S3 CloudTrail access patterns (e.g., unusual downloads) rather than inspecting internal file contents.")
                ],
                "why": "Amazon Macie leverages machine learning and managed data identifiers to inspect unstructured and structured files in S3 (including PDFs, DOCX, CSV, and Parquet) for sensitive data like credit cards, passports, and SSNs.",
                "summary": "Amazon Macie uses machine learning and pattern matching to automatically discover and classify PII across Amazon S3 buckets.",
                "doc": "https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html",
                "cheat": ["Macie discovers PII/financial/credentials inside S3 objects automatically.", "GuardDuty monitors S3 access anomalies\u2014NOT file content!"]
            },
            {
                "examSet": "set-2",
                "title": "Real-Time Alerting on Unintended Sensitive Data Uploads",
                "scenario": "A retail bank must detect rapidly whenever employees upload files containing unencrypted social security numbers (SSNs) into shared S3 buckets and notify compliance officers within minutes via automated messaging.",
                "question": "Which notification integration delivers automated alerts as soon as Macie flags sensitive data?",
                "correct": "Configure Automated Sensitive Data Discovery in Amazon Macie and create an EventBridge rule routing Macie findings to SNS.",
                "distractors": [
                    ("Attach Amazon SNS directly onto S3 ObjectCreated events so compliance officers open and inspect every new upload manually.", "Notifying officers on every upload creates immense manual work and fails to identify whether objects actually contain SSNs."),
                    ("Run an AWS Lambda regex script via S3 triggers across 50 GB archive objects and alert Amazon SQS on matches.", "Lambda timeouts (15 min) and 10 GB memory limits fail on massive archive files and custom regex scripts increase maintenance."),
                    ("Configure AWS Security Hub alone without Amazon Macie to parse S3 file bodies continuously for tax identification patterns.", "Security Hub aggregates findings sent by Amazon Macie; it does not inspect S3 object contents directly by itself.")
                ],
                "why": "Amazon Macie runs continuous automated sensitive data discovery across S3 buckets and emits every finding natively to Amazon EventBridge, which immediately triggers Amazon SNS notifications.",
                "summary": "Pair Amazon Macie sensitive data discovery with EventBridge and Amazon SNS to alert compliance teams immediately upon PII exposure.",
                "doc": "https://docs.aws.amazon.com/macie/latest/user/findings-monitor-eventbridge.html",
                "cheat": ["Macie -> EventBridge -> SNS / Lambda remediation workflow."]
            },
            {
                "examSet": "set-3",
                "title": "Custom Regular-Expression Data Identifiers in Amazon Macie",
                "scenario": "A hospital group uses Amazon Macie to detect standard HIPAA health data in S3. The security team also needs to detect proprietary 10-digit patient hospital record numbers prefixed with 'MRN-' whenever they appear near diagnosis terms.",
                "question": "Which Amazon Macie capability detects custom proprietary organization identifiers?",
                "correct": "Create a Macie Custom Data Identifier supplying the MRN regex pattern alongside proximity keywords and maximum match distance.",
                "distractors": [
                    ("Use a feature request to AWS Support requesting the hospital format be added inside Macie Managed Data Identifiers.", "Organizations define proprietary regex formats directly using Macie Custom Data Identifiers without waiting on AWS service releases."),
                    ("Attach the MRN regex string as an Amazon S3 bucket object tag so Macie scans matching objects.", "Object tags classify metadata; they do not inspect document text inside files for proprietary regex patterns."),
                    ("Create a custom Amazon Comprehend custom classification model instead of Macie because Macie lacks regex support.", "Amazon Macie natively supports regular expressions, keyword proximity, and ignore-word filters through Custom Data Identifiers.")
                ],
                "why": "Amazon Macie Custom Data Identifiers let teams pair regular expressions (`MRN-[0-9]{10}`), surrounding context keywords, and ignore lists to minimize false positives for internal proprietary IDs.",
                "summary": "Amazon Macie Custom Data Identifiers use regex patterns and proximity keywords to classify proprietary internal sensitive formats.",
                "doc": "https://docs.aws.amazon.com/macie/latest/user/custom-data-identifiers.html",
                "cheat": ["Managed Data Identifiers: Built-in SSNs, AWS keys, Credit Cards.", "Custom Data Identifiers: Your own regex + proximity keywords."]
            },
            {
                "examSet": "set-4",
                "title": "Multi-Account S3 Bucket Security Posture Inventory in Macie",
                "scenario": "An enterprise CISO needs a centralized dashboard across 40 AWS Organizations accounts evaluating every S3 bucket's security posture: public access settings, default encryption usage, and external cross-account sharing without incurring per-GB object scanning fees yet.",
                "question": "Which AWS capability furnishes this centralized S3 security inventory assessment automatically?",
                "correct": "Activate Amazon Macie via delegated admin and inspect its S3 Bucket Inventory and Policy findings.",
                "distractors": [
                    ("Run Macie full-bucket sensitive content classification jobs across every petabyte across all 40 AWS accounts.", "Running full object-scanning discovery jobs incurs per-GB inspection costs unnecessarily when only bucket-level posture evaluation is needed."),
                    ("Query AWS Config S3 managed rules across all 40 member accounts and combine outputs using custom AWS Lambda scripts.", "Writing custom AWS Config aggregators and parsing scripts duplicates Macie's turnkey multi-account S3 security posture inventory."),
                    ("Create custom AWS CloudTrail Lake queries scanning historical S3 PutBucketAcl calls from the previous 12 months.", "Historical API logs cannot determine current cumulative bucket state cleanly if buckets were created prior to CloudTrail activation.")
                ],
                "why": "Enabling Amazon Macie automatically maintains a continuous S3 bucket inventory across Organizations evaluating public exposure, encryption settings, and replication sharing at zero content-scanning cost (Macie provides a 30-day free trial plus low bucket-inventory pricing).",
                "summary": "Amazon Macie continuously evaluates S3 bucket encryption, public exposure, and cross-account access across AWS Organizations.",
                "doc": "https://docs.aws.amazon.com/macie/latest/user/discovery-as-service.html",
                "cheat": ["Macie includes automated S3 bucket posture inventory + policy findings even before running content scanning jobs."]
            }
        ]
    },
    {
        "id": 20,
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon Inspector", "AWS Systems Manager", "Amazon ECR"],
        "variants": [
            {
                "examSet": "set-1",
                "title": "Continuous EC2 & ECR Vulnerability Scanning with Amazon Inspector",
                "scenario": "A DevOps organization manages hundreds of EC2 instances and container images inside Amazon ECR. Compliance mandates continuous automated CVE software vulnerability detection and unintended network exposure scanning whenever packages change or new container tags push.",
                "question": "Which managed AWS service provides continuous vulnerability scanning with the least overhead?",
                "correct": "Deploy Amazon Inspector across Organizations to scan EC2 instances (via SSM Agent) and ECR container images continuously.",
                "distractors": [
                    ("Configure AWS Systems Manager Patch Manager solely to inventory installed OS packages and detect network port exposure across member accounts.", "SSM Patch Manager automates applying patches; it lacks CVE scoring across ECR container repositories and EC2 network reachability analysis."),
                    ("Run an EC2 security scanner executing nightly nmap scans across every VPC subnet and parsing XML outputs via Lambda.", "Self-managed network scanners miss internal OS/package CVEs, require server maintenance, and cannot scan dormant ECR images."),
                    ("Configure Amazon GuardDuty Malware Protection across accounts to identify vulnerable RPM and DEB packages inside running Linux servers.", "GuardDuty Malware Protection scans EBS volumes for malware/trojans rather than evaluating OS package CVEs or ECR image layers.")
                ],
                "why": "Amazon Inspector continuously monitors EC2 instances (via the existing SSM Agent), Amazon ECR container images, and AWS Lambda functions against updated CVE databases and network reachability paths automatically.",
                "summary": "Amazon Inspector continuously scans EC2 instances, ECR images, and Lambda functions for CVEs and unintended network exposure.",
                "doc": "https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html",
                "cheat": ["Amazon Inspector = Continuous CVE + network reachability scanning for EC2, ECR, and Lambda."]
            },
            {
                "examSet": "set-2",
                "title": "Bastionless Zero-SSH EC2 Shell Access via Session Manager",
                "scenario": "A regulated company operates Linux EC2 fleets inside isolated private subnets. Security mandates eliminating all public bastion hosts, closing inbound SSH port 22 on security groups, eliminating SSH key pairs, and logging all interactive admin commands centrally.",
                "question": "Which architecture satisfies secure private server administration with zero open inbound ports?",
                "correct": "Attach an IAM instance profile with SSM permissions onto the EC2 instances and connect using Systems Manager Session Manager across member accounts.",
                "distractors": [
                    ("Deploy EC2 Instance Connect Endpoints inside private subnets while permitting inbound port 22 from the endpoint security group.", "EC2 Instance Connect still requires an inbound SSH daemon, port 22 authorization, and lacks native Session Manager command output streaming to S3."),
                    ("Provision an AWS Client VPN terminating in private subnets and issue shared PEM private SSH keys for administrator laptops.", "Client VPNs with shared SSH PEM keys violate key-pair elimination and fail to log individual interactive terminal sessions cleanly."),
                    ("Enable AWS CloudShell inside the management console and configure direct SSH tunneling to private EC2 instances over public IPs.", "CloudShell runs outside private VPCs unless configured with VPC access and still requires SSH keys and port 22 rules on target EC2 hosts.")
                ],
                "why": "AWS Systems Manager Session Manager establishes encrypted browser or CLI shells over outbound HTTPS port 443 via the SSM Agent (and VPC PrivateLink endpoints if offline), needing zero bastion hosts, zero SSH keys, zero open inbound ports, while logging sessions to S3/CloudWatch.",
                "summary": "SSM Session Manager provides auditable interactive EC2 shell access with zero open inbound ports, zero SSH keys, and zero bastion hosts.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html",
                "cheat": ["Session Manager: Port 22 closed, no bastion host, no SSH keys needed, logs sessions to S3 or CloudWatch Logs."]
            },
            {
                "examSet": "set-3",
                "title": "Automated OS Security Patching via SSM Patch Manager",
                "scenario": "An operations team must patch operating system security updates across 500 Linux and Windows EC2 instances inside isolated private subnets every Sunday morning at 2:00 AM without allowing public SSH/RDP logins or interrupting daytime production windows.",
                "question": "Which AWS Systems Manager workflow automates scheduled fleet patching safely?",
                "correct": "Configure Systems Manager Patch Manager using approved Patch Baselines executed automatically inside Sunday Maintenance Windows.",
                "distractors": [
                    ("Run an Amazon Inspector automated scan at 2:00 AM Sunday and trigger AWS Lambda to reboot every non-compliant EC2 instance.", "Inspector identifies missing CVEs only; rebooting EC2 instances neither downloads nor applies OS operating system updates."),
                    ("Deploy an Auto Scaling bastion host running Ansible scripts over SSH key authentication across private subnets weekly.", "Operating SSH Ansible bastions adds host patching burden, requires managing port 22 access, and duplicates managed Patch Manager."),
                    ("Create a weekly AMI golden-image script deleting and recreating standalone database EC2 instances without Patch Baselines.", "Replacing running standalone production instances destructively risks local data loss and lacks patch compliance reporting.")
                ],
                "why": "AWS Systems Manager Patch Manager uses Patch Baselines (defining auto-approval delays and severity filters) scheduled via Maintenance Windows to apply OS patches automatically across hundreds of Windows and Linux instances with compliance reporting.",
                "summary": "Use Systems Manager Patch Manager with Patch Baselines and Maintenance Windows to automate scheduled fleet OS patching.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html",
                "cheat": ["Patch Baselines control WHICH patches install; Maintenance Windows control WHEN they install."]
            },
            {
                "examSet": "set-4",
                "title": "Immutable Session Command Auditing with S3 & KMS",
                "scenario": "Compliance auditors reviewing a healthcare AWS account demand an immutable, encrypted audit log recording every Linux command typed and terminal output seen during administrative EC2 maintenance sessions\u2014preventing engineers from tampering with local shell histories.",
                "question": "Which configuration preserves tamper-resistant administrative command session logs centrally?",
                "correct": "Stream KMS-encrypted SSM Session Manager logs directly to an Object Lock-protected S3 bucket.",
                "distractors": [
                    ("Configure local rsyslog daemons inside each EC2 instance saving bash history files inside /var/log/audit on local EBS storage.", "Privileged administrators executing commands inside an instance can edit or clear local /var/log history files and EBS volumes."),
                    ("Enable AWS CloudTrail management event logging so CloudTrail records every interactive Linux bash command inside instances.", "CloudTrail captures AWS API calls (like StartSession) on the control plane, not individual Linux OS bash keystrokes inside the shell."),
                    ("Enable Amazon CloudWatch Agent on every EC2 instance to stream system `/var/log/secure` authentication files into CloudWatch Logs.", "Syslog `/var/log/secure` logs SSH/sudo logins rather than capturing full interactive terminal command output and stdout/stderr keystrokes.")
                ],
                "why": "Enabling SSM Session Manager logging streams full keystroke and terminal output directly to Amazon S3 (with KMS encryption and S3 Object Lock Compliance mode) outside the EC2 guest OS, preventing local tampering.",
                "summary": "Stream SSM Session Manager logs to an Object Lock-protected S3 bucket (and/or CloudWatch Logs) for immutable OS command auditing.",
                "doc": "https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-logging.html",
                "cheat": ["CloudTrail logs AWS APIs (`StartSession`).", "Session Manager Logging captures actual OS terminal keystrokes and stdout/stderr inside S3 / CloudWatch Logs."]
            }
        ]
    }
]

print(f"Domain 1 catalog loaded with {len(domain1_topics)} SC topics.")
