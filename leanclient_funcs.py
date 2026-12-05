"""مولّد تلقائياً — مكتبة leanclient لـ APL.

مكتبة leanclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية leanclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LEANCLIENT_FUNCS = {
    "لينكلينت_أساس_كلينت_LSP_بروتوكول_خطأ": "leanclient.base_client.LSPProtocolError",
    "لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت": "leanclient.base_client.BaseLeanLSPClient",
    "لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_أغلق": "leanclient.base_client.BaseLeanLSPClient.close",
    "لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_امسح_هيستوري": "leanclient.base_client.BaseLeanLSPClient.clear_history",
    "لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_بويلد_بروجيكت": "leanclient.base_client.BaseLeanLSPClient.build_project",
    "لينكلينت_أساس_كلينت_أساس_لين_LSP_كلينت_جلب_ينف": "leanclient.base_client.BaseLeanLSPClient.get_env",
    "لينكلينت_بول_لين_كلينت_بول": "leanclient.pool.LeanClientPool",
    "لينكلينت_بول_لين_كلينت_بول_سوبميت": "leanclient.pool.LeanClientPool.submit",
    "لينكلينت_بول_لين_كلينت_بول_طبّق": "leanclient.pool.LeanClientPool.map",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت": "leanclient.single_file_client.SingleFileClient",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_أغلق_ملف": "leanclient.single_file_client.SingleFileClient.close_file",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_ابلي_كود_اكتيون_ريسولف": "leanclient.single_file_client.SingleFileClient.apply_code_action_resolve",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_افتح_ملف": "leanclient.single_file_client.SingleFileClient.open_file",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_بريبار_مودول_هيرارتشي": "leanclient.single_file_client.SingleFileClient.prepare_module_hierarchy",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_بويلد_بروجيكت": "leanclient.single_file_client.SingleFileClient.build_project",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_استدعاء_هيرارتشي_اوتجوينج": "leanclient.single_file_client.SingleFileClient.get_call_hierarchy_outgoing",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_استدعاء_هيرارتشي_عناصر": "leanclient.single_file_client.SingleFileClient.get_call_hierarchy_items",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_استدعاء_هيرارتشي_ينكومينج": "leanclient.single_file_client.SingleFileClient.get_call_hierarchy_incoming",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_تيرم_جول": "leanclient.single_file_client.SingleFileClient.get_term_goal",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_جول": "leanclient.single_file_client.SingleFileClient.get_goal",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_دوكومينت_سيمبولس": "leanclient.single_file_client.SingleFileClient.get_document_symbols",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_دوكومينت_هيغليغتس": "leanclient.single_file_client.SingleFileClient.get_document_highlights",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_دياجنوستيكس": "leanclient.single_file_client.SingleFileClient.get_diagnostics",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ديفينيتيونس": "leanclient.single_file_client.SingleFileClient.get_definitions",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ديكلاراتيونس": "leanclient.single_file_client.SingleFileClient.get_declarations",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ريفيرينسيس": "leanclient.single_file_client.SingleFileClient.get_references",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_سيمانتيك_توكينس": "leanclient.single_file_client.SingleFileClient.get_semantic_tokens",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_سيمانتيك_توكينس_مدى": "leanclient.single_file_client.SingleFileClient.get_semantic_tokens_range",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_فولدينج_رانجيس": "leanclient.single_file_client.SingleFileClient.get_folding_ranges",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كود_اكتيون_ريسولف": "leanclient.single_file_client.SingleFileClient.get_code_action_resolve",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كود_اكتيونس": "leanclient.single_file_client.SingleFileClient.get_code_actions",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كومبليتيون_عنصر_ريسولف": "leanclient.single_file_client.SingleFileClient.get_completion_item_resolve",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_كومبليتيونس": "leanclient.single_file_client.SingleFileClient.get_completions",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_معلومات_تريس": "leanclient.single_file_client.SingleFileClient.get_info_trees",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ملف_كونتينت": "leanclient.single_file_client.SingleFileClient.get_file_content",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_مودول_يمبورتس": "leanclient.single_file_client.SingleFileClient.get_module_imports",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_مودول_يمبورتيد_حسب": "leanclient.single_file_client.SingleFileClient.get_module_imported_by",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_نوع_ديفينيتيونس": "leanclient.single_file_client.SingleFileClient.get_type_definitions",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_هوفير": "leanclient.single_file_client.SingleFileClient.get_hover",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ويدجيت_ساورك": "leanclient.single_file_client.SingleFileClient.get_widget_source",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ويدجيتس": "leanclient.single_file_client.SingleFileClient.get_widgets",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_جلب_ينتيراكتيف_دياجنوستيكس": "leanclient.single_file_client.SingleFileClient.get_interactive_diagnostics",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_حدّث_ملف": "leanclient.single_file_client.SingleFileClient.update_file",
    "لينكلينت_سينجل_ملف_كلينت_سينجل_ملف_كلينت_حدّث_ملف_كونتينت": "leanclient.single_file_client.SingleFileClient.update_file_content",
    "لينكلينت_كلينت_لين_LSP_كلينت": "leanclient.client.LeanLSPClient",
    "لينكلينت_كلينت_لين_LSP_كلينت_إنشاء_ملف_كلينت": "leanclient.client.LeanLSPClient.create_file_client",
    "لينكلينت_كلينت_لين_LSP_كلينت_ابلي_كود_اكتيون_ريسولف": "leanclient.client.LeanLSPClient.apply_code_action_resolve",
    "لينكلينت_كلينت_لين_LSP_كلينت_بريبار_مودول_هيرارتشي": "leanclient.client.LeanLSPClient.prepare_module_hierarchy",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_استدعاء_هيرارتشي_اوتجوينج": "leanclient.client.LeanLSPClient.get_call_hierarchy_outgoing",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_استدعاء_هيرارتشي_عناصر": "leanclient.client.LeanLSPClient.get_call_hierarchy_items",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_استدعاء_هيرارتشي_ينكومينج": "leanclient.client.LeanLSPClient.get_call_hierarchy_incoming",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_تيرم_جول": "leanclient.client.LeanLSPClient.get_term_goal",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_جول": "leanclient.client.LeanLSPClient.get_goal",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_دوكومينت_سيمبولس": "leanclient.client.LeanLSPClient.get_document_symbols",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_دوكومينت_هيغليغتس": "leanclient.client.LeanLSPClient.get_document_highlights",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_ديفينيتيونس": "leanclient.client.LeanLSPClient.get_definitions",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_ديكلاراتيونس": "leanclient.client.LeanLSPClient.get_declarations",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_ريفيرينسيس": "leanclient.client.LeanLSPClient.get_references",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_سيمانتيك_توكينس": "leanclient.client.LeanLSPClient.get_semantic_tokens",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_سيمانتيك_توكينس_مدى": "leanclient.client.LeanLSPClient.get_semantic_tokens_range",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_فولدينج_رانجيس": "leanclient.client.LeanLSPClient.get_folding_ranges",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_كود_اكتيون_ريسولف": "leanclient.client.LeanLSPClient.get_code_action_resolve",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_كود_اكتيونس": "leanclient.client.LeanLSPClient.get_code_actions",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_كومبليتيون_عنصر_ريسولف": "leanclient.client.LeanLSPClient.get_completion_item_resolve",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_كومبليتيونس": "leanclient.client.LeanLSPClient.get_completions",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_معلومات_تريس": "leanclient.client.LeanLSPClient.get_info_trees",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_مودول_يمبورتس": "leanclient.client.LeanLSPClient.get_module_imports",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_مودول_يمبورتيد_حسب": "leanclient.client.LeanLSPClient.get_module_imported_by",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_نوع_ديفينيتيونس": "leanclient.client.LeanLSPClient.get_type_definitions",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_هوفير": "leanclient.client.LeanLSPClient.get_hover",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_ويدجيت_ساورك": "leanclient.client.LeanLSPClient.get_widget_source",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_ويدجيتس": "leanclient.client.LeanLSPClient.get_widgets",
    "لينكلينت_كلينت_لين_LSP_كلينت_جلب_ينتيراكتيف_دياجنوستيكس": "leanclient.client.LeanLSPClient.get_interactive_diagnostics",
    "لينكلينت_معلومات_تري_بارس_معلومات_تري": "leanclient.info_tree.parse_info_tree",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير": "leanclient.file_manager.LSPFileManager",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_أغلق_فيليس": "leanclient.file_manager.LSPFileManager.close_files",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_أغلق_كل_فيليس": "leanclient.file_manager.LSPFileManager.close_all_files",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_افتح_فيليس": "leanclient.file_manager.LSPFileManager.open_files",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_افتح_ملف": "leanclient.file_manager.LSPFileManager.open_file",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_جلب_دياجنوستيكس": "leanclient.file_manager.LSPFileManager.get_diagnostics",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_جلب_ملف_كونتينت": "leanclient.file_manager.LSPFileManager.get_file_content",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_حدّث_ملف": "leanclient.file_manager.LSPFileManager.update_file",
    "لينكلينت_ملف_ماناجير_LSP_ملف_ماناجير_حدّث_ملف_كونتينت": "leanclient.file_manager.LSPFileManager.update_file_content",
    "لينكلينت_ملف_ماناجير_دياجنوستيكس_نتيجة": "leanclient.file_manager.DiagnosticsResult",
    "لينكلينت_ملف_ماناجير_ملف_حالة": "leanclient.file_manager.FileState",
    "لينكلينت_ملف_ماناجير_ملف_حالة_ريسيت_بعد_تشانج": "leanclient.file_manager.FileState.reset_after_change",
    "لينكلينت_ملف_ماناجير_ملف_حالة_صفّي_دياجنوستيكس_حسب_مدى": "leanclient.file_manager.FileState.filter_diagnostics_by_range",
    "لينكلينت_ملف_ماناجير_ملف_حالة_هل_ريدي": "leanclient.file_manager.FileState.is_ready",
    "لينكلينت_ملف_ماناجير_ملف_حالة_هل_سطر_مدى_كومبليت": "leanclient.file_manager.FileState.is_line_range_complete",
    "لينكلينت_وتيلس_ابلي_تشانجيس_إلى_نص": "leanclient.utils.apply_changes_to_text",
    "لينكلينت_وتيلس_جلب_دياجنوستيكس_ين_مدى": "leanclient.utils.get_diagnostics_in_range",
    "لينكلينت_وتيلس_دوكومينت_كونتينت_تشانج": "leanclient.utils.DocumentContentChange",
    "لينكلينت_وتيلس_دوكومينت_كونتينت_تشانج_جلب_قاموس": "leanclient.utils.DocumentContentChange.get_dict",
    "لينكلينت_وتيلس_دوكومينت_كونتينت_تشانج_هل_فول_تشانج": "leanclient.utils.DocumentContentChange.is_full_change",
    "لينكلينت_وتيلس_سيمانتيك_توكين_بروسيسور": "leanclient.utils.SemanticTokenProcessor",
    "لينكلينت_وتيلس_نورماليز_نيولينيس": "leanclient.utils.normalize_newlines",
    "لينكلينت_وتيلس_نيدس_ماثليب_ذاكرة_مؤقتة_جلب": "leanclient.utils.needs_mathlib_cache_get",
    "لينكلينت_وتيلس_يكسبيريمينتال": "leanclient.utils.experimental",
    "لينكلينت_وتيلس_يكستراكت_ويدجيتس_فروم_ينتيراكتيف_دياج": "leanclient.utils.extract_widgets_from_interactive_diag",
    "لينكلينت_يو_ترانسبورت_لسب_ترانسبورت": "leanclient.aio.transport.LspTransport",
    "لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_أغلق": "leanclient.aio.transport.LspTransport.close",
    "لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_بدء": "leanclient.aio.transport.LspTransport.start",
    "لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_ريكويست": "leanclient.aio.transport.LspTransport.request",
    "لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_ستدير_ذيل": "leanclient.aio.transport.LspTransport.stderr_tail",
    "لينكلينت_يو_ترانسبورت_لسب_ترانسبورت_نوتيفي": "leanclient.aio.transport.LspTransport.notify",
    "لينكلينت_يو_دوكومينت_دوك_حالة": "leanclient.aio.document.DocState",
    "لينكلينت_يو_دوكومينت_دوك_حالة_أسطر": "leanclient.aio.document.DocState.lines",
    "لينكلينت_يو_دوكومينت_دوك_حالة_تاوتش": "leanclient.aio.document.DocState.touch",
    "لينكلينت_يو_دوكومينت_دوك_حالة_ريبلاك_نص": "leanclient.aio.document.DocState.replace_text",
    "لينكلينت_يو_دوكومينت_دوك_حالة_ريسيت_بعد_ريوبين": "leanclient.aio.document.DocState.reset_after_reopen",
    "لينكلينت_يو_دوكومينت_دوك_حالة_عند_بوبليش_دياجنوستيكس": "leanclient.aio.document.DocState.on_publish_diagnostics",
    "لينكلينت_يو_دوكومينت_دوك_حالة_عند_ستال_ديبيندينسي": "leanclient.aio.document.DocState.on_stale_dependency",
    "لينكلينت_يو_دوكومينت_دوك_حالة_عند_ملف_بروجريس": "leanclient.aio.document.DocState.on_file_progress",
    "لينكلينت_يو_دوكومينت_دوك_حالة_مارك_كراشيد": "leanclient.aio.document.DocState.mark_crashed",
    "لينكلينت_يو_دوكومينت_دوك_ستاتوس": "leanclient.aio.document.DocStatus",
    "لينكلينت_يو_سكراتش_تريال_نتيجة": "leanclient.aio.scratch.TrialResult",
    "لينكلينت_يو_سكراتش_سكراتش_بول": "leanclient.aio.scratch.ScratchPool",
    "لينكلينت_يو_سكراتش_سكراتش_بول_أغلق": "leanclient.aio.scratch.ScratchPool.close",
    "لينكلينت_يو_سكراتش_سكراتش_بول_شغّل": "leanclient.aio.scratch.ScratchPool.run",
    "لينكلينت_يو_سكراتش_سكراتش_بول_شغّل_تيكستس": "leanclient.aio.scratch.ScratchPool.run_texts",
    "لينكلينت_يو_سكراتش_سكراتش_بول_شغّل_كثير": "leanclient.aio.scratch.ScratchPool.run_many",
    "لينكلينت_يو_سكراتش_سكراتش_بول_شغّل_نص": "leanclient.aio.scratch.ScratchPool.run_text",
    "لينكلينت_يو_سكراتش_سكراتش_بول_وارم": "leanclient.aio.scratch.ScratchPool.warm",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت": "leanclient.aio.client.AsyncLeanLSPClient",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_أغلق": "leanclient.aio.client.AsyncLeanLSPClient.close",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_أغلق_ملف": "leanclient.aio.client.AsyncLeanLSPClient.close_file",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_افتح": "leanclient.aio.client.AsyncLeanLSPClient.open",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_افتح_باثس": "leanclient.aio.client.AsyncLeanLSPClient.open_paths",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_افتح_كثير": "leanclient.aio.client.AsyncLeanLSPClient.open_many",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_انتظار_فور_يلينس": "leanclient.aio.client.AsyncLeanLSPClient.wait_for_ileans",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_بارير": "leanclient.aio.client.AsyncLeanLSPClient.barrier",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_بدء": "leanclient.aio.client.AsyncLeanLSPClient.start",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_تيرم_جول": "leanclient.aio.client.AsyncLeanLSPClient.term_goal",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جلب_ويدجيت_ساورك": "leanclient.aio.client.AsyncLeanLSPClient.get_widget_source",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جلب_ويدجيتس": "leanclient.aio.client.AsyncLeanLSPClient.get_widgets",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جوتو": "leanclient.aio.client.AsyncLeanLSPClient.goto",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_جول": "leanclient.aio.client.AsyncLeanLSPClient.goal",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_حدّث": "leanclient.aio.client.AsyncLeanLSPClient.update",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_دوكومينت_سيمبولس": "leanclient.aio.client.AsyncLeanLSPClient.document_symbols",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_دياجنوستيكس": "leanclient.aio.client.AsyncLeanLSPClient.diagnostics",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ربك_استدعاء": "leanclient.aio.client.AsyncLeanLSPClient.rpc_call",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ريستارت_ملف": "leanclient.aio.client.AsyncLeanLSPClient.restart_file",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ريفيرينسيس": "leanclient.aio.client.AsyncLeanLSPClient.references",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ريلود_فروم_ديسك": "leanclient.aio.client.AsyncLeanLSPClient.reload_from_disk",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كود_اكتيون_ريسولف": "leanclient.aio.client.AsyncLeanLSPClient.code_action_resolve",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كود_اكتيونس": "leanclient.aio.client.AsyncLeanLSPClient.code_actions",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كومبليتيون_ريسولف": "leanclient.aio.client.AsyncLeanLSPClient.completion_resolve",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كومبليتيونس": "leanclient.aio.client.AsyncLeanLSPClient.completions",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_كونتينت": "leanclient.aio.client.AsyncLeanLSPClient.content",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_هوفير": "leanclient.aio.client.AsyncLeanLSPClient.hover",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_وركسباك_سيمبول": "leanclient.aio.client.AsyncLeanLSPClient.workspace_symbol",
    "لينكلينت_يو_كلينت_اسينك_لين_LSP_كلينت_ينتيراكتيف_جولس": "leanclient.aio.client.AsyncLeanLSPClient.interactive_goals",
    "لينكلينت_يو_كلينت_جول_نتيجة": "leanclient.aio.client.GoalResult",
    "لينكلينت_يو_كلينت_دياجنوستيكس_ريبورت": "leanclient.aio.client.DiagnosticsReport",
    "لينكلينت_يو_كونفيرت_بوسيتيون_إلى_وتف_16": "leanclient.aio.convert.position_to_utf16",
    "لينكلينت_يو_كونفيرت_بوسيتيون_فروم_وتف_16": "leanclient.aio.convert.position_from_utf16",
    "لينكلينت_يو_كونفيرت_كوديبوينت_إلى_وتف_16": "leanclient.aio.convert.codepoint_to_utf16",
    "لينكلينت_يو_كونفيرت_مدى_فروم_وتف_16": "leanclient.aio.convert.range_from_utf16",
    "لينكلينت_يو_كونفيرت_وتف_16_إلى_كوديبوينت": "leanclient.aio.convert.utf16_to_codepoint",
    "لينكلينت_يو_يرورس_لين_ترانسبورت_خطأ": "leanclient.aio.errors.LeanTransportError",
    "لينكلينت_يو_يرورس_لين_ربك_خطأ": "leanclient.aio.errors.LeanRpcError",
    "لينكلينت_يو_يرورس_لين_ريكويست_كانسيليد": "leanclient.aio.errors.LeanRequestCancelled",
    "لينكلينت_يو_يرورس_لين_ريكويست_مهلة": "leanclient.aio.errors.LeanRequestTimeout",
    "لينكلينت_يو_يرورس_لين_كلينت_خطأ": "leanclient.aio.errors.LeanClientError",
    "لينكلينت_يو_يرورس_لين_ملف_نوت_افتح": "leanclient.aio.errors.LeanFileNotOpen",
    "لينكلينت_يو_يرورس_لين_وركير_كراشيد": "leanclient.aio.errors.LeanWorkerCrashed",
    "لينكلينت_يو_يرورس_لين_ونسوبورتيد_فيرسيون": "leanclient.aio.errors.LeanUnsupportedVersion",
}

LEANCLIENT_CONSTS = {
    "لينكلينت_أساس_كلينت_ينابل_لينكلينت_هيستوري": "leanclient.base_client.ENABLE_LEANCLIENT_HISTORY",
    "لينكلينت_ملف_ماناجير_WAIT_POLL_ينتيرفال": "leanclient.file_manager.WAIT_POLL_INTERVAL",
    "لينكلينت_ملف_ماناجير_دياجنوستيكس_GRACE_بيريود": "leanclient.file_manager.DIAGNOSTICS_GRACE_PERIOD",
    "لينكلينت_يو_ترانسبورت_ريكويست_كانسيليد": "leanclient.aio.transport.REQUEST_CANCELLED",
    "لينكلينت_يو_ترانسبورت_ميثود_NOT_FOUND": "leanclient.aio.transport.METHOD_NOT_FOUND",
}

IMPORT_MODULES = ['leanclient', 'leanclient.aio.client', 'leanclient.aio.convert', 'leanclient.aio.document', 'leanclient.aio.errors', 'leanclient.aio.scratch', 'leanclient.aio.transport', 'leanclient.base_client', 'leanclient.client', 'leanclient.file_manager', 'leanclient.info_tree', 'leanclient.pool', 'leanclient.single_file_client', 'leanclient.utils']
IMPORT_CHECK = r"(?<![\w.])(?:leanclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LEANCLIENT_HELP = [
    "# leanclient - مكتبة leanclient للغة APL",
]

_LEANCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _leanclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LEANCLIENT_CONSTS:
        return LEANCLIENT_CONSTS[word]
    if word in LEANCLIENT_FUNCS:
        return LEANCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LEANCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LEANCLIENT_TOKEN.sub(_leanclient_replace, text)
