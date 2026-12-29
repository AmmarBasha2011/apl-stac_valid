Last updated: 2026-12-07

# مكتبة stac_valid للغة APL

مكتبة stac_validator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stac_validator`.

## التثبيت

```
عمار مكتبة تحميل stac_valid
```

أو من داخل مشروعك:

```apl
استورد stac_validator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stac_validator`، فلازم تكون متسطبة:

```
pip install stac_valid
```

## الكلمات اللي بتضيفها

**59 عنصراً عربياً** (الدوال: 56، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستاك_فاليداتور_باتش_فاليداتور_جلب_وبتيمال_وركير_عدد` | `stac_validator.batch_validator.get_optimal_worker_count` | دالة |
| `ستاك_فاليداتور_باتش_فاليداتور_فاليدات_ديكتس` | `stac_validator.batch_validator.validate_dicts` | دالة |
| `ستاك_فاليداتور_باتش_فاليداتور_فاليدات_كونكورينتلي` | `stac_validator.batch_validator.validate_concurrently` | دالة |
| `ستاك_فاليداتور_ستاك_فاليداتور_برينت_حدّث_ميساج` | `stac_validator.stac_validator.print_update_message` | دالة |
| `ستاك_فاليداتور_ستاك_فاليداتور_ريكورسيف_فاليداتيون_سوماري` | `stac_validator.stac_validator.recursive_validation_summary` | دالة |
| `ستاك_فاليداتور_ستاك_فاليداتور_عنصر_كوليكتيون_سوماري` | `stac_validator.stac_validator.item_collection_summary` | دالة |
| `ستاك_فاليداتور_ستاك_فاليداتور_فورمات_دوراتيون` | `stac_validator.stac_validator.format_duration` | دالة |
| `ستاك_فاليداتور_ستاك_فاليداتور_كوليكتيونس_سوماري` | `stac_validator.stac_validator.collections_summary` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_بارس_جسون_بوينتير` | `stac_validator.fast_validator.parse_json_pointer` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_بريفيتش_ستشيماس` | `stac_validator.fast_validator.prefetch_schemas` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_جلب_ذاكرة_مؤقتة_ديريكتوري` | `stac_validator.fast_validator.get_cache_directory` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_جلب_فاليداتور` | `stac_validator.fast_validator.get_validator` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_جلب_لوكال_مسار_فور_وري` | `stac_validator.fast_validator.get_local_path_for_uri` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_ستشيما_فيتش_ترانسينت_خطأ` | `stac_validator.fast_validator.SchemaFetchTransientError` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فاست_STAC_فاليداتيون_خطأ` | `stac_validator.fast_validator.FastSTACValidationError` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فاست_STAC_مولتي_فاليداتيون_خطأ` | `stac_validator.fast_validator.FastSTACMultiValidationError` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور` | `stac_validator.fast_validator.FastValidator` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل` | `stac_validator.fast_validator.FastValidator.run` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل_ابي` | `stac_validator.fast_validator.FastValidator.run_api` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل_ريكورسيف` | `stac_validator.fast_validator.FastValidator.run_recursive` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فاست_فاليداتور_شغّل_قاموس` | `stac_validator.fast_validator.FastValidator.run_dict` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_فيتش_ستشيما` | `stac_validator.fast_validator.fetch_schema` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_كومبيل_ونروليد_ستشيما` | `stac_validator.fast_validator.compile_unrolled_schema` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_وبتيميز_ستشيما_فور_كومبيلير` | `stac_validator.fast_validator.optimize_schema_for_compiler` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات` | `stac_validator.validate.StacValidate` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_إنشاء_لينكس_ميساج` | `stac_validator.validate.StacValidate.create_links_message` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_إنشاء_ميساج` | `stac_validator.validate.StacValidate.create_message` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_إنشاء_ير_مسج` | `stac_validator.validate.StacValidate.create_err_msg` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_اسيتس_فاليداتور` | `stac_validator.validate.StacValidate.assets_validator` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_افتراضي_فاليداتور` | `stac_validator.validate.StacValidate.default_validator` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_بيدانتيك_فاليداتور` | `stac_validator.validate.StacValidate.pydantic_validator` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_ريكورسيف_فاليداتور` | `stac_validator.validate.StacValidate.recursive_validator` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_شغّل` | `stac_validator.validate.StacValidate.run` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_عنصر_كوليكتيون` | `stac_validator.validate.StacValidate.validate_item_collection` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_عنصر_كوليكتيون_قاموس` | `stac_validator.validate.StacValidate.validate_item_collection_dict` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_قاموس` | `stac_validator.validate.StacValidate.validate_dict` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_فاليدات_كوليكتيونس` | `stac_validator.validate.StacValidate.validate_collections` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_كور_فاليداتور` | `stac_validator.validate.StacValidate.core_validator` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_كوستوم_فاليداتور` | `stac_validator.validate.StacValidate.custom_validator` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_لينكس_فاليداتور` | `stac_validator.validate.StacValidate.links_validator` | دالة |
| `ستاك_فاليداتور_فاليدات_ستاك_فاليدات_يكستينسيونس_فاليداتور` | `stac_validator.validate.StacValidate.extensions_validator` | دالة |
| `ستاك_فاليداتور_وتيليتيس_جلب_ستاك_نوع` | `stac_validator.utilities.get_stac_type` | دالة |
| `ستاك_فاليداتور_وتيليتيس_حمّل_ستشيما_إعداد` | `stac_validator.utilities.load_schema_config` | دالة |
| `ستاك_فاليداتور_وتيليتيس_ضبط_ستشيما_ادر` | `stac_validator.utilities.set_schema_addr` | دالة |
| `ستاك_فاليداتور_وتيليتيس_ضبط_ستشيما_ذاكرة_مؤقتة_حجم` | `stac_validator.utilities.set_schema_cache_size` | دالة |
| `ستاك_فاليداتور_وتيليتيس_فاليدات_ستاك_فيرسيون_فيلد` | `stac_validator.utilities.validate_stac_version_field` | دالة |
| `ستاك_فاليداتور_وتيليتيس_فاليدات_فيرسيون_فورمات` | `stac_validator.utilities.validate_version_format` | دالة |
| `ستاك_فاليداتور_وتيليتيس_فاليدات_ويث_ريف_ريسولفير` | `stac_validator.utilities.validate_with_ref_resolver` | دالة |
| `ستاك_فاليداتور_وتيليتيس_فيتش_اند_بارس_ستشيما` | `stac_validator.utilities.fetch_and_parse_schema` | دالة |
| `ستاك_فاليداتور_وتيليتيس_فيتش_اند_بارس_ملف` | `stac_validator.utilities.fetch_and_parse_file` | دالة |
| `ستاك_فاليداتور_وتيليتيس_فيتش_ستشيما_ويث_وفيريد` | `stac_validator.utilities.fetch_schema_with_override` | دالة |
| `ستاك_فاليداتور_وتيليتيس_لينك_ريكويست` | `stac_validator.utilities.link_request` | دالة |
| `ستاك_فاليداتور_وتيليتيس_مخزّن_ريتريف` | `stac_validator.utilities.cached_retrieve` | دالة |
| `ستاك_فاليداتور_وتيليتيس_هل_فاليد_ورل` | `stac_validator.utilities.is_valid_url` | دالة |
| `ستاك_فاليداتور_وتيليتيس_هل_ورل` | `stac_validator.utilities.is_url` | دالة |
| `ستاك_فاليداتور_وتيليتيس_يكستراكت_ريليفانت_ونيوف_خطأ` | `stac_validator.utilities.extract_relevant_oneof_error` | دالة |
| `ستاك_فاليداتور_فاست_فاليداتور_LOCAL_ستشيما_DIR` | `stac_validator.fast_validator.LOCAL_SCHEMA_DIR` | ثابت |
| `ستاك_فاليداتور_فاست_فاليداتور_افتراضي_MAX_PAGES` | `stac_validator.fast_validator.DEFAULT_MAX_PAGES` | ثابت |
| `ستاك_فاليداتور_وتيليتيس_افتراضي_ستشيما_CACHE_SIZE` | `stac_validator.utilities.DEFAULT_SCHEMA_CACHE_SIZE` | ثابت |
