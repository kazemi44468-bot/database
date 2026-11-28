# معماری اجرایی نسخه آغازین

## جایگاه مخازن
- مخزن database محل انحصاری کد و انتشار نرم‌افزار است.
- مخزن tarhha مرجع نیازمندی، معماری محصول و اسناد مصوب باقی می‌ماند.
- هیچ کد اجرایی یا صفحه محصول در مخزن tarhha ساخته نمی‌شود.

## معماری تحویل‌شده
نسخه ۰.۱.۰ یک Control Plane محلی و مرورگرمحور است:
- رابط کاربری: HTML/CSS/JavaScript بومی، بدون framework یا CDN.
- زبان و جهت: فارسی، RTL، فونت محلی Vazirmatn.
- ذخیره‌سازی: IndexedDB با object storeهای مستقل برای پروژه، سازمان، محیط، منبع، کاتالوگ، ممیزی و تنظیمات.
- شناسه رکورد: UUID.
- نسخه شِما: ۱.
- انتقال: بسته JSON شامل نام قالب، نسخه شِما، زمان تولید، مجموعه رکوردها و checksum هنگام پشتیبانی مرورگر.
- آفلاین: Service Worker پوسته و فونت‌ها را cache می‌کند؛ داده‌ها در IndexedDB می‌مانند.

## مرزبندی Control Plane و Data Plane
Control Plane فعلی فراداده مدیریتی و شناسنامه دارایی‌ها را نگهداری می‌کند. هیچ اتصال مستقیم از مرورگر به پورت دیتابیس انجام نمی‌شود. Data Plane پروژه‌ها مستقل باقی می‌ماند و اتصال عملیاتی بعدی از Local Agent یا Control API عبور خواهد کرد.

## امنیت
- هیچ رمز عبور، کلید یا connection string حساس در فرم‌ها یا IndexedDB ذخیره نمی‌شود.
- وضعیت اتصال در این نسخه صرفاً شناسنامه‌ای است و نتیجه آزمون اتصال نیست.
- دفتر ممیزی محلی برای پیگیری کاربرانه است و تضمین append-only یا tamper resistance ندارد.
- جداسازی چند tenant، احراز هویت، RBAC/ABAC و کنترل سمت سرور هنوز در این نسخه فعال نیست.
- پیش از ورود داده حساس یا بهره‌برداری چندکاربره، Agent و API امن باید تکمیل شوند.

## طرح تکامل
۱. تثبیت مدل هویت، tenant context و permission enforcement در API.
۲. PoC عامل محلی Windows/Linux و pairing امن دستگاه.
۳. Adapter نسخه‌دار و اتصال آزموده‌شده SQLite و MySQL/MariaDB.
۴. metadata discovery، schema snapshot و migration plan.
۵. Job queue، idempotency، cancellation و audit سمت سرور.
۶. backup/restore فیزیکی، رمزگذاری، checksum و restore drill.
۷. Outbox/Inbox، checkpoint، conflict case و همگام‌سازی.
۸. کاتالوگ کیفیت، lineage، observability، افزونه‌ها و تحلیل.

## تصمیم‌های فنی باز
زبان و چارچوب Agent، فناوری Control API، Secret Vault، پایگاه داده فراداده مرکزی، ارائه‌دهنده هویت، صف عملیات، بسته‌بندی نصب، امضای افزونه و اهداف SLA/RPO/RTO تا اجرای PoC و ثبت ADR باز می‌مانند.
