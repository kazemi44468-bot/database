# Backlog اجرایی هماهنگ — نه جریان کاری

این backlog برای مدیریت موازی طراحی، پیاده‌سازی، آزمون و مستندسازی است. «هم‌زمان» به معنی مدیریت مشترک و پیشبرد مستقل کارهای بدون وابستگی است؛ نه دور زدن ترتیب فعال‌سازی و امنیت.

## جریان ۱ — زیرساخت و معماری اجرایی

- [ ] 1.1 تعیین deployment profiles: local, on-prem, hosted, hybrid, air-gapped.
- [ ] 1.2 PoC مقایسه Control API و Agent؛ ثبت معیار و شواهد.
- [ ] 1.3 CI برای lint، contract checks، unit/integration و security scans.
- [ ] 1.4 نسخه‌بندی configuration و migration.
- [ ] 1.5 بسته‌بندی reproducible و rollback.
- پذیرش: build تکرارپذیر، نصب تازه، ارتقای نسخه و rollback مستند.

## جریان ۲ — هویت و امنیت

- [ ] 2.1 مدل Principal، Membership، Tenant، Session و RoleBinding.
- [ ] 2.2 انتخاب Identity Provider با PoC و ADR.
- [ ] 2.3 tenant context معتبر و object-level authorization.
- [ ] 2.4 RBAC/ABAC و Separation of Duties.
- [ ] 2.5 secret abstraction و rotation.
- [ ] 2.6 audit append-only سمت سرویس.
- پذیرش: تست منفی دسترسی cross-tenant، privilege escalation، token revoke و عدم نشت secret.

## جریان ۳ — رجیستری و چرخه عمر

- [ ] 3.1 انتقال مدل موجود به Project/Organization relation چندبه‌چند.
- [ ] 3.2 tenant-aware unique constraints و lifecycle.
- [ ] 3.3 رجیستری environment، data source و ownership.
- [ ] 3.4 import adapter برای export نسخه ۰.۱.۰.
- [ ] 3.5 UI مبتنی بر API و نمایش وضعیت backend.
- پذیرش: ثبت/ویرایش/آرشیو end-to-end، مهاجرت بدون حذف و گزارش تعارض.

## جریان ۴ — Agent و اتصال DBMS

- [ ] 4.1 پروتکل enrollment، certificate، nonce، expiry و revoke.
- [ ] 4.2 Agent service برای OSهای هدف با least privilege.
- [ ] 4.3 adapter contract و capability matrix.
- [ ] 4.4 اتصال واقعی به موتورهای منتخب پس از PoC.
- [ ] 4.5 discovery و schema snapshot.
- پذیرش: اتصال واقعی، revoke، قطع شبکه و بازیابی Agent در محیط آزمایش.

## جریان ۵ — Job و Workflow

- [ ] 5.1 durable job state و attempt history.
- [ ] 5.2 queue و retry/backoff/dead-letter.
- [ ] 5.3 idempotency و cancellation.
- [ ] 5.4 approval و segregation of duties.
- [ ] 5.5 migration planning، dry-run و rollback.
- پذیرش: restart worker، duplicate request و failure recovery بدون اجرای دوگانه.

## جریان ۶ — Backup و Disaster Recovery

- [ ] 6.1 سیاست full/incremental/logical/physical بر اساس موتور.
- [ ] 6.2 manifest، digest، encryption و retention.
- [ ] 6.3 هماهنگی backup از طریق Agent/Job.
- [ ] 6.4 restore در محیط ایزوله و verify.
- [ ] 6.5 RPO/RTO و restore drills.
- پذیرش: restore واقعی از artifact و گزارش صحت؛ فایل metadata به‌عنوان dump معرفی نشود.

## جریان ۷ — Offline و Synchronization

- [ ] 7.1 Outbox/Inbox پایدار و checkpoint.
- [ ] 7.2 idempotent ingest و replay protection.
- [ ] 7.3 tombstone و version conflict.
- [ ] 7.4 policy حل تعارض و مسیر human review.
- [ ] 7.5 reconciliation پس از قطع طولانی.
- پذیرش: تست duplicate، out-of-order، network partition و دو تغییر هم‌زمان.

## جریان ۸ — Governance، Catalog و Observability

- [ ] 8.1 owner/steward و classification.
- [ ] 8.2 catalog assets/fields و metadata provenance.
- [ ] 8.3 lineage و quality rules.
- [ ] 8.4 metrics/logs/traces با tenant-safe labels.
- [ ] 8.5 alert، incident و runbook.
- پذیرش: lineage قابل ردیابی، اجرای quality rule، correlation end-to-end و incident drill.

## جریان ۹ — Service، Extensibility و AI

- [ ] 9.1 service portfolio، SLO/SLA و support tiers.
- [ ] 9.2 quota، usage event و cost allocation.
- [ ] 9.3 extension manifest، signature و permission.
- [ ] 9.4 sandbox و compatibility testing.
- [ ] 9.5 AI/analytics با کنترل privacy و human approval.
- پذیرش: usage reconciliation، extension isolation و AI evaluation با معیار کیفیت و امنیت.

## برنامه اجرای موازی

| بازه کاری | جریان‌های موازی | قفل فعال‌سازی |
|---|---|---|
| پایه | ۱، ۲، ۳، ۴، ۸ و ۹: طراحی، PoC و قراردادها | هیچ اتصال عملیاتی قبل از جریان ۲ و ۴ |
| هسته | ۱، ۲، ۳، ۵، ۶: کد و آزمون | Job و Backup به هویت و Agent وابسته‌اند |
| توزیع‌شده | ۴، ۵، ۶، ۷، ۸ | sync عملیاتی به identity، event و registry وابسته است |
| تکمیل | ۸، ۹ و hardening همه جریان‌ها | AI و marketplace بعد از policy، audit و sandbox |

## گزارش وضعیت

هر کارت باید وضعیت یکی از این موارد را داشته باشد: Not started، In design، In PoC، In implementation، In review، Accepted، Blocked. درصد پیشرفت بدون شواهد commit/test/acceptance گزارش نمی‌شود.
