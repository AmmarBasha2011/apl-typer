Last updated: 2026-12-01

# مكتبة typer للغة APL

أوامر الطرفية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `typer`.

## التثبيت

```
عمار مكتبة تحميل typer
```

أو من داخل مشروعك:

```apl
استورد typer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `typer`، فلازم تكون متسطبة:

```
pip install typer
```

## الكلمات اللي بتضيفها

**180 عنصراً عربياً** (الدوال: 104، الثوابت: 76).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تايبر_بارامس_ارجومينت` | `typer.params.Argument` | دالة |
| `تايبر_بارامس_خيار` | `typer.params.Option` | دالة |
| `تايبر_ريتش_وتيلس_أنواع_هيغليغتير` | `typer.rich_utils.TypesHighlighter` | دالة |
| `تايبر_ريتش_وتيلس_جلب_تراسيباك` | `typer.rich_utils.get_traceback` | دالة |
| `تايبر_ريتش_وتيلس_خيار_هيغليغتير` | `typer.rich_utils.OptionHighlighter` | دالة |
| `تايبر_ريتش_وتيلس_ريتش_إلى_هتمل` | `typer.rich_utils.rich_to_html` | دالة |
| `تايبر_ريتش_وتيلس_ريتش_ابورت_خطأ` | `typer.rich_utils.rich_abort_error` | دالة |
| `تايبر_ريتش_وتيلس_ريتش_ريندير_نص` | `typer.rich_utils.rich_render_text` | دالة |
| `تايبر_ريتش_وتيلس_ريتش_فورمات_خطأ` | `typer.rich_utils.rich_format_error` | دالة |
| `تايبر_ريتش_وتيلس_ريتش_فورمات_هيلب` | `typer.rich_utils.rich_format_help` | دالة |
| `تايبر_ريتش_وتيلس_نيجاتيف_خيار_هيغليغتير` | `typer.rich_utils.NegativeOptionHighlighter` | دالة |
| `تايبر_ريتش_وتيلس_يسكاب_قبل_هتمل_يكسبورت` | `typer.rich_utils.escape_before_html_export` | دالة |
| `تايبر_كلي_برينت_فيرسيون` | `typer.cli.print_version` | دالة |
| `تايبر_كلي_تيبير_CLI_جمّع` | `typer.cli.TyperCLIGroup` | دالة |
| `تايبر_كلي_تيبير_CLI_جمّع_جلب_كوماند` | `typer.cli.TyperCLIGroup.get_command` | دالة |
| `تايبر_كلي_تيبير_CLI_جمّع_قائمة_كوماندس` | `typer.cli.TyperCLIGroup.list_commands` | دالة |
| `تايبر_كلي_تيبير_CLI_جمّع_ميب_أضف_شغّل` | `typer.cli.TyperCLIGroup.maybe_add_run` | دالة |
| `تايبر_كلي_تيبير_CLI_جمّع_ينفوك` | `typer.cli.TyperCLIGroup.invoke` | دالة |
| `تايبر_كلي_جلب_تيبير_فروم_حالة` | `typer.cli.get_typer_from_state` | دالة |
| `تايبر_كلي_جلب_تيبير_فروم_مودول` | `typer.cli.get_typer_from_module` | دالة |
| `تايبر_كلي_جلب_دوكس_فور_كليك` | `typer.cli.get_docs_for_click` | دالة |
| `تايبر_كلي_حالة` | `typer.cli.State` | دالة |
| `تايبر_كلي_دوكس` | `typer.cli.docs` | دالة |
| `تايبر_كلي_رد_نداء` | `typer.cli.callback` | دالة |
| `تايبر_كلي_ميب_أضف_شغّل_إلى_كلي` | `typer.cli.maybe_add_run_to_cli` | دالة |
| `تايبر_كلي_ميب_حدّث_حالة` | `typer.cli.maybe_update_state` | دالة |
| `تايبر_كلي_مين` | `typer.cli.main` | دالة |
| `تايبر_كور_تيبير_ارجومينت` | `typer.core.TyperArgument` | دالة |
| `تايبر_كور_تيبير_ارجومينت_أضف_إلى_بارسير` | `typer.core.TyperArgument.add_to_parser` | دالة |
| `تايبر_كور_تيبير_ارجومينت_جلب_هيلب_ريكورد` | `typer.core.TyperArgument.get_help_record` | دالة |
| `تايبر_كور_تيبير_ارجومينت_جلب_وساج_بيسيس` | `typer.core.TyperArgument.get_usage_pieces` | دالة |
| `تايبر_كور_تيبير_جمّع` | `typer.core.TyperGroup` | دالة |
| `تايبر_كور_تيبير_جمّع_أضف_كوماند` | `typer.core.TyperGroup.add_command` | دالة |
| `تايبر_كور_تيبير_جمّع_بارس_ارجس` | `typer.core.TyperGroup.parse_args` | دالة |
| `تايبر_كور_تيبير_جمّع_جلب_كوماند` | `typer.core.TyperGroup.get_command` | دالة |
| `تايبر_كور_تيبير_جمّع_ريسولف_كوماند` | `typer.core.TyperGroup.resolve_command` | دالة |
| `تايبر_كور_تيبير_جمّع_شيل_كومبليت` | `typer.core.TyperGroup.shell_complete` | دالة |
| `تايبر_كور_تيبير_جمّع_فورمات_خيارات` | `typer.core.TyperGroup.format_options` | دالة |
| `تايبر_كور_تيبير_جمّع_فورمات_كوماندس` | `typer.core.TyperGroup.format_commands` | دالة |
| `تايبر_كور_تيبير_جمّع_فورمات_هيلب` | `typer.core.TyperGroup.format_help` | دالة |
| `تايبر_كور_تيبير_جمّع_قائمة_كوماندس` | `typer.core.TyperGroup.list_commands` | دالة |
| `تايبر_كور_تيبير_جمّع_كوليكت_وساج_بيسيس` | `typer.core.TyperGroup.collect_usage_pieces` | دالة |
| `تايبر_كور_تيبير_جمّع_مين` | `typer.core.TyperGroup.main` | دالة |
| `تايبر_كور_تيبير_جمّع_ينفوك` | `typer.core.TyperGroup.invoke` | دالة |
| `تايبر_كور_تيبير_خيار` | `typer.core.TyperOption` | دالة |
| `تايبر_كور_تيبير_خيار_أضف_إلى_بارسير` | `typer.core.TyperOption.add_to_parser` | دالة |
| `تايبر_كور_تيبير_خيار_استهلك_قيمة` | `typer.core.TyperOption.consume_value` | دالة |
| `تايبر_كور_تيبير_خيار_برومبت_فور_قيمة` | `typer.core.TyperOption.prompt_for_value` | دالة |
| `تايبر_كور_تيبير_خيار_جلب_خطأ_هينت` | `typer.core.TyperOption.get_error_hint` | دالة |
| `تايبر_كور_تيبير_خيار_جلب_هيلب_ريكورد` | `typer.core.TyperOption.get_help_record` | دالة |
| `تايبر_كور_تيبير_خيار_ديسبلي_نوع_ريتش` | `typer.core.TyperOption.display_type_rich` | دالة |
| `تايبر_كور_تيبير_خيار_ريسولف_ينفار_قيمة` | `typer.core.TyperOption.resolve_envvar_value` | دالة |
| `تايبر_كور_تيبير_كوماند` | `typer.core.TyperCommand` | دالة |
| `تايبر_كور_تيبير_كوماند_فورمات_خيارات` | `typer.core.TyperCommand.format_options` | دالة |
| `تايبر_كور_تيبير_كوماند_فورمات_هيلب` | `typer.core.TyperCommand.format_help` | دالة |
| `تايبر_كور_تيبير_كوماند_مين` | `typer.core.TyperCommand.main` | دالة |
| `تايبر_كومبليتيون_جلب_كومبليتيون_ينسبيكت_باراميتيرس` | `typer.completion.get_completion_inspect_parameters` | دالة |
| `تايبر_كومبليتيون_شو_رد_نداء` | `typer.completion.show_callback` | دالة |
| `تايبر_كومبليتيون_شيل_كومبليت` | `typer.completion.shell_complete` | دالة |
| `تايبر_كومبليتيون_ينستال_رد_نداء` | `typer.completion.install_callback` | دالة |
| `تايبر_موديلس_ارجومينت_معلومات` | `typer.models.ArgumentInfo` | دالة |
| `تايبر_موديلس_افتراضي` | `typer.models.Default` | دالة |
| `تايبر_موديلس_افتراضي_بلاسيهولدير` | `typer.models.DefaultPlaceholder` | دالة |
| `تايبر_موديلس_بارام_ميتا` | `typer.models.ParamMeta` | دالة |
| `تايبر_موديلس_باراميتير_معلومات` | `typer.models.ParameterInfo` | دالة |
| `تايبر_موديلس_تيبير_معلومات` | `typer.models.TyperInfo` | دالة |
| `تايبر_موديلس_خيار_معلومات` | `typer.models.OptionInfo` | دالة |
| `تايبر_موديلس_ديفيلوبير_استثناء_إعداد` | `typer.models.DeveloperExceptionConfig` | دالة |
| `تايبر_موديلس_رد_نداء_بارام` | `typer.models.CallbackParam` | دالة |
| `تايبر_موديلس_كوماند_معلومات` | `typer.models.CommandInfo` | دالة |
| `تايبر_موديلس_كونتيكست` | `typer.models.Context` | دالة |
| `تايبر_موديلس_ملف_بيناري_اقرأ` | `typer.models.FileBinaryRead` | دالة |
| `تايبر_موديلس_ملف_بيناري_اكتب` | `typer.models.FileBinaryWrite` | دالة |
| `تايبر_موديلس_ملف_نص` | `typer.models.FileText` | دالة |
| `تايبر_موديلس_ملف_نص_اكتب` | `typer.models.FileTextWrite` | دالة |
| `تايبر_مين_تيبير` | `typer.main.Typer` | دالة |
| `تايبر_مين_تيبير_أضف_تيبير` | `typer.main.Typer.add_typer` | دالة |
| `تايبر_مين_تيبير_رد_نداء` | `typer.main.Typer.callback` | دالة |
| `تايبر_مين_تيبير_كوماند` | `typer.main.Typer.command` | دالة |
| `تايبر_مين_جلب_افتراضي_خيار_علم_اسم` | `typer.main.get_default_option_flag_name` | دالة |
| `تايبر_مين_جلب_بارام_رد_نداء` | `typer.main.get_param_callback` | دالة |
| `تايبر_مين_جلب_بارام_كومبليتيون` | `typer.main.get_param_completion` | دالة |
| `تايبر_مين_جلب_جمّع` | `typer.main.get_group` | دالة |
| `تايبر_مين_جلب_جمّع_فروم_معلومات` | `typer.main.get_group_from_info` | دالة |
| `تايبر_مين_جلب_رد_نداء` | `typer.main.get_callback` | دالة |
| `تايبر_مين_جلب_كوماند` | `typer.main.get_command` | دالة |
| `تايبر_مين_جلب_كوماند_اسم` | `typer.main.get_command_name` | دالة |
| `تايبر_مين_جلب_كوماند_فروم_معلومات` | `typer.main.get_command_from_info` | دالة |
| `تايبر_مين_جلب_ينستال_كومبليتيون_ارجومينتس` | `typer.main.get_install_completion_arguments` | دالة |
| `تايبر_مين_سولف_تيبير_معلومات_ديفاولتس` | `typer.main.solve_typer_info_defaults` | دالة |
| `تايبر_مين_سولف_تيبير_معلومات_هيلب` | `typer.main.solve_typer_info_help` | دالة |
| `تايبر_مين_شغّل` | `typer.main.run` | دالة |
| `تايبر_مين_لاونتش` | `typer.main.launch` | دالة |
| `تايبر_مين_يكسيبت_هوك` | `typer.main.except_hook` | دالة |
| `تايبر_وتيلس_افتراضي_فاكتوري_اند_افتراضي_قيمة_خطأ` | `typer.utils.DefaultFactoryAndDefaultValueError` | دالة |
| `تايبر_وتيلس_انوتاتيد_بارام_ويث_افتراضي_قيمة_خطأ` | `typer.utils.AnnotatedParamWithDefaultValueError` | دالة |
| `تايبر_وتيلس_بارس_بولين_ينف_فار` | `typer.utils.parse_boolean_env_var` | دالة |
| `تايبر_وتيلس_جلب_بارامس_فروم_فونكتيون` | `typer.utils.get_params_from_function` | دالة |
| `تايبر_وتيلس_مولتيبل_تيبير_انوتاتيونس_خطأ` | `typer.utils.MultipleTyperAnnotationsError` | دالة |
| `تايبر_وتيلس_ميكسيد_انوتاتيد_اند_افتراضي_ستيل_خطأ` | `typer.utils.MixedAnnotatedAndDefaultStyleError` | دالة |
| `تايبر_يكسيبتيونس_ابورت` | `typer.exceptions.Abort` | دالة |
| `تايبر_يكسيبتيونس_تيبير_استثناء` | `typer.exceptions.TyperException` | دالة |
| `تايبر_يكسيبتيونس_تيبير_استثناء_فورمات_ميساج` | `typer.exceptions.TyperException.format_message` | دالة |
| `تايبر_يكسيبتيونس_يكسيت` | `typer.exceptions.Exit` | دالة |
| `تايبر_بارامس_TYPE_تشيكينج` | `typer.params.TYPE_CHECKING` | ثابت |
| `تايبر_ريتش_وتيلس_ALIGN_خيارات_PANEL` | `typer.rich_utils.ALIGN_OPTIONS_PANEL` | ثابت |
| `تايبر_ريتش_وتيلس_ALIGN_كوماندس_PANEL` | `typer.rich_utils.ALIGN_COMMANDS_PANEL` | ثابت |
| `تايبر_ريتش_وتيلس_ALIGN_يرورس_PANEL` | `typer.rich_utils.ALIGN_ERRORS_PANEL` | ثابت |
| `تايبر_ريتش_وتيلس_ANSI_بريفيكس` | `typer.rich_utils.ANSI_PREFIX` | ثابت |
| `تايبر_ريتش_وتيلس_COLOR_سيستيم` | `typer.rich_utils.COLOR_SYSTEM` | ثابت |
| `تايبر_ريتش_وتيلس_RANGE_نص` | `typer.rich_utils.RANGE_STRING` | ثابت |
| `تايبر_ريتش_وتيلس_RICH_HELP` | `typer.rich_utils.RICH_HELP` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_TYPES` | `typer.rich_utils.STYLE_TYPES` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_TYPES_سيباراتور` | `typer.rich_utils.STYLE_TYPES_SEPARATOR` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_USAGE` | `typer.rich_utils.STYLE_USAGE` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_USAGE_كوماند` | `typer.rich_utils.STYLE_USAGE_COMMAND` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_ابورتيد` | `typer.rich_utils.STYLE_ABORTED` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيار` | `typer.rich_utils.STYLE_OPTION` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيار_HELP` | `typer.rich_utils.STYLE_OPTION_HELP` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيار_افتراضي` | `typer.rich_utils.STYLE_OPTION_DEFAULT` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيار_ينفار` | `typer.rich_utils.STYLE_OPTION_ENVVAR` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيارات_PANEL_بوردير` | `typer.rich_utils.STYLE_OPTIONS_PANEL_BORDER` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_BOX` | `typer.rich_utils.STYLE_OPTIONS_TABLE_BOX` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_PAD_EDGE` | `typer.rich_utils.STYLE_OPTIONS_TABLE_PAD_EDGE` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_SHOW_LINES` | `typer.rich_utils.STYLE_OPTIONS_TABLE_SHOW_LINES` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_خيارات_TABLE_ليدينج` | `typer.rich_utils.STYLE_OPTIONS_TABLE_LEADING` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_ديبريكاتيد` | `typer.rich_utils.STYLE_DEPRECATED` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_ديبريكاتيد_كوماند` | `typer.rich_utils.STYLE_DEPRECATED_COMMAND` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_ريكويريد_LONG` | `typer.rich_utils.STYLE_REQUIRED_LONG` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_ريكويريد_SHORT` | `typer.rich_utils.STYLE_REQUIRED_SHORT` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_سويتش` | `typer.rich_utils.STYLE_SWITCH` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_كوماندس_PANEL_بوردير` | `typer.rich_utils.STYLE_COMMANDS_PANEL_BORDER` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_BOX` | `typer.rich_utils.STYLE_COMMANDS_TABLE_BOX` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_FIRST_كولومن` | `typer.rich_utils.STYLE_COMMANDS_TABLE_FIRST_COLUMN` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_PAD_EDGE` | `typer.rich_utils.STYLE_COMMANDS_TABLE_PAD_EDGE` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_SHOW_LINES` | `typer.rich_utils.STYLE_COMMANDS_TABLE_SHOW_LINES` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_كوماندس_TABLE_ليدينج` | `typer.rich_utils.STYLE_COMMANDS_TABLE_LEADING` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_نيجاتيف_خيار` | `typer.rich_utils.STYLE_NEGATIVE_OPTION` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_نيجاتيف_سويتش` | `typer.rich_utils.STYLE_NEGATIVE_SWITCH` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_هيلبتيكست` | `typer.rich_utils.STYLE_HELPTEXT` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_هيلبتيكست_FIRST_LINE` | `typer.rich_utils.STYLE_HELPTEXT_FIRST_LINE` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_يرورس_PANEL_بوردير` | `typer.rich_utils.STYLE_ERRORS_PANEL_BORDER` | ثابت |
| `تايبر_ريتش_وتيلس_STYLE_يرورس_سوجيستيون` | `typer.rich_utils.STYLE_ERRORS_SUGGESTION` | ثابت |
| `تايبر_ريتش_وتيلس_ابورتيد_TEXT` | `typer.rich_utils.ABORTED_TEXT` | ثابت |
| `تايبر_ريتش_وتيلس_ارجومينتس_PANEL_TITLE` | `typer.rich_utils.ARGUMENTS_PANEL_TITLE` | ثابت |
| `تايبر_ريتش_وتيلس_افتراضي_نص` | `typer.rich_utils.DEFAULT_STRING` | ثابت |
| `تايبر_ريتش_وتيلس_خيارات_PANEL_TITLE` | `typer.rich_utils.OPTIONS_PANEL_TITLE` | ثابت |
| `تايبر_ريتش_وتيلس_ديبريكاتيد_نص` | `typer.rich_utils.DEPRECATED_STRING` | ثابت |
| `تايبر_ريتش_وتيلس_ريكويريد_LONG_نص` | `typer.rich_utils.REQUIRED_LONG_STRING` | ثابت |
| `تايبر_ريتش_وتيلس_ريكويريد_SHORT_نص` | `typer.rich_utils.REQUIRED_SHORT_STRING` | ثابت |
| `تايبر_ريتش_وتيلس_كوماندس_PANEL_TITLE` | `typer.rich_utils.COMMANDS_PANEL_TITLE` | ثابت |
| `تايبر_ريتش_وتيلس_ماركوب_MODE_RICH` | `typer.rich_utils.MARKUP_MODE_RICH` | ثابت |
| `تايبر_ريتش_وتيلس_ماركوب_MODE_ماركدون` | `typer.rich_utils.MARKUP_MODE_MARKDOWN` | ثابت |
| `تايبر_ريتش_وتيلس_يرورس_PANEL_TITLE` | `typer.rich_utils.ERRORS_PANEL_TITLE` | ثابت |
| `تايبر_ريتش_وتيلس_ينفار_نص` | `typer.rich_utils.ENVVAR_STRING` | ثابت |
| `تايبر_كلي_HAS_RICH` | `typer.cli.HAS_RICH` | ثابت |
| `تايبر_كلي_ماركوب_MODE_KEY` | `typer.cli.MARKUP_MODE_KEY` | ثابت |
| `تايبر_كور_HAS_RICH` | `typer.core.HAS_RICH` | ثابت |
| `تايبر_كور_افتراضي_ماركوب_MODE` | `typer.core.DEFAULT_MARKUP_MODE` | ثابت |
| `تايبر_كور_ماركوب_MODE_KEY` | `typer.core.MARKUP_MODE_KEY` | ثابت |
| `تايبر_كولورس_BLACK` | `typer.colors.BLACK` | ثابت |
| `تايبر_كولورس_BLUE` | `typer.colors.BLUE` | ثابت |
| `تايبر_كولورس_CYAN` | `typer.colors.CYAN` | ثابت |
| `تايبر_كولورس_GREEN` | `typer.colors.GREEN` | ثابت |
| `تايبر_كولورس_RED` | `typer.colors.RED` | ثابت |
| `تايبر_كولورس_RESET` | `typer.colors.RESET` | ثابت |
| `تايبر_كولورس_WHITE` | `typer.colors.WHITE` | ثابت |
| `تايبر_كولورس_بريغت_BLACK` | `typer.colors.BRIGHT_BLACK` | ثابت |
| `تايبر_كولورس_بريغت_BLUE` | `typer.colors.BRIGHT_BLUE` | ثابت |
| `تايبر_كولورس_بريغت_CYAN` | `typer.colors.BRIGHT_CYAN` | ثابت |
| `تايبر_كولورس_بريغت_GREEN` | `typer.colors.BRIGHT_GREEN` | ثابت |
| `تايبر_كولورس_بريغت_RED` | `typer.colors.BRIGHT_RED` | ثابت |
| `تايبر_كولورس_بريغت_WHITE` | `typer.colors.BRIGHT_WHITE` | ثابت |
| `تايبر_كولورس_بريغت_ماجينتا` | `typer.colors.BRIGHT_MAGENTA` | ثابت |
| `تايبر_كولورس_بريغت_يلو` | `typer.colors.BRIGHT_YELLOW` | ثابت |
| `تايبر_كولورس_ماجينتا` | `typer.colors.MAGENTA` | ثابت |
| `تايبر_كولورس_يلو` | `typer.colors.YELLOW` | ثابت |
| `تايبر_موديلس_TYPE_تشيكينج` | `typer.models.TYPE_CHECKING` | ثابت |
| `تايبر_مين_HAS_RICH` | `typer.main.HAS_RICH` | ثابت |
| `تايبر_مين_افتراضي_ماركوب_MODE` | `typer.main.DEFAULT_MARKUP_MODE` | ثابت |
