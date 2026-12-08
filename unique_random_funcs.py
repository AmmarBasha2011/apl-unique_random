"""مولّد تلقائياً — مكتبة unique_random لـ APL.

مكتبة unique_random للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unique_random، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIQUE_RANDOM_FUNCS = {
    "فريد_عشوائي_اباوت": "unique_random.about",
    "فريد_عشوائي_ستوراج_بيناري_بيتماب_ستوراج": "unique_random.storage.BinaryBitmapStorage",
    "فريد_عشوائي_ستوراج_بيناري_بيتماب_ستوراج_أضف": "unique_random.storage.BinaryBitmapStorage.add",
    "فريد_عشوائي_ستوراج_بيناري_بيتماب_ستوراج_أغلق": "unique_random.storage.BinaryBitmapStorage.close",
    "فريد_عشوائي_ستوراج_بيناري_بيتماب_ستوراج_امسح": "unique_random.storage.BinaryBitmapStorage.clear",
    "فريد_عشوائي_ستوراج_بيناري_بيتماب_ستوراج_يحتوي": "unique_random.storage.BinaryBitmapStorage.contains",
    "فريد_عشوائي_كور_فريد_عشوائي": "unique_random.core.UniqueRandom",
    "فريد_عشوائي_كور_فريد_عشوائي_أغلق": "unique_random.core.UniqueRandom.close",
    "فريد_عشوائي_كور_فريد_عشوائي_إحصاءات": "unique_random.core.UniqueRandom.stats",
    "فريد_عشوائي_كور_فريد_عشوائي_راندينت": "unique_random.core.UniqueRandom.randint",
    "فريد_عشوائي_كور_فريد_عشوائي_ريسيت": "unique_random.core.UniqueRandom.reset",
}

UNIQUE_RANDOM_CONSTS = {
}

IMPORT_MODULES = ['unique_random', 'unique_random.core', 'unique_random.storage']
IMPORT_CHECK = r"(?<![\w.])(?:unique_random)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIQUE_RANDOM_HELP = [
    "# unique_random - مكتبة unique_random للغة APL",
]

_UNIQUE_RANDOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unique_random_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIQUE_RANDOM_CONSTS:
        return UNIQUE_RANDOM_CONSTS[word]
    if word in UNIQUE_RANDOM_FUNCS:
        return UNIQUE_RANDOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIQUE_RANDOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIQUE_RANDOM_TOKEN.sub(_unique_random_replace, text)
