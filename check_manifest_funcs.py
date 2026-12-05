"""مولّد تلقائياً — مكتبة check_manifest لـ APL.

مكتبة check_manifest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية check_manifest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHECK_MANIFEST_FUNCS = {
    "تشيك_مانيفيست_UI": "check_manifest.UI",
    "تشيك_مانيفيست_UI_خطأ": "check_manifest.UI.error",
    "تشيك_مانيفيست_UI_معلومات": "check_manifest.UI.info",
    "تشيك_مانيفيست_UI_معلومات_بداية": "check_manifest.UI.info_begin",
    "تشيك_مانيفيست_UI_معلومات_كونتينوي": "check_manifest.UI.info_continue",
    "تشيك_مانيفيست_UI_معلومات_نهاية": "check_manifest.UI.info_end",
    "تشيك_مانيفيست_UI_وارنينج": "check_manifest.UI.warning",
    "تشيك_مانيفيست_VCS": "check_manifest.VCS",
    "تشيك_مانيفيست_VCS_جلب_فيرسيونيد_فيليس": "check_manifest.VCS.get_versioned_files",
    "تشيك_مانيفيست_VCS_ديتيكت": "check_manifest.VCS.detect",
    "تشيك_مانيفيست_اقرأ_إعداد": "check_manifest.read_config",
    "تشيك_مانيفيست_اقرأ_مانيفيست": "check_manifest.read_manifest",
    "تشيك_مانيفيست_انسخ_فيليس": "check_manifest.copy_files",
    "تشيك_مانيفيست_بازار": "check_manifest.Bazaar",
    "تشيك_مانيفيست_بازار_جلب_فيرسيونيد_فيليس": "check_manifest.Bazaar.get_versioned_files",
    "تشيك_مانيفيست_بويلد_سديست": "check_manifest.build_sdist",
    "تشيك_مانيفيست_تشمود_زائد": "check_manifest.chmod_plus",
    "تشيك_مانيفيست_تشيك_مانيفيست": "check_manifest.check_manifest",
    "تشيك_مانيفيست_جد_باد_يديس": "check_manifest.find_bad_ideas",
    "تشيك_مانيفيست_جد_سوجيستيونس": "check_manifest.find_suggestions",
    "تشيك_مانيفيست_جلب_ارتشيف_ملف_قائمة": "check_manifest.get_archive_file_list",
    "تشيك_مانيفيست_جلب_سديست_ملف_قائمة": "check_manifest.get_sdist_file_list",
    "تشيك_مانيفيست_جلب_فكس_فيليس": "check_manifest.get_vcs_files",
    "تشيك_مانيفيست_جلب_واحد_ملف_ين": "check_manifest.get_one_file_in",
    "تشيك_مانيفيست_جيت": "check_manifest.Git",
    "تشيك_مانيفيست_جيت_جلب_فيرسيونيد_فيليس": "check_manifest.Git.get_versioned_files",
    "تشيك_مانيفيست_جيت_ديتيكت": "check_manifest.Git.detect",
    "تشيك_مانيفيست_ديتيكت_فكس": "check_manifest.detect_vcs",
    "تشيك_مانيفيست_رمتري": "check_manifest.rmtree",
    "تشيك_مانيفيست_زيست_ريليسير_تشيك": "check_manifest.zest_releaser_check",
    "تشيك_مانيفيست_ستريب_توبليفيل_اسم": "check_manifest.strip_toplevel_name",
    "تشيك_مانيفيست_ستريب_سديست_يكستراس": "check_manifest.strip_sdist_extras",
    "تشيك_مانيفيست_سوبفيرسيون": "check_manifest.Subversion",
    "تشيك_مانيفيست_سوبفيرسيون_جلب_فيرسيونيد_فيليس": "check_manifest.Subversion.get_versioned_files",
    "تشيك_مانيفيست_سوبفيرسيون_هل_ينتيريستينج": "check_manifest.Subversion.is_interesting",
    "تشيك_مانيفيست_شاولد_وس_بيب_517": "check_manifest.should_use_pep_517",
    "تشيك_مانيفيست_شغّل": "check_manifest.run",
    "تشيك_مانيفيست_فورمات_قائمة": "check_manifest.format_list",
    "تشيك_مانيفيست_فورمات_ميسينج": "check_manifest.format_missing",
    "تشيك_مانيفيست_فيلور": "check_manifest.Failure",
    "تشيك_مانيفيست_كانونيكال_ملف_قائمة": "check_manifest.canonical_file_list",
    "تشيك_مانيفيست_كد": "check_manifest.cd",
    "تشيك_مانيفيست_كوماند_فيليد": "check_manifest.CommandFailed",
    "تشيك_مانيفيست_مكدتيمب": "check_manifest.mkdtemp",
    "تشيك_مانيفيست_ملف_مطابقات": "check_manifest.file_matches",
    "تشيك_مانيفيست_ميركوريال": "check_manifest.Mercurial",
    "تشيك_مانيفيست_ميركوريال_جلب_فيرسيونيد_فيليس": "check_manifest.Mercurial.get_versioned_files",
    "تشيك_مانيفيست_مين": "check_manifest.main",
    "تشيك_مانيفيست_نورماليز_اسم": "check_manifest.normalize_name",
    "تشيك_مانيفيست_نورماليز_ناميس": "check_manifest.normalize_names",
    "تشيك_مانيفيست_هل_باكاج": "check_manifest.is_package",
    "تشيك_مانيفيست_ونيكوديفي": "check_manifest.unicodify",
    "تشيك_مانيفيست_يجنور_قائمة": "check_manifest.IgnoreList",
    "تشيك_مانيفيست_يجنور_قائمة_استثناء": "check_manifest.IgnoreList.exclude",
    "تشيك_مانيفيست_يجنور_قائمة_افتراضي": "check_manifest.IgnoreList.default",
    "تشيك_مانيفيست_يجنور_قائمة_امسح": "check_manifest.IgnoreList.clear",
    "تشيك_مانيفيست_يجنور_قائمة_برون": "check_manifest.IgnoreList.prune",
    "تشيك_مانيفيست_يجنور_قائمة_جلوبال_استثناء": "check_manifest.IgnoreList.global_exclude",
    "تشيك_مانيفيست_يجنور_قائمة_ريكورسيف_استثناء": "check_manifest.IgnoreList.recursive_exclude",
    "تشيك_مانيفيست_يجنور_قائمة_صفّي": "check_manifest.IgnoreList.filter",
    "تشيك_مانيفيست_يكستراكت_فيرسيون_فروم_فيلينام": "check_manifest.extract_version_from_filename",
}

CHECK_MANIFEST_CONSTS = {
    "تشيك_مانيفيست_CFG_سيكتيون_CHECK_مانيفيست": "check_manifest.CFG_SECTION_CHECK_MANIFEST",
}

IMPORT_MODULES = ['check_manifest']
IMPORT_CHECK = r"(?<![\w.])(?:check_manifest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHECK_MANIFEST_HELP = [
    "# check_manifest - مكتبة check_manifest للغة APL",
]

_CHECK_MANIFEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _check_manifest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHECK_MANIFEST_CONSTS:
        return CHECK_MANIFEST_CONSTS[word]
    if word in CHECK_MANIFEST_FUNCS:
        return CHECK_MANIFEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHECK_MANIFEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHECK_MANIFEST_TOKEN.sub(_check_manifest_replace, text)
