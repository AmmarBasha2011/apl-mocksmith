Last updated: 2026-12-08

# مكتبة mocksmith للغة APL

مكتبة mocksmith للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mocksmith`.

## التثبيت

```
عمار مكتبة تحميل mocksmith
```

أو من داخل مشروعك:

```apl
استورد mocksmith
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mocksmith`، فلازم تكون متسطبة:

```
pip install mocksmith
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 73، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موكسميث_أنواع_بولين_بولين` | `mocksmith.types.boolean.Boolean` | دالة |
| `موكسميث_أنواع_بيناري_بلوب` | `mocksmith.types.binary.Blob` | دالة |
| `موكسميث_أنواع_بيناري_بيناري` | `mocksmith.types.binary.Binary` | دالة |
| `موكسميث_أنواع_بيناري_فار_بيناري` | `mocksmith.types.binary.VarBinary` | دالة |
| `موكسميث_أنواع_تيمبورال_تاريخ` | `mocksmith.types.temporal.Date` | دالة |
| `موكسميث_أنواع_تيمبورال_تاريخ_ووقت` | `mocksmith.types.temporal.DateTime` | دالة |
| `موكسميث_أنواع_تيمبورال_تيميستامب` | `mocksmith.types.temporal.Timestamp` | دالة |
| `موكسميث_أنواع_تيمبورال_وقت` | `mocksmith.types.temporal.Time` | دالة |
| `موكسميث_أنواع_نص_حرف` | `mocksmith.types.string.Char` | دالة |
| `موكسميث_أنواع_نص_فارتشار` | `mocksmith.types.string.Varchar` | دالة |
| `موكسميث_أنواع_نص_نص` | `mocksmith.types.string.Text` | دالة |
| `موكسميث_أنواع_نوميريك_بوسيتيف_موني` | `mocksmith.types.numeric.PositiveMoney` | دالة |
| `موكسميث_أنواع_نوميريك_بوسيتيف_ينتيجير` | `mocksmith.types.numeric.PositiveInteger` | دالة |
| `موكسميث_أنواع_نوميريك_بيج_صحيح` | `mocksmith.types.numeric.BigInt` | دالة |
| `موكسميث_أنواع_نوميريك_تيني_صحيح` | `mocksmith.types.numeric.TinyInt` | دالة |
| `موكسميث_أنواع_نوميريك_داوبل` | `mocksmith.types.numeric.Double` | دالة |
| `موكسميث_أنواع_نوميريك_ديسيمال_نوع` | `mocksmith.types.numeric.DecimalType` | دالة |
| `موكسميث_أنواع_نوميريك_ريل` | `mocksmith.types.numeric.Real` | دالة |
| `موكسميث_أنواع_نوميريك_سمال_صحيح` | `mocksmith.types.numeric.SmallInt` | دالة |
| `موكسميث_أنواع_نوميريك_عشري` | `mocksmith.types.numeric.Float` | دالة |
| `موكسميث_أنواع_نوميريك_كونسترينيد_ديسيمال` | `mocksmith.types.numeric.ConstrainedDecimal` | دالة |
| `موكسميث_أنواع_نوميريك_كونسترينيد_عشري` | `mocksmith.types.numeric.ConstrainedFloat` | دالة |
| `موكسميث_أنواع_نوميريك_كونسترينيد_موني` | `mocksmith.types.numeric.ConstrainedMoney` | دالة |
| `موكسميث_أنواع_نوميريك_موني` | `mocksmith.types.numeric.Money` | دالة |
| `موكسميث_أنواع_نوميريك_نوميريك` | `mocksmith.types.numeric.Numeric` | دالة |
| `موكسميث_أنواع_نوميريك_نون_بوسيتيف_ينتيجير` | `mocksmith.types.numeric.NonPositiveInteger` | دالة |
| `موكسميث_أنواع_نوميريك_نون_نيجاتيف_موني` | `mocksmith.types.numeric.NonNegativeMoney` | دالة |
| `موكسميث_أنواع_نوميريك_نون_نيجاتيف_ينتيجير` | `mocksmith.types.numeric.NonNegativeInteger` | دالة |
| `موكسميث_أنواع_نوميريك_نيجاتيف_ينتيجير` | `mocksmith.types.numeric.NegativeInteger` | دالة |
| `موكسميث_أنواع_نوميريك_ينتيجير` | `mocksmith.types.numeric.Integer` | دالة |
| `موكسميث_انوتاتيونس_بلوب` | `mocksmith.annotations.Blob` | دالة |
| `موكسميث_انوتاتيونس_بوسيتيف_موني` | `mocksmith.annotations.PositiveMoney` | دالة |
| `موكسميث_انوتاتيونس_بوسيتيف_ينتيجير` | `mocksmith.annotations.PositiveInteger` | دالة |
| `موكسميث_انوتاتيونس_بولين` | `mocksmith.annotations.Boolean` | دالة |
| `موكسميث_انوتاتيونس_بيج_صحيح` | `mocksmith.annotations.BigInt` | دالة |
| `موكسميث_انوتاتيونس_بيناري` | `mocksmith.annotations.Binary` | دالة |
| `موكسميث_انوتاتيونس_تاريخ` | `mocksmith.annotations.Date` | دالة |
| `موكسميث_انوتاتيونس_تاريخ_ووقت` | `mocksmith.annotations.DateTime` | دالة |
| `موكسميث_انوتاتيونس_تيميستامب` | `mocksmith.annotations.Timestamp` | دالة |
| `موكسميث_انوتاتيونس_تيني_صحيح` | `mocksmith.annotations.TinyInt` | دالة |
| `موكسميث_انوتاتيونس_حرف` | `mocksmith.annotations.Char` | دالة |
| `موكسميث_انوتاتيونس_داوبل` | `mocksmith.annotations.Double` | دالة |
| `موكسميث_انوتاتيونس_ديسيمال_نوع` | `mocksmith.annotations.DecimalType` | دالة |
| `موكسميث_انوتاتيونس_ريل` | `mocksmith.annotations.Real` | دالة |
| `موكسميث_انوتاتيونس_سمال_صحيح` | `mocksmith.annotations.SmallInt` | دالة |
| `موكسميث_انوتاتيونس_عشري` | `mocksmith.annotations.Float` | دالة |
| `موكسميث_انوتاتيونس_فار_بيناري` | `mocksmith.annotations.VarBinary` | دالة |
| `موكسميث_انوتاتيونس_فارتشار` | `mocksmith.annotations.Varchar` | دالة |
| `موكسميث_انوتاتيونس_كونسترينيد_ديسيمال` | `mocksmith.annotations.ConstrainedDecimal` | دالة |
| `موكسميث_انوتاتيونس_كونسترينيد_عشري` | `mocksmith.annotations.ConstrainedFloat` | دالة |
| `موكسميث_انوتاتيونس_كونسترينيد_موني` | `mocksmith.annotations.ConstrainedMoney` | دالة |
| `موكسميث_انوتاتيونس_موني` | `mocksmith.annotations.Money` | دالة |
| `موكسميث_انوتاتيونس_نص` | `mocksmith.annotations.Text` | دالة |
| `موكسميث_انوتاتيونس_نون_بوسيتيف_ينتيجير` | `mocksmith.annotations.NonPositiveInteger` | دالة |
| `موكسميث_انوتاتيونس_نون_نيجاتيف_موني` | `mocksmith.annotations.NonNegativeMoney` | دالة |
| `موكسميث_انوتاتيونس_نون_نيجاتيف_ينتيجير` | `mocksmith.annotations.NonNegativeInteger` | دالة |
| `موكسميث_انوتاتيونس_نيجاتيف_ينتيجير` | `mocksmith.annotations.NegativeInteger` | دالة |
| `موكسميث_انوتاتيونس_وقت` | `mocksmith.annotations.Time` | دالة |
| `موكسميث_انوتاتيونس_ينتيجير` | `mocksmith.annotations.Integer` | دالة |
| `موكسميث_بيدانتيك_ينتيجراتيون_DB_موديل` | `mocksmith.pydantic_integration.DBModel` | دالة |
| `موكسميث_بيدانتيك_ينتيجراتيون_DB_نوع_انوتاتيون` | `mocksmith.pydantic_integration.DBTypeAnnotation` | دالة |
| `موكسميث_بيدانتيك_ينتيجراتيون_DB_نوع_فاليداتور` | `mocksmith.pydantic_integration.DBTypeValidator` | دالة |
| `موكسميث_ديكوراتورس_موكابل` | `mocksmith.decorators.mockable` | دالة |
| `موكسميث_سبيسياليزيد_جيوجرافيك_اضمم_كود` | `mocksmith.specialized.geographic.ZipCode` | دالة |
| `موكسميث_سبيسياليزيد_جيوجرافيك_حالة` | `mocksmith.specialized.geographic.State` | دالة |
| `موكسميث_سبيسياليزيد_جيوجرافيك_سيتي` | `mocksmith.specialized.geographic.City` | دالة |
| `موكسميث_سبيسياليزيد_جيوجرافيك_كاونتري_كود` | `mocksmith.specialized.geographic.CountryCode` | دالة |
| `موكسميث_سبيسياليزيد_كونتاكت_فون_رقم` | `mocksmith.specialized.contact.PhoneNumber` | دالة |
| `موكسميث_سبيسياليزيد_كونتاكت_يميل` | `mocksmith.specialized.contact.Email` | دالة |
| `موكسميث_موك_بويلدير_موك_بويلدير` | `mocksmith.mock_builder.MockBuilder` | دالة |
| `موكسميث_موك_بويلدير_موك_بويلدير_بويلد` | `mocksmith.mock_builder.MockBuilder.build` | دالة |
| `موكسميث_موك_بويلدير_موك_بويلدير_بويلد_كثير` | `mocksmith.mock_builder.MockBuilder.build_many` | دالة |
| `موكسميث_موك_بويلدير_موك_بويلدير_ويث_قيم` | `mocksmith.mock_builder.MockBuilder.with_values` | دالة |
| `موكسميث_MOCK_افيلابل` | `mocksmith.MOCK_AVAILABLE` | ثابت |
| `موكسميث_أنواع_بولين_بيدانتيك_افيلابل` | `mocksmith.types.boolean.PYDANTIC_AVAILABLE` | ثابت |
| `موكسميث_أنواع_بيناري_بيدانتيك_افيلابل` | `mocksmith.types.binary.PYDANTIC_AVAILABLE` | ثابت |
| `موكسميث_أنواع_تيمبورال_بيدانتيك_افيلابل` | `mocksmith.types.temporal.PYDANTIC_AVAILABLE` | ثابت |
| `موكسميث_أنواع_نص_بيدانتيك_افيلابل` | `mocksmith.types.string.PYDANTIC_AVAILABLE` | ثابت |
| `موكسميث_أنواع_نوميريك_بيدانتيك_افيلابل` | `mocksmith.types.numeric.PYDANTIC_AVAILABLE` | ثابت |
| `موكسميث_بيدانتيك_ينتيجراتيون_بيدانتيك_افيلابل` | `mocksmith.pydantic_integration.PYDANTIC_AVAILABLE` | ثابت |
