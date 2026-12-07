"""مولّد تلقائياً — مكتبة stac_valid لـ APL.

مكتبة stac_validator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stac_validator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STAC_VALID_FUNCS = {
    "ستاك_فاليداتور_باتش_فاليداتور_جلب_وبتيمال_وركير_عدد": "stac_validator.batch_validator.get_optimal_worker_count",
    "ستاك_فاليداتور_باتش_فاليداتور_فاليدات_ديكتس": "stac_validator.batch_validator.validate_dicts",
    "ستاك_فاليداتور_باتش_فاليداتور_فاليدات_كونكورينتلي": "stac_validator.batch_validator.validate_concurrently",
    "ستاك_فاليداتور_ستاك_فاليداتور_برينت_حدّث_ميساج": "stac_validator.stac_validator.print_update_message",
    "ستاك_فاليداتور_ستاك_فاليداتور_ريكورسيف_فاليداتيون_سوماري": "stac_validator.stac_validator.recursive_validation_summary",
    "ستاك_فاليداتور_ستاك_فاليداتور_عنصر_كوليكتيون_سوماري": "stac_validator.stac_validator.item_collection_summary",
    "ستاك_فاليداتور_ستاك_فاليداتور_فورمات_دوراتيون": "stac_validator.stac_validator.format_duration",
    "ستاك_فاليداتور_ستاك_فاليداتور_كوليكتيونس_سوماري": "stac_validator.stac_validator.collections_summary",
    "ستاك_فاليداتور_فاست_فاليداتور_بارس_جسون_بوينتير": "stac_validator.fast_validator.parse_json_pointer",
    "ستاك_فاليداتور_فاست_فاليداتور_بريفيتش_ستشيماس": "stac_validator.fast_validator.prefetch_schemas",
    "ستاك_فاليداتور_فاست_فاليداتور_جلب_ذاكرة_مؤقتة_ديريكتوري": "stac_validator.fast_validator.get_cache_directory",
    "ستاك_فاليداتور_فاست_فاليداتور_جلب_فاليداتور": "stac_validator.fast_validator.get_validator",
    "ستاك_فاليداتور_فاست_فاليداتور_جلب_لوكال_مسار_فور_وري": "stac_validator.fast_validator.get_local_path_for_uri",
    "ستاك_فاليداتور_فاست_فاليداتور_ستشيما_فيتش_ترانسينت_خطأ": "stac_validator.fast_validator.SchemaFetchTransientError",
    "ستاك_فاليداتور_فاست_فاليداتور_فاست_STAC_فاليداتيون_خطأ": "stac_validator.fast_validator.FastSTACValidationError",
    "ستاك_فاليداتور_فاست_فاليداتور_فاست_STAC_مولتي_فاليداتيون_خطأ": "stac_validator.fast_validator.FastSTACMultiValidationError",
    "ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور": "stac_validator.fast_validator.FastValidator",
    "ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل": "stac_validator.fast_validator.FastValidator.run",
    "ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل_ابي": "stac_validator.fast_validator.FastValidator.run_api",
    "ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل_ريكورسيف": "stac_validator.fast_validator.FastValidator.run_recursive",
    "ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل_قاموس": "stac_validator.fast_validator.FastValidator.run_dict",
    "ستاك_فاليداتور_فاست_فاليداتور_فيتش_ستشيما": "stac_validator.fast_validator.fetch_schema",
    "ستاك_فاليداتور_فاست_فاليداتور_كومبيل_ونروليد_ستشيما": "stac_validator.fast_validator.compile_unrolled_schema",
    "ستاك_فاليداتور_فاست_فاليداتور_وبتيميز_ستشيما_فور_كومبيلير": "stac_validator.fast_validator.optimize_schema_for_compiler",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات": "stac_validator.validate.StacValidate",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_إنشاء_لينكس_ميساج": "stac_validator.validate.StacValidate.create_links_message",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_إنشاء_ميساج": "stac_validator.validate.StacValidate.create_message",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_إنشاء_ير_مسج": "stac_validator.validate.StacValidate.create_err_msg",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_اسيتس_فاليداتور": "stac_validator.validate.StacValidate.assets_validator",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_افتراضي_فاليداتور": "stac_validator.validate.StacValidate.default_validator",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_بيدانتيك_فاليداتور": "stac_validator.validate.StacValidate.pydantic_validator",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_ريكورسيف_فاليداتور": "stac_validator.validate.StacValidate.recursive_validator",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_شغّل": "stac_validator.validate.StacValidate.run",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_عنصر_كوليكتيون": "stac_validator.validate.StacValidate.validate_item_collection",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_عنصر_كوليكتيون_قاموس": "stac_validator.validate.StacValidate.validate_item_collection_dict",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_قاموس": "stac_validator.validate.StacValidate.validate_dict",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_كوليكتيونس": "stac_validator.validate.StacValidate.validate_collections",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_كور_فاليداتور": "stac_validator.validate.StacValidate.core_validator",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_كوستوم_فاليداتور": "stac_validator.validate.StacValidate.custom_validator",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_لينكس_فاليداتور": "stac_validator.validate.StacValidate.links_validator",
    "ستاك_فاليداتور_فاليدات_ستاك_فاليدات_يكستينسيونس_فاليداتور": "stac_validator.validate.StacValidate.extensions_validator",
    "ستاك_فاليداتور_وتيليتيس_جلب_ستاك_نوع": "stac_validator.utilities.get_stac_type",
    "ستاك_فاليداتور_وتيليتيس_حمّل_ستشيما_إعداد": "stac_validator.utilities.load_schema_config",
    "ستاك_فاليداتور_وتيليتيس_ضبط_ستشيما_ادر": "stac_validator.utilities.set_schema_addr",
    "ستاك_فاليداتور_وتيليتيس_ضبط_ستشيما_ذاكرة_مؤقتة_حجم": "stac_validator.utilities.set_schema_cache_size",
    "ستاك_فاليداتور_وتيليتيس_فاليدات_ستاك_فيرسيون_فيلد": "stac_validator.utilities.validate_stac_version_field",
    "ستاك_فاليداتور_وتيليتيس_فاليدات_فيرسيون_فورمات": "stac_validator.utilities.validate_version_format",
    "ستاك_فاليداتور_وتيليتيس_فاليدات_ويث_ريف_ريسولفير": "stac_validator.utilities.validate_with_ref_resolver",
    "ستاك_فاليداتور_وتيليتيس_فيتش_اند_بارس_ستشيما": "stac_validator.utilities.fetch_and_parse_schema",
    "ستاك_فاليداتور_وتيليتيس_فيتش_اند_بارس_ملف": "stac_validator.utilities.fetch_and_parse_file",
    "ستاك_فاليداتور_وتيليتيس_فيتش_ستشيما_ويث_وفيريد": "stac_validator.utilities.fetch_schema_with_override",
    "ستاك_فاليداتور_وتيليتيس_لينك_ريكويست": "stac_validator.utilities.link_request",
    "ستاك_فاليداتور_وتيليتيس_مخزّن_ريتريف": "stac_validator.utilities.cached_retrieve",
    "ستاك_فاليداتور_وتيليتيس_هل_فاليد_ورل": "stac_validator.utilities.is_valid_url",
    "ستاك_فاليداتور_وتيليتيس_هل_ورل": "stac_validator.utilities.is_url",
    "ستاك_فاليداتور_وتيليتيس_يكستراكت_ريليفانت_ونيوف_خطأ": "stac_validator.utilities.extract_relevant_oneof_error",
}

STAC_VALID_CONSTS = {
    "ستاك_فاليداتور_فاست_فاليداتور_LOCAL_ستشيما_DIR": "stac_validator.fast_validator.LOCAL_SCHEMA_DIR",
    "ستاك_فاليداتور_فاست_فاليداتور_افتراضي_MAX_PAGES": "stac_validator.fast_validator.DEFAULT_MAX_PAGES",
    "ستاك_فاليداتور_وتيليتيس_افتراضي_ستشيما_CACHE_SIZE": "stac_validator.utilities.DEFAULT_SCHEMA_CACHE_SIZE",
}

IMPORT_MODULES = ['stac_validator', 'stac_validator.batch_validator', 'stac_validator.fast_validator', 'stac_validator.stac_validator', 'stac_validator.utilities', 'stac_validator.validate']
IMPORT_CHECK = r"(?<![\w.])(?:stac_validator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STAC_VALID_HELP = [
    "# stac_valid - مكتبة stac_validator للغة APL",
]

_STAC_VALID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stac_valid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STAC_VALID_CONSTS:
        return STAC_VALID_CONSTS[word]
    if word in STAC_VALID_FUNCS:
        return STAC_VALID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STAC_VALID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STAC_VALID_TOKEN.sub(_stac_valid_replace, text)
