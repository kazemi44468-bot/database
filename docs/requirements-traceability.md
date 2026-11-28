# ماتریس جامع ردیابی نیازمندی‌ها

> نسخه سند: ۱.۰  
> وضعیت: مبنای کنترل اجرای یکپارچه  
> مرجع طرح: `kazemi44468-bot/tarhha`، صفحه `pages/database-management-tarh.html` و ۳۶ سند `docs/database-management/`  
> مرجع اجرا: همین مخزن `kazemi44468-bot/database`

## ۱. قواعد ردیابی و وضعیت

این سند مرجع اجرایی ردیابی است. هر محور طرح باید به Epic، خروجی قابل تحویل، وابستگی و آزمون پذیرش متصل باشد. «در برنامه» یا «طراحی‌شده» به معنی پیاده‌سازی‌شده نیست.

| وضعیت | تعریف |
|---|---|
| موجود محدود | بخشی از قابلیت در نسخه ۰.۱.۰ وجود دارد؛ دامنه و محدودیت آن مشخص است |
| طراحی لازم | مدل، قرارداد یا تصمیم فنی باید پیش از کدنویسی تثبیت شود |
| پیاده‌سازی‌نشده | قابلیت عملیاتی در مخزن فعلی وجود ندارد |
| مسدود به تصمیم/PoC | انتخاب فناوری یا اثبات فنی پیش‌نیاز اجراست |
| نیازمند آزمون | کد موجود است اما آزمون پذیرش آن هنوز اثبات نشده است |

## ۲. وضعیت مبنای نسخه فعلی

نسخه ۰.۱.۰ شامل رابط RTL، رجیستری محلی پروژه/سازمان/محیط/منبع/کاتالوگ، IndexedDB، ورود و خروج JSON، ممیزی محلی و پوسته PWA است. این نسخه نه backend چندکاربره دارد و نه Data Plane عملیاتی.

| حوزه | وضعیت واقعی فعلی | محدودیت مهم |
|---|---|---|
| رابط و داشبورد | موجود محدود | داشبورد مرورگرمحور |
| رجیستری پروژه و سازمان | موجود محدود | اعتبارسنجی و قیود عمدتاً سمت مرورگر |
| محیط، منبع و کاتالوگ | موجود محدود | اتصال واقعی به DBMS انجام نمی‌شود |
| ذخیره‌سازی | موجود محدود | فقط پروفایل مرورگر/دستگاه جاری |
| ممیزی | موجود محدود | مقاوم در برابر دستکاری نیست |
| انتقال و پشتیبان JSON | موجود محدود | فقط داده مدیریتی برنامه، نه dump دیتابیس |
| احراز هویت و نشست | پیاده‌سازی‌نشده | هیچ مرز امنیتی سمت سرور وجود ندارد |
| tenant isolation | پیاده‌سازی‌نشده | استفاده چندمستاجری واقعی ممنوع تا تکمیل کنترل سمت سرور |
| Secret Vault | پیاده‌سازی‌نشده | هیچ secret عملیاتی نباید در UI یا IndexedDB ذخیره شود |
| Local Agent و Adapter | پیاده‌سازی‌نشده | هیچ اتصال مستقیم یا فرمان عملیاتی وجود ندارد |
| Job/Queue و Workflow | پیاده‌سازی‌نشده | عملیات طولانی و قابل بازیابی وجود ندارد |
| backup/restore فیزیکی | پیاده‌سازی‌نشده | پشتیبان فعلی جایگزین پشتیبان بانک نیست |
| Sync و conflict resolution | پیاده‌سازی‌نشده | چنددستگاهی/چندگرهی پشتیبانی نمی‌شود |
| lineage، quality، observability، AI | پیاده‌سازی‌نشده | صرفاً در دامنه طرح هستند |

## ۳. نگاشت ۵۶ محور صفحه مادر به اجرای محصول

