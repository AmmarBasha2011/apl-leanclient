# مكتبة leanclient للغة APL

مكتبة leanclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `leanclient`.

## التثبيت

```
عمار مكتبة تحميل leanclient
```

أو من داخل مشروعك:

```apl
استورد leanclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `leanclient`، فلازم تكون متسطبة:

```
pip install leanclient
```

## الكلمات اللي بتضيفها

**172 عنصراً عربياً** (الدوال: 167، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لينكلينت_أساس_كلينت_LSP_بروتوكول_خطأ` | `leanclient.base_client.LSPProtocolError` | دالة |
| `لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت` | `leanclient.base_client.BaseLeanLSPClient` | دالة |
| `لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_أغلق` | `leanclient.base_client.BaseLeanLSPClient.close` | دالة |
| `لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_امسح_هيستوري` | `leanclient.base_client.BaseLeanLSPClient.clear_history` | دالة |
| `لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_بويلد_بروجيكت` | `leanclient.base_client.BaseLeanLSPClient.build_project` | دالة |
| `لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_جلب_ينف` | `leanclient.base_client.BaseLeanLSPClient.get_env` | دالة |
| `لينكلينت_بول_لين_كلينت_بول` | `leanclient.pool.LeanClientPool` | دالة |
| `لينكلينت_بول_لين_كلينت_بول_سوبميت` | `leanclient.pool.LeanClientPool.submit` | دالة |
| `لينكلينت_بول_لين_كلينت_بول_طبّق` | `leanclient.pool.LeanClientPool.map` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت` | `leanclient.single_file_client.SingleFileClient` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_أغلق_ملف` | `leanclient.single_file_client.SingleFileClient.close_file` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_ابلي_كود_اكتيون_ريسولف` | `leanclient.single_file_client.SingleFileClient.apply_code_action_resolve` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_افتح_ملف` | `leanclient.single_file_client.SingleFileClient.open_file` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_بريبار_مودول_هيرارتشي` | `leanclient.single_file_client.SingleFileClient.prepare_module_hierarchy` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_بويلد_بروجيكت` | `leanclient.single_file_client.SingleFileClient.build_project` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_استدعاء_هيرارتشي_اوتجوينج` | `leanclient.single_file_client.SingleFileClient.get_call_hierarchy_outgoing` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_استدعاء_هيرارتشي_عناصر` | `leanclient.single_file_client.SingleFileClient.get_call_hierarchy_items` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_استدعاء_هيرارتشي_ينكومينج` | `leanclient.single_file_client.SingleFileClient.get_call_hierarchy_incoming` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_تيرم_جول` | `leanclient.single_file_client.SingleFileClient.get_term_goal` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_جول` | `leanclient.single_file_client.SingleFileClient.get_goal` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_دوكومينت_سيمبولس` | `leanclient.single_file_client.SingleFileClient.get_document_symbols` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_دوكومينت_هيغليغتس` | `leanclient.single_file_client.SingleFileClient.get_document_highlights` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_دياجنوستيكس` | `leanclient.single_file_client.SingleFileClient.get_diagnostics` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ديفينيتيونس` | `leanclient.single_file_client.SingleFileClient.get_definitions` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ديكلاراتيونس` | `leanclient.single_file_client.SingleFileClient.get_declarations` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ريفيرينسيس` | `leanclient.single_file_client.SingleFileClient.get_references` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_سيمانتيك_توكينس` | `leanclient.single_file_client.SingleFileClient.get_semantic_tokens` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_سيمانتيك_توكينس_مدى` | `leanclient.single_file_client.SingleFileClient.get_semantic_tokens_range` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_فولدينج_رانجيس` | `leanclient.single_file_client.SingleFileClient.get_folding_ranges` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كود_اكتيون_ريسولف` | `leanclient.single_file_client.SingleFileClient.get_code_action_resolve` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كود_اكتيونس` | `leanclient.single_file_client.SingleFileClient.get_code_actions` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كومبليتيون_عنصر_ريسولف` | `leanclient.single_file_client.SingleFileClient.get_completion_item_resolve` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كومبليتيونس` | `leanclient.single_file_client.SingleFileClient.get_completions` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_معلومات_تريس` | `leanclient.single_file_client.SingleFileClient.get_info_trees` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ملف_كونتينت` | `leanclient.single_file_client.SingleFileClient.get_file_content` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_مودول_يمبورتس` | `leanclient.single_file_client.SingleFileClient.get_module_imports` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_مودول_يمبورتيد_حسب` | `leanclient.single_file_client.SingleFileClient.get_module_imported_by` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_نوع_ديفينيتيونس` | `leanclient.single_file_client.SingleFileClient.get_type_definitions` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_هوفير` | `leanclient.single_file_client.SingleFileClient.get_hover` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ويدجيت_ساورك` | `leanclient.single_file_client.SingleFileClient.get_widget_source` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ويدجيتس` | `leanclient.single_file_client.SingleFileClient.get_widgets` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ينتيراكتيف_دياجنوستيكس` | `leanclient.single_file_client.SingleFileClient.get_interactive_diagnostics` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_حدّث_ملف` | `leanclient.single_file_client.SingleFileClient.update_file` | دالة |
| `لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_حدّث_ملف_كونتينت` | `leanclient.single_file_client.SingleFileClient.update_file_content` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت` | `leanclient.client.LeanLSPClient` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_إنشاء_ملف_كلينت` | `leanclient.client.LeanLSPClient.create_file_client` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_ابلي_كود_اكتيون_ريسولف` | `leanclient.client.LeanLSPClient.apply_code_action_resolve` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_بريبار_مودول_هيرارتشي` | `leanclient.client.LeanLSPClient.prepare_module_hierarchy` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_استدعاء_هيرارتشي_اوتجوينج` | `leanclient.client.LeanLSPClient.get_call_hierarchy_outgoing` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_استدعاء_هيرارتشي_عناصر` | `leanclient.client.LeanLSPClient.get_call_hierarchy_items` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_استدعاء_هيرارتشي_ينكومينج` | `leanclient.client.LeanLSPClient.get_call_hierarchy_incoming` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_تيرم_جول` | `leanclient.client.LeanLSPClient.get_term_goal` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_جول` | `leanclient.client.LeanLSPClient.get_goal` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_دوكومينت_سيمبولس` | `leanclient.client.LeanLSPClient.get_document_symbols` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_دوكومينت_هيغليغتس` | `leanclient.client.LeanLSPClient.get_document_highlights` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_ديفينيتيونس` | `leanclient.client.LeanLSPClient.get_definitions` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_ديكلاراتيونس` | `leanclient.client.LeanLSPClient.get_declarations` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_ريفيرينسيس` | `leanclient.client.LeanLSPClient.get_references` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_سيمانتيك_توكينس` | `leanclient.client.LeanLSPClient.get_semantic_tokens` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_سيمانتيك_توكينس_مدى` | `leanclient.client.LeanLSPClient.get_semantic_tokens_range` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_فولدينج_رانجيس` | `leanclient.client.LeanLSPClient.get_folding_ranges` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_كود_اكتيون_ريسولف` | `leanclient.client.LeanLSPClient.get_code_action_resolve` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_كود_اكتيونس` | `leanclient.client.LeanLSPClient.get_code_actions` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_كومبليتيون_عنصر_ريسولف` | `leanclient.client.LeanLSPClient.get_completion_item_resolve` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_كومبليتيونس` | `leanclient.client.LeanLSPClient.get_completions` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_معلومات_تريس` | `leanclient.client.LeanLSPClient.get_info_trees` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_مودول_يمبورتس` | `leanclient.client.LeanLSPClient.get_module_imports` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_مودول_يمبورتيد_حسب` | `leanclient.client.LeanLSPClient.get_module_imported_by` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_نوع_ديفينيتيونس` | `leanclient.client.LeanLSPClient.get_type_definitions` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_هوفير` | `leanclient.client.LeanLSPClient.get_hover` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_ويدجيت_ساورك` | `leanclient.client.LeanLSPClient.get_widget_source` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_ويدجيتس` | `leanclient.client.LeanLSPClient.get_widgets` | دالة |
| `لينكلينت_كلينت_لين_LSP_كلينت_جلب_ينتيراكتيف_دياجنوستيكس` | `leanclient.client.LeanLSPClient.get_interactive_diagnostics` | دالة |
| `لينكلينت_معلومات_تري_بارس_معلومات_تري` | `leanclient.info_tree.parse_info_tree` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير` | `leanclient.file_manager.LSPFileManager` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_أغلق_فيليس` | `leanclient.file_manager.LSPFileManager.close_files` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_أغلق_كل_فيليس` | `leanclient.file_manager.LSPFileManager.close_all_files` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_افتح_فيليس` | `leanclient.file_manager.LSPFileManager.open_files` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_افتح_ملف` | `leanclient.file_manager.LSPFileManager.open_file` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_جلب_دياجنوستيكس` | `leanclient.file_manager.LSPFileManager.get_diagnostics` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_جلب_ملف_كونتينت` | `leanclient.file_manager.LSPFileManager.get_file_content` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_حدّث_ملف` | `leanclient.file_manager.LSPFileManager.update_file` | دالة |
| `لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_حدّث_ملف_كونتينت` | `leanclient.file_manager.LSPFileManager.update_file_content` | دالة |
| `لينكلينت_ملف_ماناجير_دياجنوستيكس_نتيجة` | `leanclient.file_manager.DiagnosticsResult` | دالة |
| `لينكلينت_ملف_ماناجير_ملف_حالة` | `leanclient.file_manager.FileState` | دالة |
| `لينكلينت_ملف_ماناجير_ملف_حالة_ريسيت_بعد_تشانج` | `leanclient.file_manager.FileState.reset_after_change` | دالة |
| `لينكلينت_ملف_ماناجير_ملف_حالة_صفّي_دياجنوستيكس_حسب_مدى` | `leanclient.file_manager.FileState.filter_diagnostics_by_range` | دالة |
| `لينكلينت_ملف_ماناجير_ملف_حالة_هل_ريدي` | `leanclient.file_manager.FileState.is_ready` | دالة |
| `لينكلينت_ملف_ماناجير_ملف_حالة_هل_سطر_مدى_كومبليت` | `leanclient.file_manager.FileState.is_line_range_complete` | دالة |
| `لينكلينت_وتيلس_ابلي_تشانجيس_إلى_نص` | `leanclient.utils.apply_changes_to_text` | دالة |
| `لينكلينت_وتيلس_جلب_دياجنوستيكس_ين_مدى` | `leanclient.utils.get_diagnostics_in_range` | دالة |
| `لينكلينت_وتيلس_دوكومينت_كونتينت_تشانج` | `leanclient.utils.DocumentContentChange` | دالة |
| `لينكلينت_وتيلس_دوكومينت_كونتينت_تشانج_جلب_قاموس` | `leanclient.utils.DocumentContentChange.get_dict` | دالة |
| `لينكلينت_وتيلس_دوكومينت_كونتينت_تشانج_هل_فول_تشانج` | `leanclient.utils.DocumentContentChange.is_full_change` | دالة |
| `لينكلينت_وتيلس_سيمانتيك_توكين_بروسيسور` | `leanclient.utils.SemanticTokenProcessor` | دالة |
| `لينكلينت_وتيلس_نورماليز_نيولينيس` | `leanclient.utils.normalize_newlines` | دالة |
| `لينكلينت_وتيلس_نيدس_ماثليب_ذاكرة_مؤقتة_جلب` | `leanclient.utils.needs_mathlib_cache_get` | دالة |
| `لينكلينت_وتيلس_يكسبيريمينتال` | `leanclient.utils.experimental` | دالة |
| `لينكلينت_وتيلس_يكستراكت_ويدجيتس_فروم_ينتيراكتيف_دياج` | `leanclient.utils.extract_widgets_from_interactive_diag` | دالة |
| `لينكلينت_يو_ترانسبورت_لسب_ترانسبورت` | `leanclient.aio.transport.LspTransport` | دالة |
| `لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_أغلق` | `leanclient.aio.transport.LspTransport.close` | دالة |
| `لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_بدء` | `leanclient.aio.transport.LspTransport.start` | دالة |
| `لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_ريكويست` | `leanclient.aio.transport.LspTransport.request` | دالة |
| `لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_ستدير_ذيل` | `leanclient.aio.transport.LspTransport.stderr_tail` | دالة |
| `لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_نوتيفي` | `leanclient.aio.transport.LspTransport.notify` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة` | `leanclient.aio.document.DocState` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_أسطر` | `leanclient.aio.document.DocState.lines` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_تاوتش` | `leanclient.aio.document.DocState.touch` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_ريبلاك_نص` | `leanclient.aio.document.DocState.replace_text` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_ريسيت_بعد_ريوبين` | `leanclient.aio.document.DocState.reset_after_reopen` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_عند_بوبليش_دياجنوستيكس` | `leanclient.aio.document.DocState.on_publish_diagnostics` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_عند_ستال_ديبيندينسي` | `leanclient.aio.document.DocState.on_stale_dependency` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_عند_ملف_بروجريس` | `leanclient.aio.document.DocState.on_file_progress` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_حالة_مارك_كراشيد` | `leanclient.aio.document.DocState.mark_crashed` | دالة |
| `لينكلينت_يو_دوكومينت_دوك_ستاتوس` | `leanclient.aio.document.DocStatus` | دالة |
| `لينكلينت_يو_سكراتش_تريال_نتيجة` | `leanclient.aio.scratch.TrialResult` | دالة |
| `لينكلينت_يو_سكراتش_سكراتش_بول` | `leanclient.aio.scratch.ScratchPool` | دالة |
| `لينكلينت_يو_سكراتش_سكراتش_بول_أغلق` | `leanclient.aio.scratch.ScratchPool.close` | دالة |
| `لينكلينت_يو_سكراتش_سكراتش_بول_شغّل` | `leanclient.aio.scratch.ScratchPool.run` | دالة |
| `لينكلينت_يو_سكراتش_سكراتش_بول_شغّل_تيكستس` | `leanclient.aio.scratch.ScratchPool.run_texts` | دالة |
| `لينكلينت_يو_سكراتش_سكراتش_بول_شغّل_كثير` | `leanclient.aio.scratch.ScratchPool.run_many` | دالة |
| `لينكلينت_يو_سكراتش_سكراتش_بول_شغّل_نص` | `leanclient.aio.scratch.ScratchPool.run_text` | دالة |
| `لينكلينت_يو_سكراتش_سكراتش_بول_وارم` | `leanclient.aio.scratch.ScratchPool.warm` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت` | `leanclient.aio.client.AsyncLeanLSPClient` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_أغلق` | `leanclient.aio.client.AsyncLeanLSPClient.close` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_أغلق_ملف` | `leanclient.aio.client.AsyncLeanLSPClient.close_file` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_افتح` | `leanclient.aio.client.AsyncLeanLSPClient.open` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_افتح_باثس` | `leanclient.aio.client.AsyncLeanLSPClient.open_paths` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_افتح_كثير` | `leanclient.aio.client.AsyncLeanLSPClient.open_many` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_انتظار_فور_يلينس` | `leanclient.aio.client.AsyncLeanLSPClient.wait_for_ileans` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_بارير` | `leanclient.aio.client.AsyncLeanLSPClient.barrier` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_بدء` | `leanclient.aio.client.AsyncLeanLSPClient.start` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_تيرم_جول` | `leanclient.aio.client.AsyncLeanLSPClient.term_goal` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جلب_ويدجيت_ساورك` | `leanclient.aio.client.AsyncLeanLSPClient.get_widget_source` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جلب_ويدجيتس` | `leanclient.aio.client.AsyncLeanLSPClient.get_widgets` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جوتو` | `leanclient.aio.client.AsyncLeanLSPClient.goto` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جول` | `leanclient.aio.client.AsyncLeanLSPClient.goal` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_حدّث` | `leanclient.aio.client.AsyncLeanLSPClient.update` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_دوكومينت_سيمبولس` | `leanclient.aio.client.AsyncLeanLSPClient.document_symbols` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_دياجنوستيكس` | `leanclient.aio.client.AsyncLeanLSPClient.diagnostics` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ربك_استدعاء` | `leanclient.aio.client.AsyncLeanLSPClient.rpc_call` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ريستارت_ملف` | `leanclient.aio.client.AsyncLeanLSPClient.restart_file` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ريفيرينسيس` | `leanclient.aio.client.AsyncLeanLSPClient.references` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ريلود_فروم_ديسك` | `leanclient.aio.client.AsyncLeanLSPClient.reload_from_disk` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كود_اكتيون_ريسولف` | `leanclient.aio.client.AsyncLeanLSPClient.code_action_resolve` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كود_اكتيونس` | `leanclient.aio.client.AsyncLeanLSPClient.code_actions` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كومبليتيون_ريسولف` | `leanclient.aio.client.AsyncLeanLSPClient.completion_resolve` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كومبليتيونس` | `leanclient.aio.client.AsyncLeanLSPClient.completions` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كونتينت` | `leanclient.aio.client.AsyncLeanLSPClient.content` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_هوفير` | `leanclient.aio.client.AsyncLeanLSPClient.hover` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_وركسباك_سيمبول` | `leanclient.aio.client.AsyncLeanLSPClient.workspace_symbol` | دالة |
| `لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ينتيراكتيف_جولس` | `leanclient.aio.client.AsyncLeanLSPClient.interactive_goals` | دالة |
| `لينكلينت_يو_كلينت_جول_نتيجة` | `leanclient.aio.client.GoalResult` | دالة |
| `لينكلينت_يو_كلينت_دياجنوستيكس_ريبورت` | `leanclient.aio.client.DiagnosticsReport` | دالة |
| `لينكلينت_يو_كونفيرت_بوسيتيون_إلى_وتف_16` | `leanclient.aio.convert.position_to_utf16` | دالة |
| `لينكلينت_يو_كونفيرت_بوسيتيون_فروم_وتف_16` | `leanclient.aio.convert.position_from_utf16` | دالة |
| `لينكلينت_يو_كونفيرت_كوديبوينت_إلى_وتف_16` | `leanclient.aio.convert.codepoint_to_utf16` | دالة |
| `لينكلينت_يو_كونفيرت_مدى_فروم_وتف_16` | `leanclient.aio.convert.range_from_utf16` | دالة |
| `لينكلينت_يو_كونفيرت_وتف_16_إلى_كوديبوينت` | `leanclient.aio.convert.utf16_to_codepoint` | دالة |
| `لينكلينت_يو_يرورس_لين_ترانسبورت_خطأ` | `leanclient.aio.errors.LeanTransportError` | دالة |
| `لينكلينت_يو_يرورس_لين_ربك_خطأ` | `leanclient.aio.errors.LeanRpcError` | دالة |
| `لينكلينت_يو_يرورس_لين_ريكويست_كانسيليد` | `leanclient.aio.errors.LeanRequestCancelled` | دالة |
| `لينكلينت_يو_يرورس_لين_ريكويست_مهلة` | `leanclient.aio.errors.LeanRequestTimeout` | دالة |
| `لينكلينت_يو_يرورس_لين_كلينت_خطأ` | `leanclient.aio.errors.LeanClientError` | دالة |
| `لينكلينت_يو_يرورس_لين_ملف_نوت_افتح` | `leanclient.aio.errors.LeanFileNotOpen` | دالة |
| `لينكلينت_يو_يرورس_لين_وركير_كراشيد` | `leanclient.aio.errors.LeanWorkerCrashed` | دالة |
| `لينكلينت_يو_يرورس_لين_ونسوبورتيد_فيرسيون` | `leanclient.aio.errors.LeanUnsupportedVersion` | دالة |
| `لينكلينت_أساس_كلينت_ينابل_لينكلينت_هيستوري` | `leanclient.base_client.ENABLE_LEANCLIENT_HISTORY` | ثابت |
| `لينكلينت_ملف_ماناجير_WAIT_POLL_ينتيرفال` | `leanclient.file_manager.WAIT_POLL_INTERVAL` | ثابت |
| `لينكلينت_ملف_ماناجير_دياجنوستيكس_GRACE_بيريود` | `leanclient.file_manager.DIAGNOSTICS_GRACE_PERIOD` | ثابت |
| `لينكلينت_يو_ترانسبورت_ريكويست_كانسيليد` | `leanclient.aio.transport.REQUEST_CANCELLED` | ثابت |
| `لينكلينت_يو_ترانسبورت_ميثود_NOT_FOUND` | `leanclient.aio.transport.METHOD_NOT_FOUND` | ثابت |
