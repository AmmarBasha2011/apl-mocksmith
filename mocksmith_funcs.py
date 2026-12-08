"""مولّد تلقائياً — مكتبة mocksmith لـ APL.

مكتبة mocksmith للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mocksmith، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOCKSMITH_FUNCS = {
    "موكسميث_أنواع_بولين_بولين": "mocksmith.types.boolean.Boolean",
    "موكسميث_أنواع_بيناري_بلوب": "mocksmith.types.binary.Blob",
    "موكسميث_أنواع_بيناري_بيناري": "mocksmith.types.binary.Binary",
    "موكسميث_أنواع_بيناري_فار_بيناري": "mocksmith.types.binary.VarBinary",
    "موكسميث_أنواع_تيمبورال_تاريخ": "mocksmith.types.temporal.Date",
    "موكسميث_أنواع_تيمبورال_تاريخ_ووقت": "mocksmith.types.temporal.DateTime",
    "موكسميث_أنواع_تيمبورال_تيميستامب": "mocksmith.types.temporal.Timestamp",
    "موكسميث_أنواع_تيمبورال_وقت": "mocksmith.types.temporal.Time",
    "موكسميث_أنواع_نص_حرف": "mocksmith.types.string.Char",
    "موكسميث_أنواع_نص_فارتشار": "mocksmith.types.string.Varchar",
    "موكسميث_أنواع_نص_نص": "mocksmith.types.string.Text",
    "موكسميث_أنواع_نوميريك_بوسيتيف_موني": "mocksmith.types.numeric.PositiveMoney",
    "موكسميث_أنواع_نوميريك_بوسيتيف_ينتيجير": "mocksmith.types.numeric.PositiveInteger",
    "موكسميث_أنواع_نوميريك_بيج_صحيح": "mocksmith.types.numeric.BigInt",
    "موكسميث_أنواع_نوميريك_تيني_صحيح": "mocksmith.types.numeric.TinyInt",
    "موكسميث_أنواع_نوميريك_داوبل": "mocksmith.types.numeric.Double",
    "موكسميث_أنواع_نوميريك_ديسيمال_نوع": "mocksmith.types.numeric.DecimalType",
    "موكسميث_أنواع_نوميريك_ريل": "mocksmith.types.numeric.Real",
    "موكسميث_أنواع_نوميريك_سمال_صحيح": "mocksmith.types.numeric.SmallInt",
    "موكسميث_أنواع_نوميريك_عشري": "mocksmith.types.numeric.Float",
    "موكسميث_أنواع_نوميريك_كونسترينيد_ديسيمال": "mocksmith.types.numeric.ConstrainedDecimal",
    "موكسميث_أنواع_نوميريك_كونسترينيد_عشري": "mocksmith.types.numeric.ConstrainedFloat",
    "موكسميث_أنواع_نوميريك_كونسترينيد_موني": "mocksmith.types.numeric.ConstrainedMoney",
    "موكسميث_أنواع_نوميريك_موني": "mocksmith.types.numeric.Money",
    "موكسميث_أنواع_نوميريك_نوميريك": "mocksmith.types.numeric.Numeric",
    "موكسميث_أنواع_نوميريك_نون_بوسيتيف_ينتيجير": "mocksmith.types.numeric.NonPositiveInteger",
    "موكسميث_أنواع_نوميريك_نون_نيجاتيف_موني": "mocksmith.types.numeric.NonNegativeMoney",
    "موكسميث_أنواع_نوميريك_نون_نيجاتيف_ينتيجير": "mocksmith.types.numeric.NonNegativeInteger",
    "موكسميث_أنواع_نوميريك_نيجاتيف_ينتيجير": "mocksmith.types.numeric.NegativeInteger",
    "موكسميث_أنواع_نوميريك_ينتيجير": "mocksmith.types.numeric.Integer",
    "موكسميث_انوتاتيونس_بلوب": "mocksmith.annotations.Blob",
    "موكسميث_انوتاتيونس_بوسيتيف_موني": "mocksmith.annotations.PositiveMoney",
    "موكسميث_انوتاتيونس_بوسيتيف_ينتيجير": "mocksmith.annotations.PositiveInteger",
    "موكسميث_انوتاتيونس_بولين": "mocksmith.annotations.Boolean",
    "موكسميث_انوتاتيونس_بيج_صحيح": "mocksmith.annotations.BigInt",
    "موكسميث_انوتاتيونس_بيناري": "mocksmith.annotations.Binary",
    "موكسميث_انوتاتيونس_تاريخ": "mocksmith.annotations.Date",
    "موكسميث_انوتاتيونس_تاريخ_ووقت": "mocksmith.annotations.DateTime",
    "موكسميث_انوتاتيونس_تيميستامب": "mocksmith.annotations.Timestamp",
    "موكسميث_انوتاتيونس_تيني_صحيح": "mocksmith.annotations.TinyInt",
    "موكسميث_انوتاتيونس_حرف": "mocksmith.annotations.Char",
    "موكسميث_انوتاتيونس_داوبل": "mocksmith.annotations.Double",
    "موكسميث_انوتاتيونس_ديسيمال_نوع": "mocksmith.annotations.DecimalType",
    "موكسميث_انوتاتيونس_ريل": "mocksmith.annotations.Real",
    "موكسميث_انوتاتيونس_سمال_صحيح": "mocksmith.annotations.SmallInt",
    "موكسميث_انوتاتيونس_عشري": "mocksmith.annotations.Float",
    "موكسميث_انوتاتيونس_فار_بيناري": "mocksmith.annotations.VarBinary",
    "موكسميث_انوتاتيونس_فارتشار": "mocksmith.annotations.Varchar",
    "موكسميث_انوتاتيونس_كونسترينيد_ديسيمال": "mocksmith.annotations.ConstrainedDecimal",
    "موكسميث_انوتاتيونس_كونسترينيد_عشري": "mocksmith.annotations.ConstrainedFloat",
    "موكسميث_انوتاتيونس_كونسترينيد_موني": "mocksmith.annotations.ConstrainedMoney",
    "موكسميث_انوتاتيونس_موني": "mocksmith.annotations.Money",
    "موكسميث_انوتاتيونس_نص": "mocksmith.annotations.Text",
    "موكسميث_انوتاتيونس_نون_بوسيتيف_ينتيجير": "mocksmith.annotations.NonPositiveInteger",
    "موكسميث_انوتاتيونس_نون_نيجاتيف_موني": "mocksmith.annotations.NonNegativeMoney",
    "موكسميث_انوتاتيونس_نون_نيجاتيف_ينتيجير": "mocksmith.annotations.NonNegativeInteger",
    "موكسميث_انوتاتيونس_نيجاتيف_ينتيجير": "mocksmith.annotations.NegativeInteger",
    "موكسميث_انوتاتيونس_وقت": "mocksmith.annotations.Time",
    "موكسميث_انوتاتيونس_ينتيجير": "mocksmith.annotations.Integer",
    "موكسميث_بيدانتيك_ينتيجراتيون_DB_موديل": "mocksmith.pydantic_integration.DBModel",
    "موكسميث_بيدانتيك_ينتيجراتيون_DB_نوع_انوتاتيون": "mocksmith.pydantic_integration.DBTypeAnnotation",
    "موكسميث_بيدانتيك_ينتيجراتيون_DB_نوع_فاليداتور": "mocksmith.pydantic_integration.DBTypeValidator",
    "موكسميث_ديكوراتورس_موكابل": "mocksmith.decorators.mockable",
    "موكسميث_سبيسياليزيد_جيوجرافيك_اضمم_كود": "mocksmith.specialized.geographic.ZipCode",
    "موكسميث_سبيسياليزيد_جيوجرافيك_حالة": "mocksmith.specialized.geographic.State",
    "موكسميث_سبيسياليزيد_جيوجرافيك_سيتي": "mocksmith.specialized.geographic.City",
    "موكسميث_سبيسياليزيد_جيوجرافيك_كاونتري_كود": "mocksmith.specialized.geographic.CountryCode",
    "موكسميث_سبيسياليزيد_كونتاكت_فون_رقم": "mocksmith.specialized.contact.PhoneNumber",
    "موكسميث_سبيسياليزيد_كونتاكت_يميل": "mocksmith.specialized.contact.Email",
    "موكسميث_موك_بويلدير_موك_بويلدير": "mocksmith.mock_builder.MockBuilder",
    "موكسميث_موك_بويلدير_موك_بويلدير_بويلد": "mocksmith.mock_builder.MockBuilder.build",
    "موكسميث_موك_بويلدير_موك_بويلدير_بويلد_كثير": "mocksmith.mock_builder.MockBuilder.build_many",
    "موكسميث_موك_بويلدير_موك_بويلدير_ويث_قيم": "mocksmith.mock_builder.MockBuilder.with_values",
}

MOCKSMITH_CONSTS = {
    "موكسميث_MOCK_افيلابل": "mocksmith.MOCK_AVAILABLE",
    "موكسميث_أنواع_بولين_بيدانتيك_افيلابل": "mocksmith.types.boolean.PYDANTIC_AVAILABLE",
    "موكسميث_أنواع_بيناري_بيدانتيك_افيلابل": "mocksmith.types.binary.PYDANTIC_AVAILABLE",
    "موكسميث_أنواع_تيمبورال_بيدانتيك_افيلابل": "mocksmith.types.temporal.PYDANTIC_AVAILABLE",
    "موكسميث_أنواع_نص_بيدانتيك_افيلابل": "mocksmith.types.string.PYDANTIC_AVAILABLE",
    "موكسميث_أنواع_نوميريك_بيدانتيك_افيلابل": "mocksmith.types.numeric.PYDANTIC_AVAILABLE",
    "موكسميث_بيدانتيك_ينتيجراتيون_بيدانتيك_افيلابل": "mocksmith.pydantic_integration.PYDANTIC_AVAILABLE",
}

IMPORT_MODULES = ['mocksmith', 'mocksmith.annotations', 'mocksmith.decorators', 'mocksmith.mock_builder', 'mocksmith.mock_factory', 'mocksmith.pydantic_integration', 'mocksmith.specialized.contact', 'mocksmith.specialized.geographic', 'mocksmith.types.binary', 'mocksmith.types.boolean', 'mocksmith.types.numeric', 'mocksmith.types.string', 'mocksmith.types.temporal']
IMPORT_CHECK = r"(?<![\w.])(?:mocksmith)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOCKSMITH_HELP = [
    "# mocksmith - مكتبة mocksmith للغة APL",
]

_MOCKSMITH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mocksmith_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOCKSMITH_CONSTS:
        return MOCKSMITH_CONSTS[word]
    if word in MOCKSMITH_FUNCS:
        return MOCKSMITH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOCKSMITH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOCKSMITH_TOKEN.sub(_mocksmith_replace, text)