| شناسه | محور طرح | Epic / زیرسامانه اجرایی | خروجی و آزمون پذیرش اصلی | وضعیت مبنا |
|---|---|---|---|---|
| DB-001 | مأموریت، مسئله و اصول بنیادین | حاکمیت محصول، PRD | اصول غیرقابل نقض، دامنه محصول و سناریوهای مرجع؛ بازبینی انطباق هر Release | طراحی لازم |
| DB-002 | معماری کلان؛ پروژه‌های مستقل با کنترل مشترک | معماری Control/Data Plane | کنترل مرکزی بدون ادغام اجباری داده؛ آزمون استقلال پروژه‌ها | طراحی لازم |
| DB-003 | الگوهای استقرار | زیرساخت و استقرار | پروفایل Local، On-prem، Hosted، Hybrid و Air-gapped؛ آزمون ماتریس استقرار | مسدود به تصمیم/PoC |
| DB-004 | انواع ذخیره‌سازی و معیار انتخاب | Storage Abstraction | قرارداد ذخیره‌سازی metadata، object و operational؛ آزمون سازگاری و بازیابی | طراحی لازم |
| DB-005 | موتورهای دیتابیس و سازگاری | Adapter Framework | ماتریس قابلیت و نسخه‌های پشتیبانی‌شده؛ تست یکپارچه برای هر موتور | مسدود به PoC |
| DB-006 | مدیریت اتصال‌ها و تنظیمات دیتابیس | Connection Management + Secret Vault | پروفایل اتصال بدون افشای secret؛ تست مجوز، چرخش کلید و اتصال امن | پیاده‌سازی‌نشده |
| DB-007 | شناسنامه مرکزی پروژه‌ها و بانک‌ها | EPIC-02 Registry | پرونده کامل پروژه، منبع، محیط، مالکیت و روابط؛ تست قیود و چرخه عمر | موجود محدود |
| DB-008 | پنل مرکزی مدیریت جامع دیتابیس | Control Plane UI | نمای مرکزی چند tenant با scope و مجوز مستقل؛ تست عدم نشت اطلاعات | موجود محدود |
| DB-009 | کار آفلاین و همگام‌سازی | EPIC-07 Offline/Sync | Outbox/Inbox، checkpoint، tombstone و تعارض؛ تست قطع و وصل و replay | پیاده‌سازی‌نشده |
| DB-010 | نظام جامع پشتیبان‌گیری | EPIC-06 Backup | سیاست، زمان‌بندی، نسخه، رمزگذاری، retention و verify؛ تست backup واقعی | موجود محدود |
| DB-011 | بازیابی و تداوم بحران | EPIC-06 DR | restore drill، RPO/RTO، failover و گزارش بازیابی؛ آزمون بازیابی مستقل | پیاده‌سازی‌نشده |
| DB-012 | مدیریت ساختار و مهاجرت | EPIC-04 Metadata/Migration | snapshot، diff، migration plan، dry-run و rollback؛ تست سازگاری schema | پیاده‌سازی‌نشده |
| DB-013 | امنیت و کنترل دسترسی | EPIC-01 Identity/Security | MFA، RBAC/ABAC، tenant isolation، audit امن و threat test | پیاده‌سازی‌نشده |
| DB-014 | پایش، آمار و گزارش | EPIC-09 Observability | metrics، logs، traces، داشبورد و alert؛ تست تولید و تحویل رخداد | پیاده‌سازی‌نشده |
| DB-015 | گردش کار و تقسیم مسئولیت | EPIC-05 Jobs/Workflow | state machine، approval، assignment و escalation؛ تست انتقال وضعیت | پیاده‌سازی‌نشده |
| DB-016 | قرارداد استاندارد اتصال پروژه‌ها | EPIC-03 Agent/API | قرارداد نسخه‌دار Agent و adapter؛ تست conformance | طراحی لازم |
| DB-017 | مرزبندی با سایر مراکز و طرح‌ها | Integration Governance | قرارداد اتصال و استقلال دامنه‌ها؛ تست عدم coupling و دسترسی ناخواسته | طراحی لازم |
| DB-018 | حکمرانی داده، مالکیت و سیاست‌ها | EPIC-08 Governance/Catalog | مالک، steward، classification، policy و approval؛ تست enforcement | پیاده‌سازی‌نشده |
| DB-019 | نقشه راه پیشنهادی اجرا | Release Governance | برنامه نسخه‌ها، دروازه‌ها و وابستگی‌ها؛ بازبینی پیش از هر Release | طراحی لازم |
| DB-020 | تصمیم‌های لازم پیش از پیاده‌سازی | ADR/PoC Program | تصمیم ثبت‌شده با گزینه‌ها، شواهد، پیامدها و وضعیت؛ بازبینی تصمیم‌های باز | مسدود به تصمیم/PoC |
| DB-021 | مخزن اجرایی و وضعیت طرح | Repository Governance | تفکیک tarhha و database، نسخه و changelog؛ کنترل مسیرهای مجاز | موجود |
| DB-022 | جایگاه در معماری کلان و روابط | Enterprise Integration | مرز سامانه، وابستگی و قراردادهای بین‌سامانه‌ای؛ تست integration | طراحی لازم |
| DB-023 | حاکمیت داده، مالکیت و اختیار راهبری | EPIC-08 Governance | RACI، مالکیت، delegation و تصمیم‌نامه؛ تست مجوز تغییر مالک | پیاده‌سازی‌نشده |
| DB-024 | کاتالوگ، شجره‌نامه و کیفیت | EPIC-08 Catalog/Quality | asset/field، lineage، profiling و quality rules؛ تست lineage و rule execution | پیاده‌سازی‌نشده |
| DB-025 | چرخه عمر و آرشیو | Lifecycle/Retention | retention، legal hold، archive، purge و export؛ تست زمان‌بندی و عدم حذف ممنوع | پیاده‌سازی‌نشده |
| DB-026 | هوش مصنوعی و تحلیل | EPIC-12 AI/Analytics | تحلیل کنترل‌شده metadata و داده مجاز؛ تست privacy، explainability و ارزیابی خروجی | پیاده‌سازی‌نشده |
| DB-027 | تبادل و بازارچه خدمات | EPIC-11 Interoperability | قرارداد بسته، فهرست سرویس و انتشار کنترل‌شده؛ تست امضا و سازگاری | پیاده‌سازی‌نشده |
| DB-028 | آزمایشگاه تغییرات دیتابیس | Sandbox/Testing | محیط ایزوله، داده ساختگی، dry-run و promotion؛ تست جلوگیری از اثر بر تولید | پیاده‌سازی‌نشده |
| DB-029 | سبد خدمات و اقتصاد مرکز | EPIC-10 Service Operations | کاتالوگ خدمت، سطح خدمت، هزینه و مصرف؛ تست محاسبه و گزارش | پیاده‌سازی‌نشده |
| DB-030 | کتابخانه اسناد تخصصی | Documentation Governance | مستندات نسخه‌دار و پیوند هر سند به کد و تست؛ کنترل لینک و نسخه | موجود در طرح؛ اجرای ردیابی لازم |
| DB-031 | دامنه عمومی و مستقل از هلدینگ | Product Boundary | چندسازمانی/چندپروژه‌ای بدون سقف مصنوعی؛ تست پروژه مستقل و چندسازمانی | طراحی لازم |
| DB-032 | چرخه عمر پروژه و منابع | EPIC-02 Registry Lifecycle | ایجاد تا تعلیق، انتقال مالکیت و خاتمه؛ تست state transition | موجود محدود |
| DB-033 | توسعه‌پذیری هسته و افزونه‌ها | EPIC-11 Extensibility | module contract، manifest، permission و lifecycle؛ تست سازگاری و sandbox | پیاده‌سازی‌نشده |
| DB-034 | مدل داده هسته و قراردادهای فنی | EPIC-01/02/03 Core Model | ERD، data dictionary، API و migration version؛ تست schema و contract | موجود محدود |
| DB-035 | دروازه‌های پیش از ساخت | Delivery Gates | عبور از PRD، ADR، PoC، threat model، UX و test plan؛ کنترل Go/No-Go | طراحی لازم |
| DB-036 | اسناد تفصیلی و مرجع تصمیم | Documentation/ADR | ردیابی ۳۶ سند تخصصی به نیاز، Epic و آزمون؛ ممیزی کامل بودن | طراحی لازم |
| DB-037 | چندمستاجری و حفاظت داده | EPIC-01 Tenant Isolation | tenant context اجباری، row/object isolation و negative tests | پیاده‌سازی‌نشده |
| DB-038 | پشتیبان، بازیابی و تداوم | EPIC-06 DR | نسخه پشتیبان مستقل، encryption، restore و تمرین بحران؛ تست RPO/RTO | پیاده‌سازی‌نشده |
| DB-039 | عامل محلی و عملیات دستگاهی | EPIC-03 Local Agent | enrollment، heartbeat، upgrade، revoke و policy؛ تست امنیت دستگاه | پیاده‌سازی‌نشده |
| DB-040 | پایش و مدیریت رخداد | EPIC-09 Incident | correlation، alert deduplication، incident lifecycle و runbook؛ تست رخداد انتهابه‌انتها | پیاده‌سازی‌نشده |
| DB-041 | ظرفیت، سهمیه و اقتصاد مصرف | EPIC-10 Metering | quota، usage event، billing model و cost allocation؛ تست دقت محاسبه | پیاده‌سازی‌نشده |
| DB-042 | ERD و قرارداد API | EPIC-01 تا EPIC-11 | ERD قابل اجرا، OpenAPI و contract tests؛ اعتبارسنجی CI | طراحی لازم |
| DB-043 | نیازمندی‌ها و موارد کاربرد | Product Requirements | شناسه نیازمندی، actor، سناریو، اولویت و acceptance criteria؛ تست traceability | طراحی لازم |
| DB-044 | معماری اطلاعات و گردش‌کار UX | UX/Workflow | scope فعال، نقش، پروژه، وضعیت Job و مسیرهای حساس؛ usability و accessibility test | موجود محدود |
| DB-045 | مدل دامنه و فرهنگ داده | Core Domain Model | موجودیت‌ها، کلیدها، قیود و lifecycle؛ تست integrity | موجود محدود |
| DB-046 | API، رویداد و یکپارچه‌سازی | API Platform | OpenAPI، error catalog، idempotency، webhook و replay protection؛ contract test | پیاده‌سازی‌نشده |
| DB-047 | استقرار و زیرساخت | Platform Engineering | توپولوژی، IaC، secrets، backup و release؛ تست نصب و rollback | پیاده‌سازی‌نشده |
| DB-048 | Adapter و مهاجرت موتور | EPIC-03/04 | adapter contract و migration portability؛ تست موتور به موتور | پیاده‌سازی‌نشده |
| DB-049 | مدل تهدید و امنیت | EPIC-01 Security | threat model، abuse cases و کنترل‌های قابل آزمون؛ security test | طراحی لازم |
| DB-050 | عملیات، SLA و پشتیبانی | EPIC-09/10 Operations | SLO/SLA، RACI، runbook و escalation؛ game day و گزارش خدمت | پیاده‌سازی‌نشده |
| DB-051 | نمودارهای معماری و جریان داده | Architecture Governance | context، deployment، sequence، trust boundary و ERD؛ بازبینی همخوانی با کد | طراحی لازم |
| DB-052 | ماتریس ردیابی و بسته‌های کاری | Delivery Governance | همین ماتریس و backlog؛ کنترل پوشش تمام نیازمندی‌ها | موجود در این سند |
| DB-053 | فرهنگ داده و شمای هسته | EPIC-01/02 Core Schema | schema فیزیکی، index، unique و FK tenant-aware؛ migration tests | موجود محدود |
| DB-054 | نقش‌ها، مجوزها و تفکیک وظایف | EPIC-01 IAM | ماتریس RBAC/ABAC، SoD و privilege tests؛ تست deny-by-default | پیاده‌سازی‌نشده |
| DB-055 | پروتکل امنیتی Agent | EPIC-03 Agent Security | pairing، certificate، nonce، expiry، scope و revoke؛ تست replay و revocation | پیاده‌سازی‌نشده |
| DB-056 | فهرست endpointها | EPIC-03/05/06/07/08/09/10 API | endpointهای نسخه‌دار با permission، schema و contract test؛ تست OpenAPI CI | طراحی لازم |

