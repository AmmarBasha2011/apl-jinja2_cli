"""مولّد تلقائياً — مكتبة jinja2_cli لـ APL.

مكتبة jinja2cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jinja2cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JINJA2_CLI_FUNCS = {
    "جينجا_2_كلي_كلي_ارجومينت_بارسير": "jinja2cli.cli.ArgumentParser",
    "جينجا_2_كلي_كلي_ارجومينت_بارسير_فورمات_هيلب": "jinja2cli.cli.ArgumentParser.format_help",
    "جينجا_2_كلي_كلي_بارس_كف_نص": "jinja2cli.cli.parse_kv_string",
    "جينجا_2_كلي_كلي_بارس_ينف": "jinja2cli.cli.parse_env",
    "جينجا_2_كلي_كلي_جلب_افيلابل_فورماتس": "jinja2cli.cli.get_available_formats",
    "جينجا_2_كلي_كلي_جلب_فورمات": "jinja2cli.cli.get_format",
    "جينجا_2_كلي_كلي_حمّل_تومل": "jinja2cli.cli.load_toml",
    "جينجا_2_كلي_كلي_حمّل_جسون": "jinja2cli.cli.load_json",
    "جينجا_2_كلي_كلي_حمّل_جسون_5": "jinja2cli.cli.load_json5",
    "جينجا_2_كلي_كلي_حمّل_كسمل": "jinja2cli.cli.load_xml",
    "جينجا_2_كلي_كلي_حمّل_كويريسترينج": "jinja2cli.cli.load_querystring",
    "جينجا_2_كلي_كلي_حمّل_لوكال_مودول": "jinja2cli.cli.load_local_module",
    "جينجا_2_كلي_كلي_حمّل_هجسون": "jinja2cli.cli.load_hjson",
    "جينجا_2_كلي_كلي_حمّل_يامل": "jinja2cli.cli.load_yaml",
    "جينجا_2_كلي_كلي_حمّل_ينف": "jinja2cli.cli.load_env",
    "جينجا_2_كلي_كلي_حمّل_يني": "jinja2cli.cli.load_ini",
    "جينجا_2_كلي_كلي_ديب_ميرج": "jinja2cli.cli.deep_merge",
    "جينجا_2_كلي_كلي_ديسكوفير_فيلتيرس": "jinja2cli.cli.discover_filters",
    "جينجا_2_كلي_كلي_ريسولف_يكستينسيون": "jinja2cli.cli.resolve_extension",
    "جينجا_2_كلي_كلي_ريندير": "jinja2cli.cli.render",
    "جينجا_2_كلي_كلي_شغّل": "jinja2cli.cli.run",
    "جينجا_2_كلي_كلي_فورمات_استثناء_ميساج": "jinja2cli.cli.format_exception_message",
    "جينجا_2_كلي_كلي_فيرسيون_اكتيون": "jinja2cli.cli.VersionAction",
    "جينجا_2_كلي_كلي_قسّم_يكستينسيون_مسار": "jinja2cli.cli.split_extension_path",
    "جينجا_2_كلي_كلي_كان_كولوريز": "jinja2cli.cli.can_colorize",
    "جينجا_2_كلي_كلي_كلي": "jinja2cli.cli.cli",
    "جينجا_2_كلي_كلي_مالفورميد_HJSON": "jinja2cli.cli.MalformedHJSON",
    "جينجا_2_كلي_كلي_مالفورميد_INI": "jinja2cli.cli.MalformedINI",
    "جينجا_2_كلي_كلي_مالفورميد_JSON": "jinja2cli.cli.MalformedJSON",
    "جينجا_2_كلي_كلي_مالفورميد_JSON_5": "jinja2cli.cli.MalformedJSON5",
    "جينجا_2_كلي_كلي_مالفورميد_XML": "jinja2cli.cli.MalformedXML",
    "جينجا_2_كلي_كلي_مالفورميد_YAML": "jinja2cli.cli.MalformedYAML",
    "جينجا_2_كلي_كلي_مالفورميد_تومل": "jinja2cli.cli.MalformedToml",
    "جينجا_2_كلي_كلي_مالفورميد_كويريسترينج": "jinja2cli.cli.MalformedQuerystring",
    "جينجا_2_كلي_كلي_مالفورميد_ينف": "jinja2cli.cli.MalformedEnv",
    "جينجا_2_كلي_كلي_مين": "jinja2cli.cli.main",
    "جينجا_2_كلي_كلي_يملك_فورمات": "jinja2cli.cli.has_format",
    "جينجا_2_كلي_كلي_ينفاليد_بيانات_فورمات": "jinja2cli.cli.InvalidDataFormat",
    "جينجا_2_كلي_كلي_ينفاليد_وساج": "jinja2cli.cli.InvalidUsage",
    "جينجا_2_كلي_كلي_ينفاليد_ينبوت_بيانات": "jinja2cli.cli.InvalidInputData",
}

JINJA2_CLI_CONSTS = {
    "جينجا_2_كلي_كلي_فورمات_HELP_سينتينيل": "jinja2cli.cli.FORMAT_HELP_SENTINEL",
}

IMPORT_MODULES = ['jinja2cli', 'jinja2cli.cli']
IMPORT_CHECK = r"(?<![\w.])(?:jinja2cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JINJA2_CLI_HELP = [
    "# jinja2_cli - مكتبة jinja2cli للغة APL",
]

_JINJA2_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jinja2_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JINJA2_CLI_CONSTS:
        return JINJA2_CLI_CONSTS[word]
    if word in JINJA2_CLI_FUNCS:
        return JINJA2_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JINJA2_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JINJA2_CLI_TOKEN.sub(_jinja2_cli_replace, text)
