# موقع MT — النشر على GitHub Pages مع لوحة تحكم شغالة

## محتويات المجلد
- `index.html` : الموقع كامل ولوحة التحكم.
- `data.json`  : بيانات المشاريع والشركات (تتعدل تلقائياً من لوحة التحكم).
- `images/`    : الصور.
- `.nojekyll`  : ملف فاضي، خله موجود.

## 1) النشر
1. في github.com اعمل **New repository** بإسم مثل `portfolio` وخله **Public**.
2. اضغط **uploading an existing file** واسحب **كل** محتويات المجلد (index.html و data.json ومجلد images و .nojekyll).
3. **Commit changes**.
4. **Settings ← Pages ← Deploy from a branch** ← فرع `main` والمجلد `/ (root)` ← **Save**.
5. بعد دقيقة يطلع الرابط: `https://اسم-حسابك.github.io/portfolio/`

## 2) تفعيل لوحة التحكم (مرة وحدة)
1. افتح: https://github.com/settings/personal-access-tokens/new
2. **Repository access** ← **Only select repositories** ← اختر مستودع الموقع.
3. **Permissions ← Repository permissions ← Contents** ← **Read and write**.
4. **Generate token** وانسخه (ما يظهر مرة ثانية).
5. افتح موقعك وأضف `#admin` في آخر الرابط: `https://اسم-حسابك.github.io/portfolio/#admin`
6. الصق التوكن، تأكد من اسم المستودع (`اسم-حسابك/portfolio`)، واضغط **دخول**.

التوكن يتحفظ في متصفحك أنت بس، وزر "خروج" يمسحه.

## 3) التعديل اليومي
من `#admin`: أضف أو عدّل أو احذف المشاريع، ارفع الغلاف والصور، رتّبها، عدّل الأيقونات والأوصاف، وأدر شريط الشركات. اضغط **حفظ ونشر**، وتظهر التغييرات للزوار بعد دقيقة أو دقيقتين.

## ملاحظات
- الحفظ يرسل كل شي في commit واحد (الصور و data.json).
- الصيغ المدعومة للصور: PNG و JPG و WebP.
- الصور المحذوفة من الموقع تبقى ملفاتها في مجلد images (ما تضر)، وتقدر تمسحها من GitHub يدوياً.
- لا تعطي التوكن لأحد، ولا تحطه في أي ملف.

## الإصدار (سجل الإصدارات)
- **v0.3 — الشعارات الرسمية**: زخرفة الهيدر (Hero) تستخدم الآن أيقونات رسمية لكل أداة كما وردت من المالك: Photoshop و Illustrator و Lightroom و Figma و Canva — كل الأيقونات بصيغة موحّدة: شعار واحد بلا أي حاوية (بدون لوح أبيض أو ظل)، بنفس اللون المسطّح لكل الأيقونات (لون التمييز الأساسي #6d4aff)، بعرض أكبر قليلاً (68px)، عائمة بجانب الـ hero لا فوقه، بحركة تسبح عشوائية، ومخفية تحت 1200px وتحترم reduced-motion.
  - الأيقونات الرسمية مُحوّلة إلى أشكال مسطحة واحدة اللون (silhouettes) ومضمّنة كملفات صور PNG داخل `images/` (badge-ps-mono / badge-ai-mono / badge-lr-mono / badge-figma-mono / badge-canva-mono).
  - الملفات الأصلية (badge-ps/ai/lr/figma/canva.png) تبقى في `images/` كما هي للرجوع إليها.
  - لم نستخدم InDesign هنا لأنه لا يملك أيقونة رسمية في هذا التكرار — يُضاف عند توافرها.
