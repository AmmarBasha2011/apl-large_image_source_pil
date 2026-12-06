"""مولّد تلقائياً — مكتبة large_image_source_pil لـ APL.

مكتبة large_image_source_pil للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_pil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_PIL_FUNCS = {
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك": "large_image_source_pil.PILFileTileSource",
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك_أضف_كنون_يكستينسيونس": "large_image_source_pil.PILFileTileSource.addKnownExtensions",
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك_افتراضي_أقصى_حجم": "large_image_source_pil.PILFileTileSource.defaultMaxSize",
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك_جلب_LRU_هاش": "large_image_source_pil.PILFileTileSource.getLRUHash",
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك_جلب_تيل": "large_image_source_pil.PILFileTileSource.getTile",
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك_جلب_حالة": "large_image_source_pil.PILFileTileSource.getState",
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك_جلب_ميتاداتا": "large_image_source_pil.PILFileTileSource.getMetadata",
    "لارج_يماج_ساورك_بيل_PIL_ملف_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_pil.PILFileTileSource.getInternalMetadata",
    "لارج_يماج_ساورك_بيل_افتح": "large_image_source_pil.open",
    "لارج_يماج_ساورك_بيل_جلب_أقصى_حجم": "large_image_source_pil.getMaxSize",
    "لارج_يماج_ساورك_بيل_كان_اقرأ": "large_image_source_pil.canRead",
}

LARGE_IMAGE_SOURCE_PIL_CONSTS = {
    "لارج_يماج_ساورك_بيل_TILE_فورمات_PIL": "large_image_source_pil.TILE_FORMAT_PIL",
}

IMPORT_MODULES = ['large_image_source_pil']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_pil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_PIL_HELP = [
    "# large_image_source_pil - مكتبة large_image_source_pil للغة APL",
]

_LARGE_IMAGE_SOURCE_PIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_pil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_PIL_CONSTS:
        return LARGE_IMAGE_SOURCE_PIL_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_PIL_FUNCS:
        return LARGE_IMAGE_SOURCE_PIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_PIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_PIL_TOKEN.sub(_large_image_source_pil_replace, text)
