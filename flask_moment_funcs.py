"""مولّد تلقائياً — مكتبة flask_moment لـ APL.

مكتبة flask_moment للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_moment، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_MOMENT_FUNCS = {
    "فلاسك_مومينت_مومينت": "flask_moment.Moment",
    "فلاسك_مومينت_مومينت_2": "flask_moment.moment",
    "فلاسك_مومينت_مومينت_إلى_نو": "flask_moment.moment.toNow",
    "فلاسك_مومينت_مومينت_إلى_وقت": "flask_moment.moment.toTime",
    "فلاسك_مومينت_مومينت_إنشاء": "flask_moment.Moment.create",
    "فلاسك_مومينت_مومينت_تضمين_مومينت": "flask_moment.moment.include_moment",
    "فلاسك_مومينت_مومينت_ديف": "flask_moment.moment.diff",
    "فلاسك_مومينت_مومينت_فروم_نو": "flask_moment.moment.fromNow",
    "فلاسك_مومينت_مومينت_فروم_وقت": "flask_moment.moment.fromTime",
    "فلاسك_مومينت_مومينت_فلاسك_مومينت_جس": "flask_moment.Moment.flask_moment_js",
    "فلاسك_مومينت_مومينت_فلاسك_مومينت_جس_2": "flask_moment.moment.flask_moment_js",
    "فلاسك_مومينت_مومينت_فورمات": "flask_moment.moment.format",
    "فلاسك_مومينت_مومينت_قيمة_من": "flask_moment.moment.valueOf",
    "فلاسك_مومينت_مومينت_كاليندار": "flask_moment.moment.calendar",
    "فلاسك_مومينت_مومينت_كونتيكست_بروسيسور": "flask_moment.Moment.context_processor",
    "فلاسك_مومينت_مومينت_لانج": "flask_moment.moment.lang",
    "فلاسك_مومينت_مومينت_لغة": "flask_moment.moment.locale",
    "فلاسك_مومينت_مومينت_ونيكس": "flask_moment.moment.unix",
    "فلاسك_مومينت_مومينت_ينيت_اب": "flask_moment.Moment.init_app",
}

FLASK_MOMENT_CONSTS = {
}

IMPORT_MODULES = ['flask_moment']
IMPORT_CHECK = r"(?<![\w.])(?:flask_moment)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_MOMENT_HELP = [
    "# flask_moment - مكتبة flask_moment للغة APL",
]

_FLASK_MOMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_moment_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_MOMENT_CONSTS:
        return FLASK_MOMENT_CONSTS[word]
    if word in FLASK_MOMENT_FUNCS:
        return FLASK_MOMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_MOMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_MOMENT_TOKEN.sub(_flask_moment_replace, text)
