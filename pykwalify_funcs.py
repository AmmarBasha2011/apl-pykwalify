"""مولّد تلقائياً — مكتبة pykwalify لـ APL.

مكتبة pykwalify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pykwalify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYKWALIFY_FUNCS = {
    "بيكواليفي_أنواع_نص": "pykwalify.types.text",
    "بيكواليفي_أنواع_نص_ميتا": "pykwalify.types.TextMeta",
    "بيكواليفي_أنواع_نوع_كلاس": "pykwalify.types.type_class",
    "بيكواليفي_أنواع_هل_أي": "pykwalify.types.is_any",
    "بيكواليفي_أنواع_هل_بويلتين_نوع": "pykwalify.types.is_builtin_type",
    "بيكواليفي_أنواع_هل_تاريخ": "pykwalify.types.is_date",
    "بيكواليفي_أنواع_هل_تسلسل_الياس": "pykwalify.types.is_sequence_alias",
    "بيكواليفي_أنواع_هل_تيميستامب": "pykwalify.types.is_timestamp",
    "بيكواليفي_أنواع_هل_رقم": "pykwalify.types.is_number",
    "بيكواليفي_أنواع_هل_سكالار": "pykwalify.types.is_scalar",
    "بيكواليفي_أنواع_هل_سكالار_نوع": "pykwalify.types.is_scalar_type",
    "بيكواليفي_أنواع_هل_صحيح": "pykwalify.types.is_int",
    "بيكواليفي_أنواع_هل_عشري": "pykwalify.types.is_float",
    "بيكواليفي_أنواع_هل_كوريكت_نوع": "pykwalify.types.is_correct_type",
    "بيكواليفي_أنواع_هل_كوليكتيون": "pykwalify.types.is_collection",
    "بيكواليفي_أنواع_هل_كوليكتيون_نوع": "pykwalify.types.is_collection_type",
    "بيكواليفي_أنواع_هل_لاشيء": "pykwalify.types.is_none",
    "بيكواليفي_أنواع_هل_مابينج_الياس": "pykwalify.types.is_mapping_alias",
    "بيكواليفي_أنواع_هل_منطقي": "pykwalify.types.is_bool",
    "بيكواليفي_أنواع_هل_نص": "pykwalify.types.is_string",
    "بيكواليفي_أنواع_هل_نص_2": "pykwalify.types.is_text",
    "بيكواليفي_أنواع_هل_ورل": "pykwalify.types.is_url",
    "بيكواليفي_أنواع_هل_يميل": "pykwalify.types.is_email",
    "بيكواليفي_أنواع_هل_ينوم": "pykwalify.types.is_enum",
    "بيكواليفي_رول_رول": "pykwalify.rule.Rule",
    "بيكواليفي_رول_رول_تشيك_كونفليكتس": "pykwalify.rule.Rule.check_conflicts",
    "بيكواليفي_رول_رول_تشيك_نوع_كيوردس": "pykwalify.rule.Rule.check_type_keywords",
    "بيكواليفي_رول_رول_كيوردس": "pykwalify.rule.Rule.keywords",
    "بيكواليفي_رول_رول_ينيت": "pykwalify.rule.Rule.init",
    "بيكواليفي_رول_رول_ينيت_اسم_قيمة": "pykwalify.rule.Rule.init_name_value",
    "بيكواليفي_رول_رول_ينيت_اسيرت_قيمة": "pykwalify.rule.Rule.init_assert_value",
    "بيكواليفي_رول_رول_ينيت_افتراضي_قيمة": "pykwalify.rule.Rule.init_default_value",
    "بيكواليفي_رول_رول_ينيت_الو_يمبتي_طبّق": "pykwalify.rule.Rule.init_allow_empty_map",
    "بيكواليفي_رول_رول_ينيت_باتيرن_قيمة": "pykwalify.rule.Rule.init_pattern_value",
    "بيكواليفي_رول_رول_ينيت_تسلسل_قيمة": "pykwalify.rule.Rule.init_sequence_value",
    "بيكواليفي_رول_رول_ينيت_ديسك_قيمة": "pykwalify.rule.Rule.init_desc_value",
    "بيكواليفي_رول_رول_ينيت_ريكويريد_قيمة": "pykwalify.rule.Rule.init_required_value",
    "بيكواليفي_رول_رول_ينيت_طول_قيمة": "pykwalify.rule.Rule.init_length_value",
    "بيكواليفي_رول_رول_ينيت_فريد_قيمة": "pykwalify.rule.Rule.init_unique_value",
    "بيكواليفي_رول_رول_ينيت_فورمات_قيمة": "pykwalify.rule.Rule.init_format_value",
    "بيكواليفي_رول_رول_ينيت_فونك": "pykwalify.rule.Rule.init_func",
    "بيكواليفي_رول_رول_ينيت_فيرسيون": "pykwalify.rule.Rule.init_version",
    "بيكواليفي_رول_رول_ينيت_مابينج_قيمة": "pykwalify.rule.Rule.init_mapping_value",
    "بيكواليفي_رول_رول_ينيت_ماتشينج": "pykwalify.rule.Rule.init_matching",
    "بيكواليفي_رول_رول_ينيت_ماتشينج_رول": "pykwalify.rule.Rule.init_matching_rule",
    "بيكواليفي_رول_رول_ينيت_مدى_قيمة": "pykwalify.rule.Rule.init_range_value",
    "بيكواليفي_رول_رول_ينيت_نوع_قيمة": "pykwalify.rule.Rule.init_type_value",
    "بيكواليفي_رول_رول_ينيت_نولابل_قيمة": "pykwalify.rule.Rule.init_nullable_value",
    "بيكواليفي_رول_رول_ينيت_يدينت_قيمة": "pykwalify.rule.Rule.init_ident_value",
    "بيكواليفي_رول_رول_ينيت_يكسامبل": "pykwalify.rule.Rule.init_example",
    "بيكواليفي_رول_رول_ينيت_يكستينسيونس": "pykwalify.rule.Rule.init_extensions",
    "بيكواليفي_رول_رول_ينيت_ينوم_قيمة": "pykwalify.rule.Rule.init_enum_value",
    "بيكواليفي_كلي_بارس_كلي": "pykwalify.cli.parse_cli",
    "بيكواليفي_كلي_شغّل": "pykwalify.cli.run",
    "بيكواليفي_كلي_كلي_ينتريبوينت": "pykwalify.cli.cli_entrypoint",
    "بيكواليفي_كور_كور": "pykwalify.core.Core",
    "بيكواليفي_كور_كور_فاليدات": "pykwalify.core.Core.validate",
    "بيكواليفي_كومبات_ب": "pykwalify.compat.b",
    "بيكواليفي_كومبات_ناتيفيستر": "pykwalify.compat.nativestr",
    "بيكواليفي_كومبات_و": "pykwalify.compat.u",
    "بيكواليفي_يرورس_بي_كواليفي_استثناء": "pykwalify.errors.PyKwalifyException",
    "بيكواليفي_يرورس_رول_خطأ": "pykwalify.errors.RuleError",
    "بيكواليفي_يرورس_ستشيما_خطأ": "pykwalify.errors.SchemaError",
    "بيكواليفي_يرورس_ستشيما_كونفليكت": "pykwalify.errors.SchemaConflict",
    "بيكواليفي_يرورس_كور_خطأ": "pykwalify.errors.CoreError",
    "بيكواليفي_يرورس_نوت_تسلسل_خطأ": "pykwalify.errors.NotSequenceError",
    "بيكواليفي_يرورس_نوت_مابينج_خطأ": "pykwalify.errors.NotMappingError",
    "بيكواليفي_يرورس_ونكنون_خطأ": "pykwalify.errors.UnknownError",
    "بيكواليفي_ينيت_تسجيل": "pykwalify.init_logging",
}

PYKWALIFY_CONSTS = {
    "بيكواليفي_أنواع_افتراضي_TYPE": "pykwalify.types.DEFAULT_TYPE",
    "بيكواليفي_رول_افتراضي_TYPE": "pykwalify.rule.DEFAULT_TYPE",
}

IMPORT_MODULES = ['pykwalify', 'pykwalify.cli', 'pykwalify.compat', 'pykwalify.core', 'pykwalify.errors', 'pykwalify.rule', 'pykwalify.types']
IMPORT_CHECK = r"(?<![\w.])(?:pykwalify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYKWALIFY_HELP = [
    "# pykwalify - مكتبة pykwalify للغة APL",
]

_PYKWALIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pykwalify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYKWALIFY_CONSTS:
        return PYKWALIFY_CONSTS[word]
    if word in PYKWALIFY_FUNCS:
        return PYKWALIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYKWALIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYKWALIFY_TOKEN.sub(_pykwalify_replace, text)