## ۴. ردیابی ۳۶ سند تخصصی

وضعیت تمام اسناد در این جدول به معنی «مرجع طرح» است؛ هیچ‌کدام به‌تنهایی اثبات‌کننده پیاده‌سازی قابلیت نیستند.

| سند مرجع در tarhha | حوزه اجرایی / Epic | خروجی لازم در مخزن اجرایی |
|---|---|---|
| universal-platform-architecture.md | معماری کلان | architecture baseline و deployment views |
| project-registry-lifecycle.md | EPIC-02 | مدل و state machine رجیستری |
| extensibility-module-process.md | EPIC-11 | قرارداد ماژول، افزونه و فرایند |
| offline-sync-conflict.md | EPIC-07 | پروتکل sync و مدل conflict |
| technical-data-model-api.md | Core/API | مدل فنی و قراردادهای نسخه‌دار |
| security-identity-operations.md | EPIC-01 | IAM، نشست و عملیات امنیتی |
| testing-acceptance-operations.md | QA/Release | strategy و acceptance suite |
| decisions-assumptions-risks.md | ADR/Governance | دفتر تصمیم، فرض و ریسک |
| adapter-migration-portability.md | EPIC-03/04 | adapter contract و migration |
| ai-analytics.md | EPIC-12 | معماری AI و کنترل داده |
| api-contracts-erd.md | Core/API | ERD و قراردادهای داده |
| api-endpoint-catalog.md | API Platform | کاتالوگ endpoint و مجوز |
| api-openapi-contract.md | API Platform | OpenAPI و contract tests |
| backup-disaster-recovery.md | EPIC-06 | backup، restore و DR |
| capacity-cost-metering.md | EPIC-10 | metering، quota و cost |
| catalog-lineage-quality.md | EPIC-08 | catalog، lineage و quality |
| database-core-schema-dictionary.md | Core Schema | شمای هسته و data dictionary |
| deployment-infrastructure-architecture.md | Platform Engineering | topology و deployment |
| domain-model-data-dictionary.md | Core Domain | مدل دامنه و فرهنگ داده |
| governance-ownership.md | EPIC-08 | مالکیت، stewardship و RACI |
| implementation-roadmap.md | Release Governance | roadmap و gateها |
| interoperability-marketplace.md | EPIC-11 | تبادل و marketplace |
| lifecycle-retention.md | Lifecycle | retention، archive و purge |
| local-agent-operations.md | EPIC-03 | نصب، ارتقا و عملیات Agent |
| local-agent-protocol.md | EPIC-03 | پروتکل امن Agent |
| multi-tenancy-data-protection.md | EPIC-01 | tenant isolation و حفاظت داده |
| observability-incident-management.md | EPIC-09 | metrics/logs/traces و incident |
| offline-sync-conflict.md | EPIC-07 | sync، checkpoint و conflict |
| operations-sla-support.md | EPIC-09/10 | SLA، پشتیبانی و runbook |
| product-requirements-use-cases.md | Product | PRD و use case |
| project-registry-lifecycle.md | EPIC-02 | چرخه عمر پروژه و منابع |
| rbac-abac-permission-matrix.md | EPIC-01 | ماتریس نقش و مجوز |
| reference-architecture-diagrams.md | Architecture | نمودارهای مرجع |
| requirements-traceability-implementation-backlog.md | Delivery Governance | backlog و traceability |
| sandbox-testing.md | QA/Sandbox | محیط آزمایش ایزوله |
| security-threat-model-compliance.md | EPIC-01 | threat model و compliance |
| service-portfolio.md | EPIC-10 | سبد خدمات |
| technical-data-model-api.md | Core/API | مدل و API |
| testing-acceptance-operations.md | QA/Release | آزمون و پذیرش |
| universal-platform-architecture.md | Architecture | معماری مستقل محصول |
| ux-information-architecture-workflows.md | UX/Workflow | IA و گردش‌کار |

