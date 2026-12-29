Last updated: 2026-12-05

# مكتبة check_manifest للغة APL

مكتبة check_manifest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `check_manifest`.

## التثبيت

```
عمار مكتبة تحميل check_manifest
```

أو من داخل مشروعك:

```apl
استورد check_manifest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `check_manifest`، فلازم تكون متسطبة:

```
pip install check-manifest
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 61، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشيك_مانيفيست_UI` | `check_manifest.UI` | دالة |
| `تشيك_مانيفيست_UI_خطأ` | `check_manifest.UI.error` | دالة |
| `تشيك_مانيفيست_UI_معلومات` | `check_manifest.UI.info` | دالة |
| `تشيك_مانيفيست_UI_معلومات_بداية` | `check_manifest.UI.info_begin` | دالة |
| `تشيك_مانيفيست_UI_معلومات_كونتينوي` | `check_manifest.UI.info_continue` | دالة |
| `تشيك_مانيفيست_UI_معلومات_نهاية` | `check_manifest.UI.info_end` | دالة |
| `تشيك_مانيفيست_UI_وارنينج` | `check_manifest.UI.warning` | دالة |
| `تشيك_مانيفيست_VCS` | `check_manifest.VCS` | دالة |
| `تشيك_مانيفيست_VCS_جلب_فيرسيونيد_فيليس` | `check_manifest.VCS.get_versioned_files` | دالة |
| `تشيك_مانيفيست_VCS_ديتيكت` | `check_manifest.VCS.detect` | دالة |
| `تشيك_مانيفيست_اقرأ_إعداد` | `check_manifest.read_config` | دالة |
| `تشيك_مانيفيست_اقرأ_مانيفيست` | `check_manifest.read_manifest` | دالة |
| `تشيك_مانيفيست_انسخ_فيليس` | `check_manifest.copy_files` | دالة |
| `تشيك_مانيفيست_بازار` | `check_manifest.Bazaar` | دالة |
| `تشيك_مانيفيست_بازار_جلب_فيرسيونيد_فيليس` | `check_manifest.Bazaar.get_versioned_files` | دالة |
| `تشيك_مانيفيست_بويلد_سديست` | `check_manifest.build_sdist` | دالة |
| `تشيك_مانيفيست_تشمود_زائد` | `check_manifest.chmod_plus` | دالة |
| `تشيك_مانيفيست_تشيك_مانيفيست` | `check_manifest.check_manifest` | دالة |
| `تشيك_مانيفيست_جد_باد_يديس` | `check_manifest.find_bad_ideas` | دالة |
| `تشيك_مانيفيست_جد_سوجيستيونس` | `check_manifest.find_suggestions` | دالة |
| `تشيك_مانيفيست_جلب_ارتشيف_ملف_قائمة` | `check_manifest.get_archive_file_list` | دالة |
| `تشيك_مانيفيست_جلب_سديست_ملف_قائمة` | `check_manifest.get_sdist_file_list` | دالة |
| `تشيك_مانيفيست_جلب_فكس_فيليس` | `check_manifest.get_vcs_files` | دالة |
| `تشيك_مانيفيست_جلب_واحد_ملف_ين` | `check_manifest.get_one_file_in` | دالة |
| `تشيك_مانيفيست_جيت` | `check_manifest.Git` | دالة |
| `تشيك_مانيفيست_جيت_جلب_فيرسيونيد_فيليس` | `check_manifest.Git.get_versioned_files` | دالة |
| `تشيك_مانيفيست_جيت_ديتيكت` | `check_manifest.Git.detect` | دالة |
| `تشيك_مانيفيست_ديتيكت_فكس` | `check_manifest.detect_vcs` | دالة |
| `تشيك_مانيفيست_رمتري` | `check_manifest.rmtree` | دالة |
| `تشيك_مانيفيست_زيست_ريليسير_تشيك` | `check_manifest.zest_releaser_check` | دالة |
| `تشيك_مانيفيست_ستريب_توبليفيل_اسم` | `check_manifest.strip_toplevel_name` | دالة |
| `تشيك_مانيفيست_ستريب_سديست_يكستراس` | `check_manifest.strip_sdist_extras` | دالة |
| `تشيك_مانيفيست_سوبفيرسيون` | `check_manifest.Subversion` | دالة |
| `تشيك_مانيفيست_سوبفيرسيون_جلب_فيرسيونيد_فيليس` | `check_manifest.Subversion.get_versioned_files` | دالة |
| `تشيك_مانيفيست_سوبفيرسيون_هل_ينتيريستينج` | `check_manifest.Subversion.is_interesting` | دالة |
| `تشيك_مانيفيست_شاولد_وس_بيب_517` | `check_manifest.should_use_pep_517` | دالة |
| `تشيك_مانيفيست_شغّل` | `check_manifest.run` | دالة |
| `تشيك_مانيفيست_فورمات_قائمة` | `check_manifest.format_list` | دالة |
| `تشيك_مانيفيست_فورمات_ميسينج` | `check_manifest.format_missing` | دالة |
| `تشيك_مانيفيست_فيلور` | `check_manifest.Failure` | دالة |
| `تشيك_مانيفيست_كانونيكال_ملف_قائمة` | `check_manifest.canonical_file_list` | دالة |
| `تشيك_مانيفيست_كد` | `check_manifest.cd` | دالة |
| `تشيك_مانيفيست_كوماند_فيليد` | `check_manifest.CommandFailed` | دالة |
| `تشيك_مانيفيست_مكدتيمب` | `check_manifest.mkdtemp` | دالة |
| `تشيك_مانيفيست_ملف_مطابقات` | `check_manifest.file_matches` | دالة |
| `تشيك_مانيفيست_ميركوريال` | `check_manifest.Mercurial` | دالة |
| `تشيك_مانيفيست_ميركوريال_جلب_فيرسيونيد_فيليس` | `check_manifest.Mercurial.get_versioned_files` | دالة |
| `تشيك_مانيفيست_مين` | `check_manifest.main` | دالة |
| `تشيك_مانيفيست_نورماليز_اسم` | `check_manifest.normalize_name` | دالة |
| `تشيك_مانيفيست_نورماليز_ناميس` | `check_manifest.normalize_names` | دالة |
| `تشيك_مانيفيست_هل_باكاج` | `check_manifest.is_package` | دالة |
| `تشيك_مانيفيست_ونيكوديفي` | `check_manifest.unicodify` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة` | `check_manifest.IgnoreList` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة_استثناء` | `check_manifest.IgnoreList.exclude` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة_افتراضي` | `check_manifest.IgnoreList.default` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة_امسح` | `check_manifest.IgnoreList.clear` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة_برون` | `check_manifest.IgnoreList.prune` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة_جلوبال_استثناء` | `check_manifest.IgnoreList.global_exclude` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة_ريكورسيف_استثناء` | `check_manifest.IgnoreList.recursive_exclude` | دالة |
| `تشيك_مانيفيست_يجنور_قائمة_صفّي` | `check_manifest.IgnoreList.filter` | دالة |
| `تشيك_مانيفيست_يكستراكت_فيرسيون_فروم_فيلينام` | `check_manifest.extract_version_from_filename` | دالة |
| `تشيك_مانيفيست_CFG_سيكتيون_CHECK_مانيفيست` | `check_manifest.CFG_SECTION_CHECK_MANIFEST` | ثابت |
