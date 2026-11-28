# برنامه اجرایی یکپارچه مرکز جامع مدیریت داده

> نسخه برنامه: ۱.۰  
> مخزن اجرایی: `kazemi44468-bot/database`  
> مخزن مرجع طرح: `kazemi44468-bot/tarhha`  
> وضعیت: برنامه مبنا؛ فناوری‌های باز تا پایان PoC قطعی نیستند.

## ۱. هدف اجرایی

ساخت یک پلتفرم عمومی و مستقل برای مدیریت چرخه عمر پروژه‌ها و منابع داده، با Control Plane مرکزی و Data Plane مستقل. سامانه باید در حالت‌های محلی، شبکه سازمانی، میزبانی‌شده، ترکیبی و در صورت نیاز air-gapped قابل استقرار باشد. مدیریت مرکزی به معنی ادغام داده‌های پروژه‌ها یا دسترسی پیش‌فرض به داده خام آن‌ها نیست.

نسخه فعلی ۰.۱.۰ صرفاً هسته رجیستری metadata در مرورگر است. برنامه حاضر آن را به محصول عملیاتی تبدیل می‌کند؛ با حفظ داده‌های موجود و مهاجرت نسخه‌دار، نه بازنویسی مخرب یا حذف قابلیت‌های فعلی.

## ۲. اصول غیرقابل مذاکره

- جداسازی کامل Control Plane از Data Plane.
- tenant context اجباری و deny-by-default در تمام مسیرهای backend.
- استقلال داده و چرخه عمر هر پروژه؛ سازمان می‌تواند اختیاری و رابطه پروژه با سازمان چندگانه باشد.
- عدم ذخیره secret در مرورگر؛ نگهداری credential فقط در Secret Manager مناسب است.
- عدم اتصال مستقیم مرورگر به پورت DBMS؛ ارتباط عملیاتی از Agent/API عبور می‌کند.
- قرارداد نسخه‌دار برای API، رویداد، Agent و Adapter.
- عملیات طولانی از طریق Job پایدار، قابل مشاهده، idempotent و قابل بازیابی.
- offline-first در Agent و کلاینت، با sync صریح و مدیریت تعارض.
- هر قابلیت دارای audit، observability، permission و recovery متناسب.
- بدون ادعای production-ready تا عبور از gateهای امنیت، آزمون، backup/restore و عملیات.
- رابط فارسی RTL، روشن، واکنش‌گرا، فونت محلی و بدون وابستگی CDN؛ این اصل UI است و جایگزین معماری backend نیست.

## ۳. معماری هدف

### ۳.۱ لایه کنترل (Control Plane)

1. Web UI و API Gateway
2. Identity & Access Service
3. Tenant/Workspace/Project Registry
4. Metadata Catalog و Governance
5. Job Orchestrator و Workflow Engine
6. Agent Fleet Manager
7. Backup/Restore Coordinator
8. Sync Coordinator و Conflict Manager
9. Audit، Observability و Incident
10. Service/Usage/Quota و Extension Registry

### ۳.۲ لایه داده (Data Plane)

- هر پروژه قلمرو داده مستقل دارد.
- DBMS و storage در محل یا حساب تحت کنترل مالک داده مستقر می‌شوند.
- Local Agent به منابع مجاز همان قلمرو متصل می‌شود.
- Control Plane فقط metadata و خروجی عملیاتی مجاز را دریافت می‌کند؛ دسترسی به داده خام تابع purpose، grant و policy است.
- قطع ارتباط با Control Plane نباید موجب از دست رفتن داده محلی یا اجرای فرمان منقضی شود.

### ۳.۳ Agent و قرارداد Adapter

Agent دارای هویت دستگاه، pairing یک‌بارمصرف، کلید/گواهی قابل ابطال، heartbeat، policy cache، command verification، Outbox پایدار و ارتقای امضاشده است. Adapter قابلیت‌های موتور و نسخه را اعلام می‌کند و فقط عملیات آزموده‌شده را expose می‌کند.

### ۳.۴ مدل داده دامنه

حداقل دامنه منطقی:
Tenant، Workspace، Principal، Membership، Role، Permission، Grant، Organization، Project، ProjectRelation، Environment، DataSource، ConnectionProfile، Database، SchemaSnapshot، Asset، Field، Classification، Policy، Agent، Adapter، Job، Workflow، Approval، MigrationPlan، Backup، RestorePoint، SyncSession، OutboxEvent، InboxEvent، Conflict، AuditEvent، Incident، Alert، UsageEvent، Quota، Extension، Artifact و RetentionPolicy.

تمام موجودیت‌های tenant-scoped باید tenant_id معتبر و قیود مرجع tenant-aware داشته باشند. کلیدهای خارجی و unique constraints نباید امکان اتصال رکوردهای tenantهای مختلف را ایجاد کنند.

## ۴. انتخاب فناوری: روش تصمیم‌گیری

هیچ stack اجرایی هنوز مصوب نیست. انتخاب فناوری پس از PoC و ADR انجام می‌شود، نه بر اساس حدس یا سلیقه. گزینه‌ها باید با معیارهای زیر امتیازدهی و ثبت شوند:

