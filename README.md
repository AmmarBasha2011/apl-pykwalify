# مكتبة pykwalify للغة APL

مكتبة pykwalify للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pykwalify`.

## التثبيت

```
عمار مكتبة تحميل pykwalify
```

أو من داخل مشروعك:

```apl
استورد pykwalify
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pykwalify`، فلازم تكون متسطبة:

```
pip install pykwalify
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 69، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكواليفي_أنواع_نص` | `pykwalify.types.text` | دالة |
| `بيكواليفي_أنواع_نص_ميتا` | `pykwalify.types.TextMeta` | دالة |
| `بيكواليفي_أنواع_نوع_كلاس` | `pykwalify.types.type_class` | دالة |
| `بيكواليفي_أنواع_هل_أي` | `pykwalify.types.is_any` | دالة |
| `بيكواليفي_أنواع_هل_بويلتين_نوع` | `pykwalify.types.is_builtin_type` | دالة |
| `بيكواليفي_أنواع_هل_تاريخ` | `pykwalify.types.is_date` | دالة |
| `بيكواليفي_أنواع_هل_تسلسل_الياس` | `pykwalify.types.is_sequence_alias` | دالة |
| `بيكواليفي_أنواع_هل_تيميستامب` | `pykwalify.types.is_timestamp` | دالة |
| `بيكواليفي_أنواع_هل_رقم` | `pykwalify.types.is_number` | دالة |
| `بيكواليفي_أنواع_هل_سكالار` | `pykwalify.types.is_scalar` | دالة |
| `بيكواليفي_أنواع_هل_سكالار_نوع` | `pykwalify.types.is_scalar_type` | دالة |
| `بيكواليفي_أنواع_هل_صحيح` | `pykwalify.types.is_int` | دالة |
| `بيكواليفي_أنواع_هل_عشري` | `pykwalify.types.is_float` | دالة |
| `بيكواليفي_أنواع_هل_كوريكت_نوع` | `pykwalify.types.is_correct_type` | دالة |
| `بيكواليفي_أنواع_هل_كوليكتيون` | `pykwalify.types.is_collection` | دالة |
| `بيكواليفي_أنواع_هل_كوليكتيون_نوع` | `pykwalify.types.is_collection_type` | دالة |
| `بيكواليفي_أنواع_هل_لاشيء` | `pykwalify.types.is_none` | دالة |
| `بيكواليفي_أنواع_هل_مابينج_الياس` | `pykwalify.types.is_mapping_alias` | دالة |
| `بيكواليفي_أنواع_هل_منطقي` | `pykwalify.types.is_bool` | دالة |
| `بيكواليفي_أنواع_هل_نص` | `pykwalify.types.is_string` | دالة |
| `بيكواليفي_أنواع_هل_نص_2` | `pykwalify.types.is_text` | دالة |
| `بيكواليفي_أنواع_هل_ورل` | `pykwalify.types.is_url` | دالة |
| `بيكواليفي_أنواع_هل_يميل` | `pykwalify.types.is_email` | دالة |
| `بيكواليفي_أنواع_هل_ينوم` | `pykwalify.types.is_enum` | دالة |
| `بيكواليفي_رول_رول` | `pykwalify.rule.Rule` | دالة |
| `بيكواليفي_رول_رول_تشيك_كونفليكتس` | `pykwalify.rule.Rule.check_conflicts` | دالة |
| `بيكواليفي_رول_رول_تشيك_نوع_كيوردس` | `pykwalify.rule.Rule.check_type_keywords` | دالة |
| `بيكواليفي_رول_رول_كيوردس` | `pykwalify.rule.Rule.keywords` | دالة |
| `بيكواليفي_رول_رول_ينيت` | `pykwalify.rule.Rule.init` | دالة |
| `بيكواليفي_رول_رول_ينيت_اسم_قيمة` | `pykwalify.rule.Rule.init_name_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_اسيرت_قيمة` | `pykwalify.rule.Rule.init_assert_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_افتراضي_قيمة` | `pykwalify.rule.Rule.init_default_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_الو_يمبتي_طبّق` | `pykwalify.rule.Rule.init_allow_empty_map` | دالة |
| `بيكواليفي_رول_رول_ينيت_باتيرن_قيمة` | `pykwalify.rule.Rule.init_pattern_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_تسلسل_قيمة` | `pykwalify.rule.Rule.init_sequence_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_ديسك_قيمة` | `pykwalify.rule.Rule.init_desc_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_ريكويريد_قيمة` | `pykwalify.rule.Rule.init_required_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_طول_قيمة` | `pykwalify.rule.Rule.init_length_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_فريد_قيمة` | `pykwalify.rule.Rule.init_unique_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_فورمات_قيمة` | `pykwalify.rule.Rule.init_format_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_فونك` | `pykwalify.rule.Rule.init_func` | دالة |
| `بيكواليفي_رول_رول_ينيت_فيرسيون` | `pykwalify.rule.Rule.init_version` | دالة |
| `بيكواليفي_رول_رول_ينيت_مابينج_قيمة` | `pykwalify.rule.Rule.init_mapping_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_ماتشينج` | `pykwalify.rule.Rule.init_matching` | دالة |
| `بيكواليفي_رول_رول_ينيت_ماتشينج_رول` | `pykwalify.rule.Rule.init_matching_rule` | دالة |
| `بيكواليفي_رول_رول_ينيت_مدى_قيمة` | `pykwalify.rule.Rule.init_range_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_نوع_قيمة` | `pykwalify.rule.Rule.init_type_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_نولابل_قيمة` | `pykwalify.rule.Rule.init_nullable_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_يدينت_قيمة` | `pykwalify.rule.Rule.init_ident_value` | دالة |
| `بيكواليفي_رول_رول_ينيت_يكسامبل` | `pykwalify.rule.Rule.init_example` | دالة |
| `بيكواليفي_رول_رول_ينيت_يكستينسيونس` | `pykwalify.rule.Rule.init_extensions` | دالة |
| `بيكواليفي_رول_رول_ينيت_ينوم_قيمة` | `pykwalify.rule.Rule.init_enum_value` | دالة |
| `بيكواليفي_كلي_بارس_كلي` | `pykwalify.cli.parse_cli` | دالة |
| `بيكواليفي_كلي_شغّل` | `pykwalify.cli.run` | دالة |
| `بيكواليفي_كلي_كلي_ينتريبوينت` | `pykwalify.cli.cli_entrypoint` | دالة |
| `بيكواليفي_كور_كور` | `pykwalify.core.Core` | دالة |
| `بيكواليفي_كور_كور_فاليدات` | `pykwalify.core.Core.validate` | دالة |
| `بيكواليفي_كومبات_ب` | `pykwalify.compat.b` | دالة |
| `بيكواليفي_كومبات_ناتيفيستر` | `pykwalify.compat.nativestr` | دالة |
| `بيكواليفي_كومبات_و` | `pykwalify.compat.u` | دالة |
| `بيكواليفي_يرورس_بي_كواليفي_استثناء` | `pykwalify.errors.PyKwalifyException` | دالة |
| `بيكواليفي_يرورس_رول_خطأ` | `pykwalify.errors.RuleError` | دالة |
| `بيكواليفي_يرورس_ستشيما_خطأ` | `pykwalify.errors.SchemaError` | دالة |
| `بيكواليفي_يرورس_ستشيما_كونفليكت` | `pykwalify.errors.SchemaConflict` | دالة |
| `بيكواليفي_يرورس_كور_خطأ` | `pykwalify.errors.CoreError` | دالة |
| `بيكواليفي_يرورس_نوت_تسلسل_خطأ` | `pykwalify.errors.NotSequenceError` | دالة |
| `بيكواليفي_يرورس_نوت_مابينج_خطأ` | `pykwalify.errors.NotMappingError` | دالة |
| `بيكواليفي_يرورس_ونكنون_خطأ` | `pykwalify.errors.UnknownError` | دالة |
| `بيكواليفي_ينيت_تسجيل` | `pykwalify.init_logging` | دالة |
| `بيكواليفي_أنواع_افتراضي_TYPE` | `pykwalify.types.DEFAULT_TYPE` | ثابت |
| `بيكواليفي_رول_افتراضي_TYPE` | `pykwalify.rule.DEFAULT_TYPE` | ثابت |
