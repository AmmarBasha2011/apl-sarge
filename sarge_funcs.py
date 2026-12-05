"""مولّد تلقائياً — مكتبة sarge لـ APL.

مكتبة sarge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sarge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SARGE_FUNCS = {
    "سارج_بارس_كوماند_سطر": "sarge.parse_command_line",
    "سارج_بوبين": "sarge.Popen",
    "سارج_بيبيلين": "sarge.Pipeline",
    "سارج_بيبيلين_أغلق": "sarge.Pipeline.close",
    "سارج_بيبيلين_انتظار": "sarge.Pipeline.wait",
    "سارج_بيبيلين_انتظار_يفينتس": "sarge.Pipeline.wait_events",
    "سارج_بيبيلين_بول_آخر": "sarge.Pipeline.poll_last",
    "سارج_بيبيلين_بول_كل": "sarge.Pipeline.poll_all",
    "سارج_بيبيلين_جد_آخر_كوماند": "sarge.Pipeline.find_last_command",
    "سارج_بيبيلين_جديد_كوماند": "sarge.Pipeline.new_command",
    "سارج_بيبيلين_جلب_ريديريكتس": "sarge.Pipeline.get_redirects",
    "سارج_بيبيلين_جلب_ستاتوس": "sarge.Pipeline.get_status",
    "سارج_بيبيلين_شغّل": "sarge.Pipeline.run",
    "سارج_بيبيلين_شغّل_بيبيلين_نود": "sarge.Pipeline.run_pipeline_node",
    "سارج_بيبيلين_شغّل_قائمة_نود": "sarge.Pipeline.run_list_node",
    "سارج_بيبيلين_شغّل_كوماند_نود": "sarge.Pipeline.run_command_node",
    "سارج_بيبيلين_شغّل_لوجيكال_نود": "sarge.Pipeline.run_logical_node",
    "سارج_بيبيلين_شغّل_نود": "sarge.Pipeline.run_node",
    "سارج_بيبيلين_شغّل_نود_ين_ثريد": "sarge.Pipeline.run_node_in_thread",
    "سارج_جلب_بوث": "sarge.get_both",
    "سارج_جلب_ستداوت": "sarge.get_stdout",
    "سارج_جلب_ستدير": "sarge.get_stderr",
    "سارج_شغّل": "sarge.run",
    "سارج_شليكست_شيل_شليكس": "sarge.shlext.shell_shlex",
    "سارج_شليكست_شيل_شليكس_اقرأ_توكين": "sarge.shlext.shell_shlex.read_token",
    "سارج_شيل_فورمات": "sarge.shell_format",
    "سارج_شيل_فورماتير": "sarge.ShellFormatter",
    "سارج_شيل_فورماتير_كونفيرت_فيلد": "sarge.ShellFormatter.convert_field",
    "سارج_شيل_كوت": "sarge.shell_quote",
    "سارج_فيدير": "sarge.Feeder",
    "سارج_فيدير_أغلق": "sarge.Feeder.close",
    "سارج_فيدير_فيد": "sarge.Feeder.feed",
    "سارج_فيدير_فيلينو": "sarge.Feeder.fileno",
    "سارج_كابتور": "sarge.Capture",
    "سارج_كابتور_أضف_تدفق": "sarge.Capture.add_stream",
    "سارج_كابتور_أغلق": "sarge.Capture.close",
    "سارج_كابتور_اقرأ": "sarge.Capture.read",
    "سارج_كابتور_اقرأ_1": "sarge.Capture.read1",
    "سارج_كابتور_بوث": "sarge.capture_both",
    "سارج_كابتور_ريدابل": "sarge.Capture.readable",
    "سارج_كابتور_ريدلين": "sarge.Capture.readline",
    "سارج_كابتور_ريدلينيس": "sarge.Capture.readlines",
    "سارج_كابتور_ريدير": "sarge.Capture.reader",
    "سارج_كابتور_ستداوت": "sarge.capture_stdout",
    "سارج_كابتور_ستدير": "sarge.capture_stderr",
    "سارج_كابتور_ستريمس_افتح": "sarge.Capture.streams_open",
    "سارج_كابتور_سيكابل": "sarge.Capture.seekable",
    "سارج_كابتور_فلوش": "sarge.Capture.flush",
    "سارج_كابتور_وريتابل": "sarge.Capture.writable",
    "سارج_كابتور_يكسبيكت": "sarge.Capture.expect",
    "سارج_كوبير": "sarge.copier",
    "سارج_كوماند": "sarge.Command",
    "سارج_كوماند_انتظار": "sarge.Command.wait",
    "سارج_كوماند_بول": "sarge.Command.poll",
    "سارج_كوماند_تيرمينات": "sarge.Command.terminate",
    "سارج_كوماند_سطر_بارسير": "sarge.CommandLineParser",
    "سارج_كوماند_سطر_بارسير_أضف_ريديريكتيون": "sarge.CommandLineParser.add_redirection",
    "سارج_كوماند_سطر_بارسير_استهلك": "sarge.CommandLineParser.consume",
    "سارج_كوماند_سطر_بارسير_اطّلع_توكين": "sarge.CommandLineParser.peek_token",
    "سارج_كوماند_سطر_بارسير_التالي_توكين": "sarge.CommandLineParser.next_token",
    "سارج_كوماند_سطر_بارسير_بارس": "sarge.CommandLineParser.parse",
    "سارج_كوماند_سطر_بارسير_بارس_بيبيلين": "sarge.CommandLineParser.parse_pipeline",
    "سارج_كوماند_سطر_بارسير_بارس_قائمة": "sarge.CommandLineParser.parse_list",
    "سارج_كوماند_سطر_بارسير_بارس_كوماند": "sarge.CommandLineParser.parse_command",
    "سارج_كوماند_سطر_بارسير_بارس_كوماند_جزء": "sarge.CommandLineParser.parse_command_part",
    "سارج_كوماند_سطر_بارسير_بارس_لوجيكال": "sarge.CommandLineParser.parse_logical",
    "سارج_كوماند_سطر_بارسير_جلب_فاليد_كونترولس": "sarge.CommandLineParser.get_valid_controls",
    "سارج_كوماند_شغّل": "sarge.Command.run",
    "سارج_كوماند_كيل": "sarge.Command.kill",
    "سارج_نود": "sarge.Node",
    "سارج_وتيلس_هل_مين_ثريد": "sarge.utils.is_main_thread",
    "سارج_ويث_ميكسين": "sarge.WithMixin",
    "سارج_ينسور_تدفق": "sarge.ensure_stream",
}

SARGE_CONSTS = {
    "سارج_PY3": "sarge.PY3",
    "سارج_ستدير": "sarge.STDERR",
    "سارج_شليكست_PY3": "sarge.shlext.PY3",
}

IMPORT_MODULES = ['sarge', 'sarge.shlext', 'sarge.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sarge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SARGE_HELP = [
    "# sarge - مكتبة sarge للغة APL",
]

_SARGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sarge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SARGE_CONSTS:
        return SARGE_CONSTS[word]
    if word in SARGE_FUNCS:
        return SARGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SARGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SARGE_TOKEN.sub(_sarge_replace, text)
