"""مولّد تلقائياً — مكتبة typer لـ APL.

أوامر الطرفية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية typer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPER_FUNCS = {
    "تايبر_بارامس_ارجومينت": "typer.params.Argument",
    "تايبر_بارامس_خيار": "typer.params.Option",
    "تايبر_ريتش_وتيلس_أنواع_هيغليغتير": "typer.rich_utils.TypesHighlighter",
    "تايبر_ريتش_وتيلس_جلب_تراسيباك": "typer.rich_utils.get_traceback",
    "تايبر_ريتش_وتيلس_خيار_هيغليغتير": "typer.rich_utils.OptionHighlighter",
    "تايبر_ريتش_وتيلس_ريتش_إلى_هتمل": "typer.rich_utils.rich_to_html",
    "تايبر_ريتش_وتيلس_ريتش_ابورت_خطأ": "typer.rich_utils.rich_abort_error",
    "تايبر_ريتش_وتيلس_ريتش_ريندير_نص": "typer.rich_utils.rich_render_text",
    "تايبر_ريتش_وتيلس_ريتش_فورمات_خطأ": "typer.rich_utils.rich_format_error",
    "تايبر_ريتش_وتيلس_ريتش_فورمات_هيلب": "typer.rich_utils.rich_format_help",
    "تايبر_ريتش_وتيلس_نيجاتيف_خيار_هيغليغتير": "typer.rich_utils.NegativeOptionHighlighter",
    "تايبر_ريتش_وتيلس_يسكاب_قبل_هتمل_يكسبورت": "typer.rich_utils.escape_before_html_export",
    "تايبر_كلي_برينت_فيرسيون": "typer.cli.print_version",
    "تايبر_كلي_تيبير_CLI_جمّع": "typer.cli.TyperCLIGroup",
    "تايبر_كلي_تيبير_CLI_جمّع_جلب_كوماند": "typer.cli.TyperCLIGroup.get_command",
    "تايبر_كلي_تيبير_CLI_جمّع_قائمة_كوماندس": "typer.cli.TyperCLIGroup.list_commands",
    "تايبر_كلي_تيبير_CLI_جمّع_ميب_أضف_شغّل": "typer.cli.TyperCLIGroup.maybe_add_run",
    "تايبر_كلي_تيبير_CLI_جمّع_ينفوك": "typer.cli.TyperCLIGroup.invoke",
    "تايبر_كلي_جلب_تيبير_فروم_حالة": "typer.cli.get_typer_from_state",
    "تايبر_كلي_جلب_تيبير_فروم_مودول": "typer.cli.get_typer_from_module",
    "تايبر_كلي_جلب_دوكس_فور_كليك": "typer.cli.get_docs_for_click",
    "تايبر_كلي_حالة": "typer.cli.State",
    "تايبر_كلي_دوكس": "typer.cli.docs",
    "تايبر_كلي_رد_نداء": "typer.cli.callback",
    "تايبر_كلي_ميب_أضف_شغّل_إلى_كلي": "typer.cli.maybe_add_run_to_cli",
    "تايبر_كلي_ميب_حدّث_حالة": "typer.cli.maybe_update_state",
    "تايبر_كلي_مين": "typer.cli.main",
    "تايبر_كور_تيبير_ارجومينت": "typer.core.TyperArgument",
    "تايبر_كور_تيبير_ارجومينت_أضف_إلى_بارسير": "typer.core.TyperArgument.add_to_parser",
    "تايبر_كور_تيبير_ارجومينت_جلب_هيلب_ريكورد": "typer.core.TyperArgument.get_help_record",
    "تايبر_كور_تيبير_ارجومينت_جلب_وساج_بيسيس": "typer.core.TyperArgument.get_usage_pieces",
    "تايبر_كور_تيبير_جمّع": "typer.core.TyperGroup",
    "تايبر_كور_تيبير_جمّع_أضف_كوماند": "typer.core.TyperGroup.add_command",
    "تايبر_كور_تيبير_جمّع_بارس_ارجس": "typer.core.TyperGroup.parse_args",
    "تايبر_كور_تيبير_جمّع_جلب_كوماند": "typer.core.TyperGroup.get_command",
    "تايبر_كور_تيبير_جمّع_ريسولف_كوماند": "typer.core.TyperGroup.resolve_command",
    "تايبر_كور_تيبير_جمّع_شيل_كومبليت": "typer.core.TyperGroup.shell_complete",
    "تايبر_كور_تيبير_جمّع_فورمات_خيارات": "typer.core.TyperGroup.format_options",
    "تايبر_كور_تيبير_جمّع_فورمات_كوماندس": "typer.core.TyperGroup.format_commands",
    "تايبر_كور_تيبير_جمّع_فورمات_هيلب": "typer.core.TyperGroup.format_help",
    "تايبر_كور_تيبير_جمّع_قائمة_كوماندس": "typer.core.TyperGroup.list_commands",
    "تايبر_كور_تيبير_جمّع_كوليكت_وساج_بيسيس": "typer.core.TyperGroup.collect_usage_pieces",
    "تايبر_كور_تيبير_جمّع_مين": "typer.core.TyperGroup.main",
    "تايبر_كور_تيبير_جمّع_ينفوك": "typer.core.TyperGroup.invoke",
    "تايبر_كور_تيبير_خيار": "typer.core.TyperOption",
    "تايبر_كور_تيبير_خيار_أضف_إلى_بارسير": "typer.core.TyperOption.add_to_parser",
    "تايبر_كور_تيبير_خيار_استهلك_قيمة": "typer.core.TyperOption.consume_value",
    "تايبر_كور_تيبير_خيار_برومبت_فور_قيمة": "typer.core.TyperOption.prompt_for_value",
    "تايبر_كور_تيبير_خيار_جلب_خطأ_هينت": "typer.core.TyperOption.get_error_hint",
    "تايبر_كور_تيبير_خيار_جلب_هيلب_ريكورد": "typer.core.TyperOption.get_help_record",
    "تايبر_كور_تيبير_خيار_ديسبلي_نوع_ريتش": "typer.core.TyperOption.display_type_rich",
    "تايبر_كور_تيبير_خيار_ريسولف_ينفار_قيمة": "typer.core.TyperOption.resolve_envvar_value",
    "تايبر_كور_تيبير_كوماند": "typer.core.TyperCommand",
    "تايبر_كور_تيبير_كوماند_فورمات_خيارات": "typer.core.TyperCommand.format_options",
    "تايبر_كور_تيبير_كوماند_فورمات_هيلب": "typer.core.TyperCommand.format_help",
    "تايبر_كور_تيبير_كوماند_مين": "typer.core.TyperCommand.main",
    "تايبر_كومبليتيون_جلب_كومبليتيون_ينسبيكت_باراميتيرس": "typer.completion.get_completion_inspect_parameters",
    "تايبر_كومبليتيون_شو_رد_نداء": "typer.completion.show_callback",
    "تايبر_كومبليتيون_شيل_كومبليت": "typer.completion.shell_complete",
    "تايبر_كومبليتيون_ينستال_رد_نداء": "typer.completion.install_callback",
    "تايبر_موديلس_ارجومينت_معلومات": "typer.models.ArgumentInfo",
    "تايبر_موديلس_افتراضي": "typer.models.Default",
    "تايبر_موديلس_افتراضي_بلاسيهولدير": "typer.models.DefaultPlaceholder",
    "تايبر_موديلس_بارام_ميتا": "typer.models.ParamMeta",
    "تايبر_موديلس_باراميتير_معلومات": "typer.models.ParameterInfo",
    "تايبر_موديلس_تيبير_معلومات": "typer.models.TyperInfo",
    "تايبر_موديلس_خيار_معلومات": "typer.models.OptionInfo",
    "تايبر_موديلس_ديفيلوبير_استثناء_إعداد": "typer.models.DeveloperExceptionConfig",
    "تايبر_موديلس_رد_نداء_بارام": "typer.models.CallbackParam",
    "تايبر_موديلس_كوماند_معلومات": "typer.models.CommandInfo",
    "تايبر_موديلس_كونتيكست": "typer.models.Context",
    "تايبر_موديلس_ملف_بيناري_اقرأ": "typer.models.FileBinaryRead",
    "تايبر_موديلس_ملف_بيناري_اكتب": "typer.models.FileBinaryWrite",
    "تايبر_موديلس_ملف_نص": "typer.models.FileText",
    "تايبر_موديلس_ملف_نص_اكتب": "typer.models.FileTextWrite",
    "تايبر_مين_تيبير": "typer.main.Typer",
    "تايبر_مين_تيبير_أضف_تيبير": "typer.main.Typer.add_typer",
    "تايبر_مين_تيبير_رد_نداء": "typer.main.Typer.callback",
    "تايبر_مين_تيبير_كوماند": "typer.main.Typer.command",
    "تايبر_مين_جلب_افتراضي_خيار_علم_اسم": "typer.main.get_default_option_flag_name",
    "تايبر_مين_جلب_بارام_رد_نداء": "typer.main.get_param_callback",
    "تايبر_مين_جلب_بارام_كومبليتيون": "typer.main.get_param_completion",
    "تايبر_مين_جلب_جمّع": "typer.main.get_group",
    "تايبر_مين_جلب_جمّع_فروم_معلومات": "typer.main.get_group_from_info",
    "تايبر_مين_جلب_رد_نداء": "typer.main.get_callback",
    "تايبر_مين_جلب_كوماند": "typer.main.get_command",
    "تايبر_مين_جلب_كوماند_اسم": "typer.main.get_command_name",
    "تايبر_مين_جلب_كوماند_فروم_معلومات": "typer.main.get_command_from_info",
    "تايبر_مين_جلب_ينستال_كومبليتيون_ارجومينتس": "typer.main.get_install_completion_arguments",
    "تايبر_مين_سولف_تيبير_معلومات_ديفاولتس": "typer.main.solve_typer_info_defaults",
    "تايبر_مين_سولف_تيبير_معلومات_هيلب": "typer.main.solve_typer_info_help",
    "تايبر_مين_شغّل": "typer.main.run",
    "تايبر_مين_لاونتش": "typer.main.launch",
    "تايبر_مين_يكسيبت_هوك": "typer.main.except_hook",
    "تايبر_وتيلس_افتراضي_فاكتوري_اند_افتراضي_قيمة_خطأ": "typer.utils.DefaultFactoryAndDefaultValueError",
    "تايبر_وتيلس_انوتاتيد_بارام_ويث_افتراضي_قيمة_خطأ": "typer.utils.AnnotatedParamWithDefaultValueError",
    "تايبر_وتيلس_بارس_بولين_ينف_فار": "typer.utils.parse_boolean_env_var",
    "تايبر_وتيلس_جلب_بارامس_فروم_فونكتيون": "typer.utils.get_params_from_function",
    "تايبر_وتيلس_مولتيبل_تيبير_انوتاتيونس_خطأ": "typer.utils.MultipleTyperAnnotationsError",
    "تايبر_وتيلس_ميكسيد_انوتاتيد_اند_افتراضي_ستيل_خطأ": "typer.utils.MixedAnnotatedAndDefaultStyleError",
    "تايبر_يكسيبتيونس_ابورت": "typer.exceptions.Abort",
    "تايبر_يكسيبتيونس_تيبير_استثناء": "typer.exceptions.TyperException",
    "تايبر_يكسيبتيونس_تيبير_استثناء_فورمات_ميساج": "typer.exceptions.TyperException.format_message",
    "تايبر_يكسيبتيونس_يكسيت": "typer.exceptions.Exit",
}

TYPER_CONSTS = {
    "تايبر_بارامس_TYPE_تشيكينج": "typer.params.TYPE_CHECKING",
    "تايبر_ريتش_وتيلس_ALIGN_خيارات_PANEL": "typer.rich_utils.ALIGN_OPTIONS_PANEL",
    "تايبر_ريتش_وتيلس_ALIGN_كوماندس_PANEL": "typer.rich_utils.ALIGN_COMMANDS_PANEL",
    "تايبر_ريتش_وتيلس_ALIGN_يرورس_PANEL": "typer.rich_utils.ALIGN_ERRORS_PANEL",
    "تايبر_ريتش_وتيلس_ANSI_بريفيكس": "typer.rich_utils.ANSI_PREFIX",
    "تايبر_ريتش_وتيلس_COLOR_سيستيم": "typer.rich_utils.COLOR_SYSTEM",
    "تايبر_ريتش_وتيلس_RANGE_نص": "typer.rich_utils.RANGE_STRING",
    "تايبر_ريتش_وتيلس_RICH_HELP": "typer.rich_utils.RICH_HELP",
    "تايبر_ريتش_وتيلس_STYLE_TYPES": "typer.rich_utils.STYLE_TYPES",
    "تايبر_ريتش_وتيلس_STYLE_TYPES_سيباراتور": "typer.rich_utils.STYLE_TYPES_SEPARATOR",
    "تايبر_ريتش_وتيلس_STYLE_USAGE": "typer.rich_utils.STYLE_USAGE",
    "تايبر_ريتش_وتيلس_STYLE_USAGE_كوماند": "typer.rich_utils.STYLE_USAGE_COMMAND",
    "تايبر_ريتش_وتيلس_STYLE_ابورتيد": "typer.rich_utils.STYLE_ABORTED",
    "تايبر_ريتش_وتيلس_STYLE_خيار": "typer.rich_utils.STYLE_OPTION",
    "تايبر_ريتش_وتيلس_STYLE_خيار_HELP": "typer.rich_utils.STYLE_OPTION_HELP",
    "تايبر_ريتش_وتيلس_STYLE_خيار_افتراضي": "typer.rich_utils.STYLE_OPTION_DEFAULT",
    "تايبر_ريتش_وتيلس_STYLE_خيار_ينفار": "typer.rich_utils.STYLE_OPTION_ENVVAR",
    "تايبر_ريتش_وتيلس_STYLE_خيارات_PANEL_بوردير": "typer.rich_utils.STYLE_OPTIONS_PANEL_BORDER",
    "تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_BOX": "typer.rich_utils.STYLE_OPTIONS_TABLE_BOX",
    "تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_PAD_EDGE": "typer.rich_utils.STYLE_OPTIONS_TABLE_PAD_EDGE",
    "تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_SHOW_LINES": "typer.rich_utils.STYLE_OPTIONS_TABLE_SHOW_LINES",
    "تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_ليدينج": "typer.rich_utils.STYLE_OPTIONS_TABLE_LEADING",
    "تايبر_ريتش_وتيلس_STYLE_ديبريكاتيد": "typer.rich_utils.STYLE_DEPRECATED",
    "تايبر_ريتش_وتيلس_STYLE_ديبريكاتيد_كوماند": "typer.rich_utils.STYLE_DEPRECATED_COMMAND",
    "تايبر_ريتش_وتيلس_STYLE_ريكويريد_LONG": "typer.rich_utils.STYLE_REQUIRED_LONG",
    "تايبر_ريتش_وتيلس_STYLE_ريكويريد_SHORT": "typer.rich_utils.STYLE_REQUIRED_SHORT",
    "تايبر_ريتش_وتيلس_STYLE_سويتش": "typer.rich_utils.STYLE_SWITCH",
    "تايبر_ريتش_وتيلس_STYLE_كوماندس_PANEL_بوردير": "typer.rich_utils.STYLE_COMMANDS_PANEL_BORDER",
    "تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_BOX": "typer.rich_utils.STYLE_COMMANDS_TABLE_BOX",
    "تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_FIRST_كولومن": "typer.rich_utils.STYLE_COMMANDS_TABLE_FIRST_COLUMN",
    "تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_PAD_EDGE": "typer.rich_utils.STYLE_COMMANDS_TABLE_PAD_EDGE",
    "تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_SHOW_LINES": "typer.rich_utils.STYLE_COMMANDS_TABLE_SHOW_LINES",
    "تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_ليدينج": "typer.rich_utils.STYLE_COMMANDS_TABLE_LEADING",
    "تايبر_ريتش_وتيلس_STYLE_نيجاتيف_خيار": "typer.rich_utils.STYLE_NEGATIVE_OPTION",
    "تايبر_ريتش_وتيلس_STYLE_نيجاتيف_سويتش": "typer.rich_utils.STYLE_NEGATIVE_SWITCH",
    "تايبر_ريتش_وتيلس_STYLE_هيلبتيكست": "typer.rich_utils.STYLE_HELPTEXT",
    "تايبر_ريتش_وتيلس_STYLE_هيلبتيكست_FIRST_LINE": "typer.rich_utils.STYLE_HELPTEXT_FIRST_LINE",
    "تايبر_ريتش_وتيلس_STYLE_يرورس_PANEL_بوردير": "typer.rich_utils.STYLE_ERRORS_PANEL_BORDER",
    "تايبر_ريتش_وتيلس_STYLE_يرورس_سوجيستيون": "typer.rich_utils.STYLE_ERRORS_SUGGESTION",
    "تايبر_ريتش_وتيلس_ابورتيد_TEXT": "typer.rich_utils.ABORTED_TEXT",
    "تايبر_ريتش_وتيلس_ارجومينتس_PANEL_TITLE": "typer.rich_utils.ARGUMENTS_PANEL_TITLE",
    "تايبر_ريتش_وتيلس_افتراضي_نص": "typer.rich_utils.DEFAULT_STRING",
    "تايبر_ريتش_وتيلس_خيارات_PANEL_TITLE": "typer.rich_utils.OPTIONS_PANEL_TITLE",
    "تايبر_ريتش_وتيلس_ديبريكاتيد_نص": "typer.rich_utils.DEPRECATED_STRING",
    "تايبر_ريتش_وتيلس_ريكويريد_LONG_نص": "typer.rich_utils.REQUIRED_LONG_STRING",
    "تايبر_ريتش_وتيلس_ريكويريد_SHORT_نص": "typer.rich_utils.REQUIRED_SHORT_STRING",
    "تايبر_ريتش_وتيلس_كوماندس_PANEL_TITLE": "typer.rich_utils.COMMANDS_PANEL_TITLE",
    "تايبر_ريتش_وتيلس_ماركوب_MODE_RICH": "typer.rich_utils.MARKUP_MODE_RICH",
    "تايبر_ريتش_وتيلس_ماركوب_MODE_ماركدون": "typer.rich_utils.MARKUP_MODE_MARKDOWN",
    "تايبر_ريتش_وتيلس_يرورس_PANEL_TITLE": "typer.rich_utils.ERRORS_PANEL_TITLE",
    "تايبر_ريتش_وتيلس_ينفار_نص": "typer.rich_utils.ENVVAR_STRING",
    "تايبر_كلي_HAS_RICH": "typer.cli.HAS_RICH",
    "تايبر_كلي_ماركوب_MODE_KEY": "typer.cli.MARKUP_MODE_KEY",
    "تايبر_كور_HAS_RICH": "typer.core.HAS_RICH",
    "تايبر_كور_افتراضي_ماركوب_MODE": "typer.core.DEFAULT_MARKUP_MODE",
    "تايبر_كور_ماركوب_MODE_KEY": "typer.core.MARKUP_MODE_KEY",
    "تايبر_كولورس_BLACK": "typer.colors.BLACK",
    "تايبر_كولورس_BLUE": "typer.colors.BLUE",
    "تايبر_كولورس_CYAN": "typer.colors.CYAN",
    "تايبر_كولورس_GREEN": "typer.colors.GREEN",
    "تايبر_كولورس_RED": "typer.colors.RED",
    "تايبر_كولورس_RESET": "typer.colors.RESET",
    "تايبر_كولورس_WHITE": "typer.colors.WHITE",
    "تايبر_كولورس_بريغت_BLACK": "typer.colors.BRIGHT_BLACK",
    "تايبر_كولورس_بريغت_BLUE": "typer.colors.BRIGHT_BLUE",
    "تايبر_كولورس_بريغت_CYAN": "typer.colors.BRIGHT_CYAN",
    "تايبر_كولورس_بريغت_GREEN": "typer.colors.BRIGHT_GREEN",
    "تايبر_كولورس_بريغت_RED": "typer.colors.BRIGHT_RED",
    "تايبر_كولورس_بريغت_WHITE": "typer.colors.BRIGHT_WHITE",
    "تايبر_كولورس_بريغت_ماجينتا": "typer.colors.BRIGHT_MAGENTA",
    "تايبر_كولورس_بريغت_يلو": "typer.colors.BRIGHT_YELLOW",
    "تايبر_كولورس_ماجينتا": "typer.colors.MAGENTA",
    "تايبر_كولورس_يلو": "typer.colors.YELLOW",
    "تايبر_موديلس_TYPE_تشيكينج": "typer.models.TYPE_CHECKING",
    "تايبر_مين_HAS_RICH": "typer.main.HAS_RICH",
    "تايبر_مين_افتراضي_ماركوب_MODE": "typer.main.DEFAULT_MARKUP_MODE",
}

IMPORT_MODULES = ['typer', 'typer.cli', 'typer.colors', 'typer.completion', 'typer.core', 'typer.exceptions', 'typer.main', 'typer.models', 'typer.params', 'typer.rich_utils', 'typer.utils']
IMPORT_CHECK = r"(?<![\w.])(?:typer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPER_HELP = [
    "# typer - أوامر الطرفية",
]

_TYPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _typer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPER_CONSTS:
        return TYPER_CONSTS[word]
    if word in TYPER_FUNCS:
        return TYPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPER_TOKEN.sub(_typer_replace, text)
