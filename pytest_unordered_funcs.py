"""مولّد تلقائياً — مكتبة pytest_unordered لـ APL.

مكتبة pytest_unordered للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_unordered، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_UNORDERED_FUNCS = {
    "بيتيست_ونورديريد_بيتيست_اسيرتريبر_كومبار": "pytest_unordered.pytest_assertrepr_compare",
    "بيتيست_ونورديريد_ونورديريد": "pytest_unordered.unordered",
    "بيتيست_ونورديريد_ونورديريد_ديب": "pytest_unordered.unordered_deep",
    "بيتيست_ونورديريد_ونورديريد_قائمة": "pytest_unordered.UnorderedList",
    "بيتيست_ونورديريد_ونورديريد_قائمة_كومبار_إلى": "pytest_unordered.UnorderedList.compare_to",
}

PYTEST_UNORDERED_CONSTS = {
    "بيتيست_ونورديريد_TYPE_تشيكينج": "pytest_unordered.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_unordered']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_unordered)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_UNORDERED_HELP = [
    "# pytest_unordered - مكتبة pytest_unordered للغة APL",
]

_PYTEST_UNORDERED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_unordered_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_UNORDERED_CONSTS:
        return PYTEST_UNORDERED_CONSTS[word]
    if word in PYTEST_UNORDERED_FUNCS:
        return PYTEST_UNORDERED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_UNORDERED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_UNORDERED_TOKEN.sub(_pytest_unordered_replace, text)
