# مدل داده نسخه ۱ — فضای کاری محلی

تمام رکوردها دارای id پایدار از نوع UUID و schemaVersion هستند. زمان‌های createdAt و updatedAt در رکوردهای قابل تغییر با ISO-8601 ذخیره می‌شوند.

| Store | فیلدهای اصلی | ارتباط |
|---|---|---|
| organizations | id, name, code, kind, role, description | سازمان می‌تواند به چند پروژه مرتبط شود |
| projects | id, name, code, status, orgIds[], owner, description, tags | قلمرو مستقل؛ سازمان اختیاری و چندگانه |
| environments | id, name, projectId, type, location, description | متعلق به یک پروژه |
| sources | id, name, projectId, environmentId, engine, databaseName, hostLabel, connectionMode, status, owner | منبع داده در قلمرو پروژه |
| catalog | id, name, projectId, sourceId, assetType, classification, owner, description, keywords | دارایی متعلق به پروژه و در صورت نیاز منبع |
| audit | id, action, type, targetId, detail, at | رویداد محلی برای پیگیری |
| settings | id, workspaceName, ownerName, currency | تنظیمات فضای کاری |

## قیود نسخه ۱
- کد پروژه در رابط کاربری یکتا کنترل می‌شود؛ کنترل نهایی هم‌زمانی و uniqueness سمت سرور هنوز وجود ندارد.
- حذف پروژه دارای محیط، منبع یا دارایی وابسته مسدود می‌شود.
- سازمان‌ها اختیاری‌اند؛ پروژه مستقل مجاز است.
- روابط پروژه و سازمان به‌صورت آرایه شناسه در رکورد پروژه ذخیره می‌شود.
- فایل پشتیبان شامل تمام storeهاست. ورود فایل با شناسه تکراری، رکورد موجود را بازنویسی نمی‌کند و آن را رد می‌کند.
- این مدل فعلاً metadata است و شامل داده خام عملیاتی بانک‌های پروژه نیست.

## مسیر مهاجرت
هر تغییر ناسازگار در ساختار باید با افزایش DB_VERSION، migration صریح در onupgradeneeded، نسخه‌بندی بسته انتقال و آزمون بازیابی همراه باشد. تغییر شِما بدون migration ممنوع است.
