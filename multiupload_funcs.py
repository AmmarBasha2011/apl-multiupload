"""مولّد تلقائياً — مكتبة multiupload لـ APL.

مكتبة multiupload للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiupload، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTIUPLOAD_FUNCS = {
    "مولتيوبلود_فيلدس_مولتي_ملف_فيلد": "multiupload.fields.MultiFileField",
    "مولتيوبلود_فيلدس_مولتي_ميديا_فيلد": "multiupload.fields.MultiMediaField",
    "مولتيوبلود_فيلدس_مولتي_وبلود_ميتا_فيلد": "multiupload.fields.MultiUploadMetaField",
    "مولتيوبلود_فيلدس_مولتي_وبلود_ميتا_فيلد_إلى_بيثون": "multiupload.fields.MultiUploadMetaField.to_python",
    "مولتيوبلود_فيلدس_مولتي_وبلود_ميتا_فيلد_فاليدات": "multiupload.fields.MultiUploadMetaField.validate",
    "مولتيوبلود_فيلدس_مولتي_وبلود_ميتا_ينبوت": "multiupload.fields.MultiUploadMetaInput",
    "مولتيوبلود_فيلدس_مولتي_وبلود_ميتا_ينبوت_ريندير": "multiupload.fields.MultiUploadMetaInput.render",
    "مولتيوبلود_فيلدس_مولتي_وبلود_ميتا_ينبوت_قيمة_فروم_داتاديكت": "multiupload.fields.MultiUploadMetaInput.value_from_datadict",
    "مولتيوبلود_فيلدس_مولتي_يماج_فيلد": "multiupload.fields.MultiImageField",
    "مولتيوبلود_فيلدس_مولتي_يماج_فيلد_إلى_بيثون": "multiupload.fields.MultiImageField.to_python",
}

MULTIUPLOAD_CONSTS = {
}

IMPORT_MODULES = ['multiupload', 'multiupload.fields']
IMPORT_CHECK = r"(?<![\w.])(?:multiupload)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTIUPLOAD_HELP = [
    "# multiupload - مكتبة multiupload للغة APL",
]

_MULTIUPLOAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiupload_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTIUPLOAD_CONSTS:
        return MULTIUPLOAD_CONSTS[word]
    if word in MULTIUPLOAD_FUNCS:
        return MULTIUPLOAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTIUPLOAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTIUPLOAD_TOKEN.sub(_multiupload_replace, text)