| تصمیم | گزینه‌های قابل ارزیابی | معیار اثبات |
|---|---|---|
| Control API | .NET، Go، Java/Kotlin، Node.js/TypeScript، Python | امنیت، پایداری، تیم‌پذیری، تست، deployment و عملیات |
| Local Agent | .NET، Go، Rust، Python بسته‌بندی‌شده | Windows/Linux، سطح دسترسی، footprint، به‌روزرسانی و امضای binary |
| Metadata DB | PostgreSQL و گزینه‌های متناسب با استقرار local | transaction، constraint، migration، backup و portability |
| Queue/Job | PostgreSQL-backed queue، Redis-based، RabbitMQ یا گزینه‌های مشابه | durability، retry، ordering، HA و عملیات آفلاین |
| Identity | OIDC provider self-hosted یا managed | MFA، federation، lifecycle، tenant claims و availability |
| Secret Vault | Vault/KMS/OS credential store متناسب با استقرار | encryption، rotation، access policy، audit و offline operation |
| UI | ادامه UI بومی یا framework استاندارد | accessibility، maintainability، RTL، testability و bundle |
| Packaging | installer و service package متناسب با OS | امضا، upgrade، rollback، unattended install و inventory |

### PoCهای اجباری

- PoC-01: هویت، tenant context و تست cross-tenant isolation.
- PoC-02: Agent امن Windows و Linux، pairing، revoke و heartbeat.
- PoC-03: اتصال و metadata discovery برای SQLite و PostgreSQL یا MySQL/MariaDB با adapter contract واحد.
- PoC-04: Job durable با retry، idempotency، cancel و restart recovery.
- PoC-05: backup واقعی و restore drill برای حداقل یک موتور منتخب.
- PoC-06: offline Outbox/Inbox و conflict resolution در قطع/وصل و duplicate delivery.
- PoC-07: deployment محلی و شبکه سازمانی، به‌همراه upgrade/rollback.

نتیجه هر PoC باید شامل کد آزمایشی، سناریو، معیار، اندازه‌گیری، محدودیت، نتیجه و ADR باشد. PoC به‌تنهایی کد production محسوب نمی‌شود.

## ۵. نقشه راه وابستگی‌محور

| مرحله | دامنه | خروجی یکپارچه | دروازه خروج |
|---|---|---|---|
| S0 — Baseline | ممیزی طرح، traceability، PRD، threat model، ADR plan | baseline نیازمندی و معماری | پوشش کامل طرح و تصمیم‌های ثبت‌شده |
| S1 — Platform Foundation | انتخاب stack، CI، محیط‌ها، API skeleton، schema migration، observability پایه | زیرساخت قابل ساخت و deploy | build/release reproducible و migration tests |
| S2 — Secure Core | identity، tenant isolation، RBAC/ABAC، audit امن، secret abstraction | هسته امنیتی | تست منفی tenant و privilege و secret leakage |
| S3 — Registry & Control Plane | رجیستری کامل، lifecycle، API، UI و import/export versioned | پرونده پروژه end-to-end | API/UI/DB یکپارچه و migration از داده ۰.۱ |
| S4 — Agent & Connectors | Agent، pairing، adapter، health و metadata discovery | اتصال واقعی به DBMS | تست اتصال و revoke روی OS و موتورهای هدف |
| S5 — Operations Engine | Job/Queue، workflow، approval، schema migration | عملیات پایدار و قابل ردیابی | restart recovery، retry، idempotency و rollback |
| S6 — Backup & Continuity | backup، encryption، verify، restore، DR | تداوم واقعی داده | restore drill و اثبات RPO/RTO |
| S7 — Offline & Sync | Outbox/Inbox، checkpoint، conflict، tombstone | کار چنددستگاهی/چندگرهی | تست partition، duplicate، replay و reconciliation |
| S8 — Governance & Observability | catalog، quality، lineage، policy، metrics و incident | حاکمیت و عملیات قابل مشاهده | lineage و quality tests و incident exercise |
| S9 — Service & Extensibility | service portfolio، SLA، metering، extension، marketplace | اکوسیستم قابل کنترل | تست quota، signature، sandbox و compatibility |
| S10 — AI & Advanced Analytics | تحلیل، پیشنهاد و automation کنترل‌شده | قابلیت هوشمند قابل ارزیابی | ارزیابی امنیت، کیفیت، explainability و approval |
| S11 — Scale & Production Readiness | HA، performance، DR، compliance، support | انتشار عملیاتی متناسب با پروفایل استقرار | readiness review و امضای پذیرش |

هیچ مرحله‌ای صرفاً با ساخت صفحه UI بسته نمی‌شود. خروجی هر مرحله شامل backend، schema، API، UI، permission، audit، tests، deployment و runbook مربوط است.

## ۶. ترتیب MVP و Release