> یادداشت اصلاحی: در فهرست فایل‌های مخزن طرح ۳۶ مسیر یکتا وجود دارد. جدول بالا اسناد را به حوزه‌های اجرایی متصل می‌کند؛ نام‌های تکرارشده در جدول صرفاً به علت نقش مشترک در چند حوزه‌اند و به معنی وجود فایل تکراری نیستند.

## ۵. Epicهای اجرایی و وابستگی‌ها

| Epic | دامنه | پیش‌نیاز مستقیم | دروازه تکمیل |
|---|---|---|---|
| EPIC-01 | Identity، tenant isolation، RBAC/ABAC، audit، secrets | ADRهای معماری، threat model، core schema | تست‌های منفی cross-tenant، privilege escalation، secret leakage و audit |
| EPIC-02 | Registry، project lifecycle، organization، environment، source | EPIC-01 و مدل دامنه | قیود یکتا، روابط، lifecycle و API tests |
| EPIC-03 | Control API، Local Agent، pairing، adapter | EPIC-01، EPIC-02، تصمیم stack | نصب واقعی، اتصال آزموده‌شده، revoke و conformance |
| EPIC-04 | Metadata discovery، schema snapshot، migration | EPIC-03 و adapter contract | diff، dry-run، migration و rollback روی موتورهای هدف |
| EPIC-05 | Job، workflow، queue، approval | EPIC-01، API و persistence | idempotency، retry، cancel، timeout و audit |
| EPIC-06 | Backup، restore، DR | EPIC-03، EPIC-05، storage/security | restore drill واقعی و اثبات RPO/RTO |
| EPIC-07 | Offline، Outbox/Inbox، sync و conflict | EPIC-01، EPIC-02، EPIC-05 | قطع/وصل، duplicate delivery، conflict و replay |
| EPIC-08 | Governance، catalog، lineage، quality | EPIC-02، EPIC-04 | کیفیت rule execution، lineage و مجوز دسترسی |
| EPIC-09 | Observability، alert، incident | API، Agent، Job و زیرساخت | correlation end-to-end و incident exercise |
| EPIC-10 | Service portfolio، SLA، usage، capacity/cost | EPIC-05، EPIC-09 | metering قابل تطبیق و گزارش SLA |
| EPIC-11 | Extension، integration، marketplace | EPIC-01، API، sandbox | امضا، permission، compatibility و isolation |
| EPIC-12 | AI، analytics و intelligent operations | EPIC-01، EPIC-08، EPIC-09، data governance | ارزیابی کیفیت، privacy، explainability و human approval |

