# دفتر تصمیم‌های معماری و PoC

> وضعیت: دفتر تصمیم اولیه؛ تصمیم‌های فناوری تا پایان PoC باز هستند.

## قواعد ADR

هر تصمیم باید شناسه، وضعیت، زمینه، گزینه‌ها، معیار ارزیابی، تصمیم، پیامدها، شواهد PoC، تاریخ و مسئول بازبینی داشته باشد. وضعیت‌های مجاز: Proposed، Accepted، Rejected، Superseded.

## ADR-001 — مرزبندی مخازن

- وضعیت: Accepted
- تصمیم: `tarhha` فقط مرجع طرح و مستندات است؛ `database` تنها محل کد، تست، بسته اجرایی و انتشار محصول است.
- پیامد: هیچ پیاده‌سازی محصولی در tarhha انجام نمی‌شود.

## ADR-002 — جداسازی Control Plane و Data Plane

- وضعیت: Accepted as architectural principle
- تصمیم: مدیریت مرکزی metadata و عملیات مجاز را کنترل می‌کند؛ داده خام هر پروژه در قلمرو مستقل باقی می‌ماند.
- پیامد: هیچ دسترسی ضمنی اپراتور مرکزی به داده خام tenant ایجاد نمی‌شود.

## ADR-003 — فناوری Control API

- وضعیت: Proposed
- گزینه‌ها: .NET، Go، Java/Kotlin، Node.js/TypeScript، Python.
- معیارها: امنیت، بلوغ، کارایی، نگهداری، تیم‌پذیری، deployment محلی، observability، ecosystem و هزینه عملیات.
- شواهد لازم: PoC authentication/authorization، transaction، migration، OpenAPI، job integration و deployment.

## ADR-004 — فناوری Local Agent

- وضعیت: Proposed
- گزینه‌ها: .NET، Go، Rust، Python بسته‌بندی‌شده.
- معیارها: Windows/Linux service، footprint، امنیت حافظه/فرایند، installer، update signature، OS credential integration و offline behavior.
- شواهد لازم: نصب، pairing، heartbeat، revoke، adapter SQLite و یک موتور client/server، upgrade و rollback.

## ADR-005 — Metadata Store

- وضعیت: Proposed
- گزینه‌های ارزیابی: PostgreSQL و گزینه‌های مناسب برای استقرار محلی.
- معیارها: constraint، transaction، JSON support، backup/restore، migration tooling، HA و portability.
- شواهد لازم: ERD tenant-aware، migration، load و restore test.

## ADR-006 — Queue و Job Orchestration

- وضعیت: Proposed
- گزینه‌ها: queue مبتنی بر DB، Redis-based، RabbitMQ یا گزینه معادل.
- معیارها: durability، ordering، retry، dead-letter، idempotency، HA، عملیات در محیط air-gapped.
- شواهد لازم: worker crash recovery، duplicate delivery و cancellation.

## ADR-007 — Identity Provider

- وضعیت: Proposed
- گزینه‌ها: OIDC provider خودمیزبان یا سرویس مدیریت‌شده.
- معیارها: MFA، federation، SCIM یا lifecycle معادل، tenant claims، offline/enterprise deployment و audit.
- شواهد لازم: login، session revocation، role/attribute mapping و cross-tenant negative tests.

## ADR-008 — Secret Management

- وضعیت: Proposed
- گزینه‌ها: Vault/KMS، secret manager پلتفرم و OS credential store برای Agent.
- معیارها: encryption at rest، rotation، access policy، audit، recovery و offline support.
- شواهد لازم: ثبت/خواندن secret، rotation، revoke، backup protection و اثبات عدم افشا در UI/log.

## ADR-009 — API و Event Contract

- وضعیت: Proposed
- تصمیم مورد انتظار: OpenAPI و JSON Schema نسخه‌دار، error catalog پایدار، correlation ID، idempotency و امضای webhook.
- شواهد لازم: contract test در CI و سازگاری نسخه Agent.

## ADR-010 — بسته‌بندی و به‌روزرسانی Agent

- وضعیت: Proposed
- معیارها: امضای artifact، verification، staged rollout، rollback، inventory و نصب بدون دسترسی بیش از حد.
- شواهد لازم: چرخه کامل upgrade/rollback در Windows و Linux.

## ADR-011 — مدل Sync

- وضعیت: Proposed
- گزینه‌ها: Outbox/Inbox با version vector یا revision/checkpoint متناسب با دامنه.
- معیارها: تحویل حداقل یک‌بار، idempotency، tombstone، conflict policy، replay و کار در قطع طولانی.
- شواهد لازم: سناریوهای دوطرفه، duplicate، out-of-order و conflict.

## ADR-012 — مهاجرت نسخه ۰.۱.۰

- وضعیت: Proposed
- تصمیم مورد انتظار: واردسازی JSON/IndexedDB export به schema جدید با mapping، validation، deduplication و گزارش.
- معیارها: عدم حذف داده، حفظ شناسه، گزارش تعارض و قابلیت تکرار.
- شواهد لازم: fixtureهای واقعی نسخه ۰.۱.۰ و migration tests.

## ADR-013 — انتخاب نهایی Stack و Go/No-Go

- وضعیت: Proposed
- تصمیم نهایی تنها پس از مقایسه نتایج PoC-01 تا PoC-07 گرفته می‌شود.
- خروجی: ADR تجمیعی شامل stack مصوب، نسخه‌ها، پشتیبانی، threat assumptions، هزینه عملیات و برنامه ارتقا.
