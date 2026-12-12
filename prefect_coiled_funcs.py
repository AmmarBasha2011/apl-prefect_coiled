"""مولّد تلقائياً — مكتبة prefect_coiled لـ APL.

مكتبة prefect_coiled للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prefect_coiled، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREFECT_COILED_FUNCS = {
    "بريفيكت_كويليد_ديبلويمينتس_ستيبس_بويلد_باكاج_تزامن_سينف": "prefect_coiled.deployments.steps.build_package_sync_senv",
    "بريفيكت_كويليد_ديبلويمينتس_ستيبس_بويلد_كويليد_سينف_نتيجة": "prefect_coiled.deployments.steps.BuildCoiledSenvResult",
    "بريفيكت_كويليد_كريدينتيالس_كويليد_كريدينتيالس": "prefect_coiled.credentials.CoiledCredentials",
    "بريفيكت_كويليد_كريدينتيالس_كويليد_كريدينتيالس_موديل_بوست_ينيت": "prefect_coiled.credentials.CoiledCredentials.model_post_init",
    "بريفيكت_كويليد_وركير_كويليد_فاريابليس": "prefect_coiled.worker.CoiledVariables",
    "بريفيكت_كويليد_وركير_كويليد_وركير": "prefect_coiled.worker.CoiledWorker",
    "بريفيكت_كويليد_وركير_كويليد_وركير_جوب_كونفيجوراتيون": "prefect_coiled.worker.CoiledWorkerJobConfiguration",
    "بريفيكت_كويليد_وركير_كويليد_وركير_جوب_كونفيجوراتيون_موديل_بوست_ينيت": "prefect_coiled.worker.CoiledWorkerJobConfiguration.model_post_init",
    "بريفيكت_كويليد_وركير_كويليد_وركير_شغّل": "prefect_coiled.worker.CoiledWorker.run",
    "بريفيكت_كويليد_وركير_كويليد_وركير_نتيجة": "prefect_coiled.worker.CoiledWorkerResult",
}

PREFECT_COILED_CONSTS = {
    "بريفيكت_كويليد_وركير_TYPE_تشيكينج": "prefect_coiled.worker.TYPE_CHECKING",
}

IMPORT_MODULES = ['prefect_coiled', 'prefect_coiled.credentials', 'prefect_coiled.deployments.steps', 'prefect_coiled.worker']
IMPORT_CHECK = r"(?<![\w.])(?:prefect_coiled)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREFECT_COILED_HELP = [
    "# prefect_coiled - مكتبة prefect_coiled للغة APL",
]

_PREFECT_COILED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prefect_coiled_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREFECT_COILED_CONSTS:
        return PREFECT_COILED_CONSTS[word]
    if word in PREFECT_COILED_FUNCS:
        return PREFECT_COILED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREFECT_COILED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREFECT_COILED_TOKEN.sub(_prefect_coiled_replace, text)
