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
- **v0.3 — الشعارات الرسمية (أُزيلت)**: كانت زخرفة الهيدر (Hero) تعرض أيقونات رسمية للأدوات Photoshop و Illustrator و Lightroom و Figma و Canva، وأُلغيت بناءً على طلبه المباشر — الهيدر يعود حالياً بدون أي شعارات رسمية عائمة.
  - أزيلت أيضاً صور الأيقونات الرسمية (badge-ps / badge-ai / badge-lr / badge-figma / badge-canva) من `images/` وCSS وJS التابع لها، والصور القديمة لا تُرَدّ للموقع.
