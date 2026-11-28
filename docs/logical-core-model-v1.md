# مدل منطقی هسته پلتفرم — نسخه ۱

وضعیت: قرارداد دامنه پیشنهادی برای PoC و تبدیل به schema فیزیکی پس از ADR فناوری. این سند SQL اجرایی یا اعلام انتخاب DBMS نیست.

## دامنه‌ها و موجودیت‌ها

| دامنه | موجودیت‌ها | کلیدها و قیود حیاتی |
|---|---|---|
| هویت | Principal، CredentialRef، Session، Membership | هویت مستقل از tenant؛ عضویت با وضعیت و بازه اعتبار |
| چندمستاجری | Tenant، Workspace، TenantPolicy | شناسه مستقل؛ وضعیت و سیاست دسترسی |
| مجوز | Role، Permission، RoleBinding، AttributeGrant، SeparationOfDutyRule | deny-by-default؛ مجوز در سطح object و action |
| ساختار سازمانی | Organization، OrganizationRelation | سازمان اختیاری؛ رابطه چندبه‌چند با پروژه |
| رجیستری | Project، ProjectRelation، Environment، DataSource، ConnectionProfileRef | project مستقل از organization؛ همه روابط tenant-aware |
| اتصال | Agent، AgentCertificateRef، Adapter، EngineCapability | کلید خصوصی هرگز در Control Plane یا UI ذخیره نشود |
| فراداده | DiscoveryRun، SchemaSnapshot، CatalogAsset، CatalogField، LineageEdge | نسخه و منشأ کشف؛ سطح طبقه‌بندی |
| عملیات | Job، JobAttempt، Workflow، Approval، MigrationPlan | idempotency، retry، state transition و actor |
| تداوم | BackupSet، BackupArtifact، RestoreRun، RetentionPolicy | digest، encryption reference، آزمون بازیابی |
| همگام‌سازی | SyncStream، Checkpoint، OutboxEvent، InboxReceipt، ConflictCase، Tombstone | replay-safe، ترتیب و حل تعارض ثبت‌شده |
| حاکمیت | DataOwner، StewardshipAssignment، ClassificationPolicy، QualityRule، QualityRun | مالکیت و اعمال سیاست |
| عملیات سرویس | MetricPoint، Alert، Incident، SLO، UsageEvent، Quota | correlation و تفکیک tenant |
| توسعه‌پذیری | ExtensionPackage، ExtensionVersion، CapabilityGrant، ArtifactSignature | امضای بسته، حداقل مجوز و sandbox |

## قواعد جداسازی

1. هر رکورد tenant-scoped دارای tenant_id غیرقابل تهی است.
2. هر رابطه میان دو رکورد tenant-scoped با کلید خارجی مرکب شامل tenant_id برقرار می‌شود؛ صرف UUID سراسری کافی نیست.
3. تمام queryهای خواندن/نوشتن در service layer tenant context مجازشده را دریافت می‌کنند. tenant header فقط درخواست context است و هرگز منبع اعتماد نیست.
4. شناسه tenant از token/session معتبر استخراج و membership آن بررسی می‌شود.
5. cache key، object storage path، search index، job payload و event envelope نیز tenant scope دارند.
6. پیام فاقد tenant scope یا امضای/هویت producer معتبر رد می‌شود.
7. خطای عدم دسترسی به شیء خارج از tenant به‌صورت عدم وجود پاسخ داده می‌شود تا امکان enumeration کاهش یابد.
8. عملیات cross-tenant فقط از مسیر service account صریح، مجوز مستقل، purpose ثبت‌شده و audit قابل پیگیری انجام می‌شود.

## چرخه عمر

- Tenant: provisioning → active → suspended → archived.
- Project: provisioning → active → suspended → archived.
- DataSource: registered → pending-agent → connected-verified → degraded → disconnected → retired.
- Agent: pending-enrollment → active → quarantined → revoked.
- Job: queued → running → waiting-approval → succeeded | failed | cancelled؛ retry با attempt مستقل.
- Backup: requested → running → verified → retained → expired؛ restore مستقل و دارای نتیجه.
- Conflict: detected → classified → awaiting-resolution → resolved | rejected.

تغییر state فقط از transition مجاز و همراه actor، زمان، correlation و reason انجام می‌شود.

## اصول مهاجرت فیزیکی

- همه migrationها شماره‌دار، immutable و دارای checksum هستند.
- هر migration باید upgrade از نسخه قبلی و نصب تازه را پوشش دهد.
- migration مخرب نیازمند backup verified و plan بازگشت است.
- داده ۰.۱.۰ از طریق import adapter نسخه‌دار وارد می‌شود؛ مستقیماً به schema جدید کپی نمی‌شود.
- migration داده باید dry-run، گزارش accepted/rejected/conflicts و امکان تکرار امن داشته باشد.

## معیار پذیرش مدل

- تست cross-tenant FK و object access.
- تست یکتایی کد در محدوده تعریف‌شده tenant.
- تست project مستقل از organization و رابطه چندبه‌چند.
- تست lifecycle و جلوگیری از transition غیرمجاز.
- تست idempotency و duplicate event.
- تست حذف/آرشیو در حضور وابستگی‌ها.
- تست migration از fixtureهای export نسخه ۰.۱.۰.
