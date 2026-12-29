Last updated: 2026-12-05

# مكتبة sarge للغة APL

مكتبة sarge للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sarge`.

## التثبيت

```
عمار مكتبة تحميل sarge
```

أو من داخل مشروعك:

```apl
استورد sarge
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sarge`، فلازم تكون متسطبة:

```
pip install sarge
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 73، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سارج_بارس_كوماند_سطر` | `sarge.parse_command_line` | دالة |
| `سارج_بوبين` | `sarge.Popen` | دالة |
| `سارج_بيبيلين` | `sarge.Pipeline` | دالة |
| `سارج_بيبيلين_أغلق` | `sarge.Pipeline.close` | دالة |
| `سارج_بيبيلين_انتظار` | `sarge.Pipeline.wait` | دالة |
| `سارج_بيبيلين_انتظار_يفينتس` | `sarge.Pipeline.wait_events` | دالة |
| `سارج_بيبيلين_بول_آخر` | `sarge.Pipeline.poll_last` | دالة |
| `سارج_بيبيلين_بول_كل` | `sarge.Pipeline.poll_all` | دالة |
| `سارج_بيبيلين_جد_آخر_كوماند` | `sarge.Pipeline.find_last_command` | دالة |
| `سارج_بيبيلين_جديد_كوماند` | `sarge.Pipeline.new_command` | دالة |
| `سارج_بيبيلين_جلب_ريديريكتس` | `sarge.Pipeline.get_redirects` | دالة |
| `سارج_بيبيلين_جلب_ستاتوس` | `sarge.Pipeline.get_status` | دالة |
| `سارج_بيبيلين_شغّل` | `sarge.Pipeline.run` | دالة |
| `سارج_بيبيلين_شغّل_بيبيلين_نود` | `sarge.Pipeline.run_pipeline_node` | دالة |
| `سارج_بيبيلين_شغّل_قائمة_نود` | `sarge.Pipeline.run_list_node` | دالة |
| `سارج_بيبيلين_شغّل_كوماند_نود` | `sarge.Pipeline.run_command_node` | دالة |
| `سارج_بيبيلين_شغّل_لوجيكال_نود` | `sarge.Pipeline.run_logical_node` | دالة |
| `سارج_بيبيلين_شغّل_نود` | `sarge.Pipeline.run_node` | دالة |
| `سارج_بيبيلين_شغّل_نود_ين_ثريد` | `sarge.Pipeline.run_node_in_thread` | دالة |
| `سارج_جلب_بوث` | `sarge.get_both` | دالة |
| `سارج_جلب_ستداوت` | `sarge.get_stdout` | دالة |
| `سارج_جلب_ستدير` | `sarge.get_stderr` | دالة |
| `سارج_شغّل` | `sarge.run` | دالة |
| `سارج_شليكست_شيل_شليكس` | `sarge.shlext.shell_shlex` | دالة |
| `سارج_شليكست_شيل_شليكس_اقرأ_توكين` | `sarge.shlext.shell_shlex.read_token` | دالة |
| `سارج_شيل_فورمات` | `sarge.shell_format` | دالة |
| `سارج_شيل_فورماتير` | `sarge.ShellFormatter` | دالة |
| `سارج_شيل_فورماتير_كونفيرت_فيلد` | `sarge.ShellFormatter.convert_field` | دالة |
| `سارج_شيل_كوت` | `sarge.shell_quote` | دالة |
| `سارج_فيدير` | `sarge.Feeder` | دالة |
| `سارج_فيدير_أغلق` | `sarge.Feeder.close` | دالة |
| `سارج_فيدير_فيد` | `sarge.Feeder.feed` | دالة |
| `سارج_فيدير_فيلينو` | `sarge.Feeder.fileno` | دالة |
| `سارج_كابتور` | `sarge.Capture` | دالة |
| `سارج_كابتور_أضف_تدفق` | `sarge.Capture.add_stream` | دالة |
| `سارج_كابتور_أغلق` | `sarge.Capture.close` | دالة |
| `سارج_كابتور_اقرأ` | `sarge.Capture.read` | دالة |
| `سارج_كابتور_اقرأ_1` | `sarge.Capture.read1` | دالة |
| `سارج_كابتور_بوث` | `sarge.capture_both` | دالة |
| `سارج_كابتور_ريدابل` | `sarge.Capture.readable` | دالة |
| `سارج_كابتور_ريدلين` | `sarge.Capture.readline` | دالة |
| `سارج_كابتور_ريدلينيس` | `sarge.Capture.readlines` | دالة |
| `سارج_كابتور_ريدير` | `sarge.Capture.reader` | دالة |
| `سارج_كابتور_ستداوت` | `sarge.capture_stdout` | دالة |
| `سارج_كابتور_ستدير` | `sarge.capture_stderr` | دالة |
| `سارج_كابتور_ستريمس_افتح` | `sarge.Capture.streams_open` | دالة |
| `سارج_كابتور_سيكابل` | `sarge.Capture.seekable` | دالة |
| `سارج_كابتور_فلوش` | `sarge.Capture.flush` | دالة |
| `سارج_كابتور_وريتابل` | `sarge.Capture.writable` | دالة |
| `سارج_كابتور_يكسبيكت` | `sarge.Capture.expect` | دالة |
| `سارج_كوبير` | `sarge.copier` | دالة |
| `سارج_كوماند` | `sarge.Command` | دالة |
| `سارج_كوماند_انتظار` | `sarge.Command.wait` | دالة |
| `سارج_كوماند_بول` | `sarge.Command.poll` | دالة |
| `سارج_كوماند_تيرمينات` | `sarge.Command.terminate` | دالة |
| `سارج_كوماند_سطر_بارسير` | `sarge.CommandLineParser` | دالة |
| `سارج_كوماند_سطر_بارسير_أضف_ريديريكتيون` | `sarge.CommandLineParser.add_redirection` | دالة |
| `سارج_كوماند_سطر_بارسير_استهلك` | `sarge.CommandLineParser.consume` | دالة |
| `سارج_كوماند_سطر_بارسير_اطّلع_توكين` | `sarge.CommandLineParser.peek_token` | دالة |
| `سارج_كوماند_سطر_بارسير_التالي_توكين` | `sarge.CommandLineParser.next_token` | دالة |
| `سارج_كوماند_سطر_بارسير_بارس` | `sarge.CommandLineParser.parse` | دالة |
| `سارج_كوماند_سطر_بارسير_بارس_بيبيلين` | `sarge.CommandLineParser.parse_pipeline` | دالة |
| `سارج_كوماند_سطر_بارسير_بارس_قائمة` | `sarge.CommandLineParser.parse_list` | دالة |
| `سارج_كوماند_سطر_بارسير_بارس_كوماند` | `sarge.CommandLineParser.parse_command` | دالة |
| `سارج_كوماند_سطر_بارسير_بارس_كوماند_جزء` | `sarge.CommandLineParser.parse_command_part` | دالة |
| `سارج_كوماند_سطر_بارسير_بارس_لوجيكال` | `sarge.CommandLineParser.parse_logical` | دالة |
| `سارج_كوماند_سطر_بارسير_جلب_فاليد_كونترولس` | `sarge.CommandLineParser.get_valid_controls` | دالة |
| `سارج_كوماند_شغّل` | `sarge.Command.run` | دالة |
| `سارج_كوماند_كيل` | `sarge.Command.kill` | دالة |
| `سارج_نود` | `sarge.Node` | دالة |
| `سارج_وتيلس_هل_مين_ثريد` | `sarge.utils.is_main_thread` | دالة |
| `سارج_ويث_ميكسين` | `sarge.WithMixin` | دالة |
| `سارج_ينسور_تدفق` | `sarge.ensure_stream` | دالة |
| `سارج_PY3` | `sarge.PY3` | ثابت |
| `سارج_ستدير` | `sarge.STDERR` | ثابت |
| `سارج_شليكست_PY3` | `sarge.shlext.PY3` | ثابت |
