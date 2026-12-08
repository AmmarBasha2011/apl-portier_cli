"""مولّد تلقائياً — مكتبة portier_cli لـ APL.

مكتبة portier للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية portier، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PORTIER_CLI_FUNCS = {
    "بورتير_إعداد_إعداد": "portier.config.Config",
    "بورتير_إعداد_إعداد_أضف_كاتيجوري": "portier.config.Config.add_category",
    "بورتير_إعداد_إعداد_إنشاء_افتراضي": "portier.config.Config.create_default",
    "بورتير_إعداد_إعداد_احذف_كاتيجوري": "portier.config.Config.remove_category",
    "بورتير_إعداد_إعداد_جلب_مدى": "portier.config.Config.get_range",
    "بورتير_إعداد_إعداد_حمّل": "portier.config.Config.load",
    "بورتير_إعداد_إعداد_ساف": "portier.config.Config.save",
    "بورتير_إعداد_إعداد_ضبط_مدى": "portier.config.Config.set_range",
    "بورتير_إعداد_إعداد_قائمة_كاتيجوريس": "portier.config.Config.list_categories",
    "بورتير_ريجيستري_ريجيستري": "portier.registry.Registry",
    "بورتير_ريجيستري_ريجيستري_أضف": "portier.registry.Registry.add",
    "بورتير_ريجيستري_ريجيستري_إنشاء_يمبتي": "portier.registry.Registry.create_empty",
    "بورتير_ريجيستري_ريجيستري_احذف": "portier.registry.Registry.remove",
    "بورتير_ريجيستري_ريجيستري_جلب_اب_حسب_بورت": "portier.registry.Registry.get_app_by_port",
    "بورتير_ريجيستري_ريجيستري_جلب_التالي_افيلابل_بورت": "portier.registry.Registry.get_next_available_port",
    "بورتير_ريجيستري_ريجيستري_جلب_كل": "portier.registry.Registry.get_all",
    "بورتير_ريجيستري_ريجيستري_جلب_وسيد_بورتس": "portier.registry.Registry.get_used_ports",
    "بورتير_ريجيستري_ريجيستري_حمّل": "portier.registry.Registry.load",
    "بورتير_ريجيستري_ريجيستري_ساف": "portier.registry.Registry.save",
    "بورتير_ريجيستري_ريجيستري_هل_بورت_افيلابل": "portier.registry.Registry.is_port_available",
    "بورتير_سكانير_دوكير_سكانير": "portier.scanner.DockerScanner",
    "بورتير_سكانير_دوكير_سكانير_جلب_رونينج_كونتينيرس": "portier.scanner.DockerScanner.get_running_containers",
    "بورتير_سكانير_دوكير_سكانير_جلب_كونتينير_حسب_بورت": "portier.scanner.DockerScanner.get_container_by_port",
    "بورتير_سكانير_دوكير_سكانير_هل_افيلابل": "portier.scanner.DockerScanner.is_available",
    "بورتير_سكانير_دوكير_سكانير_هل_بورت_ين_وس": "portier.scanner.DockerScanner.is_port_in_use",
    "بورتير_سكانير_دوكير_سكانير_هل_كونتينير_رونينج": "portier.scanner.DockerScanner.is_container_running",
    "بورتير_وتيلس_هل_ينيتياليزيد": "portier.utils.is_initialized",
    "بورتير_وتيلس_ينسور_بورتير_دير": "portier.utils.ensure_portier_dir",
}

PORTIER_CLI_CONSTS = {
}

IMPORT_MODULES = ['portier', 'portier.config', 'portier.registry', 'portier.scanner', 'portier.utils']
IMPORT_CHECK = r"(?<![\w.])(?:portier)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PORTIER_CLI_HELP = [
    "# portier_cli - مكتبة portier للغة APL",
]

_PORTIER_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _portier_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PORTIER_CLI_CONSTS:
        return PORTIER_CLI_CONSTS[word]
    if word in PORTIER_CLI_FUNCS:
        return PORTIER_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PORTIER_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PORTIER_CLI_TOKEN.sub(_portier_cli_replace, text)
