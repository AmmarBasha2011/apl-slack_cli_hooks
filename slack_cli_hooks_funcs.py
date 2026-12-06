"""مولّد تلقائياً — مكتبة slack_cli_hooks لـ APL.

مكتبة slack_cli_hooks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slack_cli_hooks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLACK_CLI_HOOKS_FUNCS = {
    "سلاك_كلي_هوكس_بروتوكول_افتراضي_بروتوكول_افتراضي_بروتوكول": "slack_cli_hooks.protocol.default_protocol.DefaultProtocol",
    "سلاك_كلي_هوكس_بروتوكول_افتراضي_بروتوكول_افتراضي_بروتوكول_خطأ": "slack_cli_hooks.protocol.default_protocol.DefaultProtocol.error",
    "سلاك_كلي_هوكس_بروتوكول_افتراضي_بروتوكول_افتراضي_بروتوكول_ديبوج": "slack_cli_hooks.protocol.default_protocol.DefaultProtocol.debug",
    "سلاك_كلي_هوكس_بروتوكول_افتراضي_بروتوكول_افتراضي_بروتوكول_ريسبوند": "slack_cli_hooks.protocol.default_protocol.DefaultProtocol.respond",
    "سلاك_كلي_هوكس_بروتوكول_افتراضي_بروتوكول_افتراضي_بروتوكول_معلومات": "slack_cli_hooks.protocol.default_protocol.DefaultProtocol.info",
    "سلاك_كلي_هوكس_بروتوكول_افتراضي_بروتوكول_افتراضي_بروتوكول_وارنينج": "slack_cli_hooks.protocol.default_protocol.DefaultProtocol.warning",
    "سلاك_كلي_هوكس_بروتوكول_بروتوكول_بروتوكول": "slack_cli_hooks.protocol.protocol.Protocol",
    "سلاك_كلي_هوكس_بروتوكول_بروتوكول_بروتوكول_خطأ": "slack_cli_hooks.protocol.protocol.Protocol.error",
    "سلاك_كلي_هوكس_بروتوكول_بروتوكول_بروتوكول_ديبوج": "slack_cli_hooks.protocol.protocol.Protocol.debug",
    "سلاك_كلي_هوكس_بروتوكول_بروتوكول_بروتوكول_ريسبوند": "slack_cli_hooks.protocol.protocol.Protocol.respond",
    "سلاك_كلي_هوكس_بروتوكول_بروتوكول_بروتوكول_معلومات": "slack_cli_hooks.protocol.protocol.Protocol.info",
    "سلاك_كلي_هوكس_بروتوكول_بروتوكول_بروتوكول_وارنينج": "slack_cli_hooks.protocol.protocol.Protocol.warning",
    "سلاك_كلي_هوكس_بروتوكول_بويلد_بروتوكول": "slack_cli_hooks.protocol.build_protocol",
    "سلاك_كلي_هوكس_بروتوكول_ميساج_باونداري_بروتوكول_ميساج_باونداري_بروتوكول": "slack_cli_hooks.protocol.message_boundary_protocol.MessageBoundaryProtocol",
    "سلاك_كلي_هوكس_بروتوكول_ميساج_باونداري_بروتوكول_ميساج_باونداري_بروتوكول_خطأ": "slack_cli_hooks.protocol.message_boundary_protocol.MessageBoundaryProtocol.error",
    "سلاك_كلي_هوكس_بروتوكول_ميساج_باونداري_بروتوكول_ميساج_باونداري_بروتوكول_ديبوج": "slack_cli_hooks.protocol.message_boundary_protocol.MessageBoundaryProtocol.debug",
    "سلاك_كلي_هوكس_بروتوكول_ميساج_باونداري_بروتوكول_ميساج_باونداري_بروتوكول_ريسبوند": "slack_cli_hooks.protocol.message_boundary_protocol.MessageBoundaryProtocol.respond",
    "سلاك_كلي_هوكس_بروتوكول_ميساج_باونداري_بروتوكول_ميساج_باونداري_بروتوكول_معلومات": "slack_cli_hooks.protocol.message_boundary_protocol.MessageBoundaryProtocol.info",
    "سلاك_كلي_هوكس_بروتوكول_ميساج_باونداري_بروتوكول_ميساج_باونداري_بروتوكول_وارنينج": "slack_cli_hooks.protocol.message_boundary_protocol.MessageBoundaryProtocol.warning",
    "سلاك_كلي_هوكس_خطأ_بيبي_خطأ": "slack_cli_hooks.error.PypiError",
    "سلاك_كلي_هوكس_خطأ_كلي_خطأ": "slack_cli_hooks.error.CliError",
    "سلاك_كلي_هوكس_هوكس_بدء_بدء": "slack_cli_hooks.hooks.start.start",
    "سلاك_كلي_هوكس_هوكس_بدء_جلب_مين_مسار": "slack_cli_hooks.hooks.start.get_main_path",
    "سلاك_كلي_هوكس_هوكس_بدء_جلب_مين_ملف": "slack_cli_hooks.hooks.start.get_main_file",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_اوتبوت_نوع": "slack_cli_hooks.hooks.check_update.OutputType",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_بويلد_اوتبوت": "slack_cli_hooks.hooks.check_update.build_output",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_بويلد_ريليس": "slack_cli_hooks.hooks.check_update.build_release",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_بيبي_جلب": "slack_cli_hooks.hooks.check_update.pypi_get",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_بيبي_جلب_جسون": "slack_cli_hooks.hooks.check_update.pypi_get_json",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_خطأ_نوع": "slack_cli_hooks.hooks.check_update.ErrorType",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_ريليس": "slack_cli_hooks.hooks.check_update.Release",
    "سلاك_كلي_هوكس_هوكس_تشيك_حدّث_يكستراكت_لاتيست_فيرسيون": "slack_cli_hooks.hooks.check_update.extract_latest_version",
    "سلاك_كلي_هوكس_هوكس_جلب_مانيفيست_جد_ملف_مسار": "slack_cli_hooks.hooks.get_manifest.find_file_path",
    "سلاك_كلي_هوكس_هوكس_جلب_مانيفيست_جلب_مانيفيست": "slack_cli_hooks.hooks.get_manifest.get_manifest",
    "سلاك_كلي_هوكس_هوكس_جلب_مانيفيست_صفّي_ديريكتوريس": "slack_cli_hooks.hooks.get_manifest.filter_directories",
}

SLACK_CLI_HOOKS_CONSTS = {
    "سلاك_كلي_هوكس_هوكس_بدء_افتراضي_MAIN_FILE": "slack_cli_hooks.hooks.start.DEFAULT_MAIN_FILE",
    "سلاك_كلي_هوكس_هوكس_جلب_هوكس_EXEC": "slack_cli_hooks.hooks.get_hooks.EXEC",
}

IMPORT_MODULES = ['slack_cli_hooks', 'slack_cli_hooks.error', 'slack_cli_hooks.hooks.check_update', 'slack_cli_hooks.hooks.get_hooks', 'slack_cli_hooks.hooks.get_manifest', 'slack_cli_hooks.hooks.start', 'slack_cli_hooks.protocol', 'slack_cli_hooks.protocol.default_protocol', 'slack_cli_hooks.protocol.message_boundary_protocol', 'slack_cli_hooks.protocol.protocol']
IMPORT_CHECK = r"(?<![\w.])(?:slack_cli_hooks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLACK_CLI_HOOKS_HELP = [
    "# slack_cli_hooks - مكتبة slack_cli_hooks للغة APL",
]

_SLACK_CLI_HOOKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slack_cli_hooks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLACK_CLI_HOOKS_CONSTS:
        return SLACK_CLI_HOOKS_CONSTS[word]
    if word in SLACK_CLI_HOOKS_FUNCS:
        return SLACK_CLI_HOOKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLACK_CLI_HOOKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLACK_CLI_HOOKS_TOKEN.sub(_slack_cli_hooks_replace, text)
