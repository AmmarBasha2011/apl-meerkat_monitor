"""مولّد تلقائياً — مكتبة meerkat_monitor لـ APL.

مكتبة meerkat_monitor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meerkat_monitor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEERKAT_MONITOR_FUNCS = {
    "ميركات_مونيتور_جبو_افتح_ابل": "meerkat_monitor.gpu.open_apple",
    "ميركات_مونيتور_جبو_افتح_امد": "meerkat_monitor.gpu.open_amd",
    "ميركات_مونيتور_جبو_افتح_سامبليرس": "meerkat_monitor.gpu.open_samplers",
    "ميركات_مونيتور_جبو_افتح_نفيديا": "meerkat_monitor.gpu.open_nvidia",
    "ميركات_مونيتور_جبو_بارس_يوريج": "meerkat_monitor.gpu.parse_ioreg",
    "ميركات_مونيتور_جبو_سينتشرونيز": "meerkat_monitor.gpu.synchronize",
    "ميركات_مونيتور_جبو_عينة_تورتش": "meerkat_monitor.gpu.sample_torch",
    "ميركات_مونيتور_جبو_عينة_جاكس": "meerkat_monitor.gpu.sample_jax",
    "ميركات_مونيتور_ريساورك_مونيتور": "meerkat_monitor.ResourceMonitor",
    "ميركات_مونيتور_ريساورك_مونيتور_2": "meerkat_monitor.resource_monitor",
    "ميركات_مونيتور_ريساورك_مونيتور_إيقاف_تسجيل": "meerkat_monitor.ResourceMonitor.stop_logging",
    "ميركات_مونيتور_ريساورك_مونيتور_بدء_تسجيل": "meerkat_monitor.ResourceMonitor.start_logging",
    "ميركات_مونيتور_ريساورك_مونيتور_بلوت_لوجس": "meerkat_monitor.ResourceMonitor.plot_logs",
    "ميركات_مونيتور_ريساورك_مونيتور_جلب_سيكتيون_سوماري": "meerkat_monitor.ResourceMonitor.get_section_summary",
    "ميركات_مونيتور_ريساورك_مونيتور_جلب_لوجس": "meerkat_monitor.ResourceMonitor.get_logs",
    "ميركات_مونيتور_ريساورك_مونيتور_سيكتيون": "meerkat_monitor.ResourceMonitor.section",
    "ميركات_مونيتور_ريساورك_مونيتور_شغّل": "meerkat_monitor.ResourceMonitor.run",
    "ميركات_مونيتور_ريساورك_مونيتور_مارك": "meerkat_monitor.ResourceMonitor.mark",
}

MEERKAT_MONITOR_CONSTS = {
    "ميركات_مونيتور_جبو_GIB": "meerkat_monitor.gpu.GIB",
}

IMPORT_MODULES = ['meerkat_monitor', 'meerkat_monitor.gpu']
IMPORT_CHECK = r"(?<![\w.])(?:meerkat_monitor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEERKAT_MONITOR_HELP = [
    "# meerkat_monitor - مكتبة meerkat_monitor للغة APL",
]

_MEERKAT_MONITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meerkat_monitor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEERKAT_MONITOR_CONSTS:
        return MEERKAT_MONITOR_CONSTS[word]
    if word in MEERKAT_MONITOR_FUNCS:
        return MEERKAT_MONITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEERKAT_MONITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEERKAT_MONITOR_TOKEN.sub(_meerkat_monitor_replace, text)