## ۶. قواعد تکمیل و کنترل تغییر

1. هر نیازمندی شناسه پایدار دارد؛ حذف یا ادغام شناسه فقط با ADR و ثبت mapping مجاز است.
2. هر قابلیت باید به schema، API/event، UI/workflow، permission، audit، test و operational runbook متصل شود؛ هرکدام که کاربرد ندارد باید دلیل مستند داشته باشد.
3. وضعیت «تکمیل» تنها پس از عبور از تست خودکار، تست یکپارچه، تست امنیتی مرتبط و معیار پذیرش اعلام می‌شود.
4. Mock، داده نمونه و فرم ظاهری به‌عنوان قابلیت عملیاتی پذیرفته نمی‌شود.
5. migration دیتابیس باید versioned، قابل تکرار و دارای مسیر rollback یا recovery باشد.
6. هیچ secret در localStorage، IndexedDB، log، backup بدون رمزگذاری یا مخزن کد قرار نمی‌گیرد.
7. همه endpointها باید authentication، authorization در سطح object، tenant context، validation، rate limit متناسب، idempotency در عملیات مناسب و audit داشته باشند.
8. همه عملیات پرخطر باید Job/approval مناسب، ثبت نتیجه و مسیر recovery داشته باشند.
9. هر Adapter فقط برای نسخه‌های آزموده‌شده موتور، پشتیبانی رسمی اعلام می‌کند.
10. UI فقط وضعیت تأییدشده backend را نمایش می‌دهد؛ وضعیت نامعلوم نباید موفق نمایش داده شود.
11. تغییر در طرح tarhha نیازمند بازبینی این ماتریس در database است؛ تغییر اجرایی نباید به صورت خودکار طرح مرجع را تغییر دهد.
12. release فقط وقتی قابل انتشار است که migration، backup/restore، security review، observability و rollback متناسب با دامنه آن آماده باشد.

## ۷. معیار پوشش

- پوشش محورها: ۵۶ از ۵۶ محور صفحه مادر دارای شناسه و نگاشت هستند.
- پوشش اسناد: ۳۶ سند تخصصی به حوزه اجرایی متصل شده‌اند.
- پوشش کد: فقط قابلیت‌های موجود در نسخه ۰.۱.۰ به‌عنوان موجود محدود ثبت شده‌اند.
- تکمیل محصول: هنوز حاصل نشده و نباید با تکمیل ماتریس اشتباه گرفته شود.
