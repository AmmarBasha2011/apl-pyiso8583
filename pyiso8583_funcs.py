"""مولّد تلقائياً — مكتبة pyiso8583 لـ APL.

مكتبة iso8583 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iso8583، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYISO8583_FUNCS = {
    "يسو_8583_تولس_ب": "iso8583.tools.pp",
    "يسو_8583_ديكودير_ديكود": "iso8583.decoder.decode",
    "يسو_8583_ديكودير_ديكود_خطأ": "iso8583.decoder.DecodeError",
    "يسو_8583_ينكودير_ينكود": "iso8583.encoder.encode",
    "يسو_8583_ينكودير_ينكود_خطأ": "iso8583.encoder.EncodeError",
}

PYISO8583_CONSTS = {
}

IMPORT_MODULES = ['iso8583', 'iso8583.decoder', 'iso8583.encoder', 'iso8583.tools']
IMPORT_CHECK = r"(?<![\w.])(?:iso8583)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYISO8583_HELP = [
    "# pyiso8583 - مكتبة iso8583 للغة APL",
]

_PYISO8583_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyiso8583_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYISO8583_CONSTS:
        return PYISO8583_CONSTS[word]
    if word in PYISO8583_FUNCS:
        return PYISO8583_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYISO8583_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYISO8583_TOKEN.sub(_pyiso8583_replace, text)