- MVP-A: EPIC-01 و EPIC-02؛ هویت، جداسازی و رجیستری امن.
- MVP-B: EPIC-03 و EPIC-04؛ Agent، اتصال واقعی و metadata.
- MVP-C: EPIC-05 و EPIC-06؛ عملیات، Job، backup و restore.
- MVP-D: EPIC-07 و EPIC-09؛ sync، پایش و رخداد.
- Release 1: EPIC-08 و بخش پایه EPIC-10؛ catalog، governance و service metrics.
- Release 2: تکمیل EPIC-10 و EPIC-11؛ service operations و extensibility.
- Release 3: EPIC-12؛ AI و تحلیل پیشرفته.

MVP-A تا زمان تکمیل identity و tenant isolation سمت سرور قابل اعلام تکمیل نیست. نسخه ۰.۱.۰ برای ثبت داده غیرحساس و ارزیابی UI باقی می‌ماند و نباید برای داده حساس یا چندکاربره استفاده شود.

## ۷. الگوی یکپارچه تحویل هر قابلیت

هر قابلیت باید هم‌زمان این خروجی‌ها را داشته باشد:

1. Requirement ID و traceability به طرح.
2. Domain model و schema migration.
3. API/OpenAPI و event contract در صورت نیاز.
4. Permission matrix و tenant scope.
5. UI و workflow متناسب با نقش.
6. Audit event و observability.
7. Unit، integration، contract، security و acceptance tests.
8. Error handling، retry، idempotency و recovery.
9. Runbook، backup و rollback متناسب.
10. Documentation، changelog و وضعیت واقعی.

## ۸. سیاست مهاجرت از نسخه ۰.۱.۰

- داده‌های IndexedDB موجود باید با export معتبر استخراج شوند.
- import به backend جدید باید با نسخه schema، validation، mapping و گزارش رکوردهای پذیرفته/ردشده انجام شود.
- شناسه‌های موجود تا حد امکان حفظ شوند؛ تعارض شناسه و کد کسب‌وکاری باید گزارش شود.
- داده تکراری نباید بی‌صدا overwrite شود.
- مسیر بازگشت و امکان نگهداری نسخه read-only از داده اولیه فراهم شود.
- هیچ تغییر ساختاری نباید بدون migration نسخه‌دار انجام شود.

## ۹. دروازه‌های کیفیت و امنیت

- تست tenant isolation برای تمام endpointها و object lookupها.
- تست deny-by-default و privilege escalation.
- secret scanning در CI و منع secret در log و client storage.
- dependency scanning، SAST و آزمون آسیب‌پذیری API.
- contract test برای API، Agent و Adapter.
- migration upgrade test از نسخه قبلی و نصب تازه.
- backup/restore drill و integrity check.
- تست offline، duplicate delivery و conflict.
- performance/load test بر اساس ظرفیت هدف.
- accessibility و responsive UI.
- تست upgrade، rollback و بازیابی سرویس.

## ۱۰. ریسک‌های کلیدی و پاسخ

| ریسک | اثر | پاسخ اجرایی |
|---|---|---|
| انتخاب زودهنگام فناوری | بازنویسی و coupling | PoC مقایسه‌ای و ADR پیش از تثبیت |
| پیاده‌سازی ظاهری بدون backend | قابلیت غیرواقعی | acceptance فقط بر اساس جریان end-to-end |
| نشت بین tenantها | بحرانی | tenant context اجباری و negative tests |
| ذخیره secret در مرورگر | افشای credential | Secret Vault و عدم ارسال secret به UI |
| پیچیدگی sync | از دست رفتن یا تعارض داده | Outbox/Inbox، version، tombstone و conflict case |
| backup بدون restore | اطمینان کاذب | restore drill دوره‌ای و ثبت شواهد |
| Agent با سطح دسترسی زیاد | اجرای ناامن فرمان | حداقل دسترسی، scope، امضا و revoke |
| رشد بی‌قاعده دامنه | تأخیر و ناسازگاری | traceability، Epic و release gates |
| مهاجرت مخرب داده محلی | از دست رفتن داده | export، migration و reconciliation قابل بازگشت |

## ۱۱. خروجی‌های الزامی قبل از شروع ساخت production

- PRD نسخه‌دار و use-case catalog
- ماتریس ردیابی ۵۶ محور و ۳۶ سند
- ADRهای stack، identity، metadata store، queue و vault
- ERD منطقی و schema اولیه tenant-aware
- OpenAPI پایه و error catalog
- threat model و security test plan
- PoCهای Agent، adapter، job و backup
- CI pipeline، migration test و deployment skeleton
- UX flows و permission matrix
- release backlog و معیار پذیرش

## ۱۲. تعریف پایان محصول

محصول زمانی «آماده بهره‌برداری» است که تمام قابلیت‌های دامنه انتشار انتخاب‌شده، end-to-end پیاده‌سازی و آزموده شده باشند؛ جداسازی داده و کنترل دسترسی مستقل تأیید شده باشد؛ backup و restore واقعی تمرین شده باشد؛ پایش و پشتیبانی آماده باشد؛ و راهنمای نصب، ارتقا، بازیابی و پایان خدمت وجود داشته باشد. پوشش همه ۵۶ محور، هدف نهایی برنامه است و نباید با انتشار MVP اشتباه شود.
