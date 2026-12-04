"""مولّد تلقائياً — مكتبة dingtalk_stream لـ APL.

مكتبة dingtalk_stream للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dingtalk_stream، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DINGTALK_STREAM_FUNCS = {
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت": "dingtalk_stream.stream.DingTalkStreamClient",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_افتح_كونيكتيون": "dingtalk_stream.stream.DingTalkStreamClient.open_connection",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_باكجراوند_تاسك": "dingtalk_stream.stream.DingTalkStreamClient.background_task",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_بدء": "dingtalk_stream.stream.DingTalkStreamClient.start",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_بدء_فوريفير": "dingtalk_stream.stream.DingTalkStreamClient.start_forever",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_بر_بدء": "dingtalk_stream.stream.DingTalkStreamClient.pre_start",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_جلب_اكسيس_توكين": "dingtalk_stream.stream.DingTalkStreamClient.get_access_token",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_جلب_هوست_يب": "dingtalk_stream.stream.DingTalkStreamClient.get_host_ip",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_راوت_ميساج": "dingtalk_stream.stream.DingTalkStreamClient.route_message",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_ريجيستير_رد_نداء_هاندلير": "dingtalk_stream.stream.DingTalkStreamClient.register_callback_handler",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_ريجيستير_كل_يفينت_هاندلير": "dingtalk_stream.stream.DingTalkStreamClient.register_all_event_handler",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_ريسيت_اكسيس_توكين": "dingtalk_stream.stream.DingTalkStreamClient.reset_access_token",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_كيباليف": "dingtalk_stream.stream.DingTalkStreamClient.keepalive",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_وبلود_إلى_دينجتالك": "dingtalk_stream.stream.DingTalkStreamClient.upload_to_dingtalk",
    "دينجتالك_تدفق_تشاتبوت_اسينك_تشاتبوت_هاندلير": "dingtalk_stream.chatbot.AsyncChatbotHandler",
    "دينجتالك_تدفق_تشاتبوت_اسينك_تشاتبوت_هاندلير_بروسيس": "dingtalk_stream.chatbot.AsyncChatbotHandler.process",
    "دينجتالك_تدفق_تشاتبوت_اسينك_تشاتبوت_هاندلير_راو_بروسيس": "dingtalk_stream.chatbot.AsyncChatbotHandler.raw_process",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_ميساج": "dingtalk_stream.chatbot.ChatbotMessage",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_ميساج_إلى_قاموس": "dingtalk_stream.chatbot.ChatbotMessage.to_dict",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_ميساج_جلب_نص_قائمة": "dingtalk_stream.chatbot.ChatbotMessage.get_text_list",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_ميساج_جلب_يماج_قائمة": "dingtalk_stream.chatbot.ChatbotMessage.get_image_list",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_ميساج_فروم_قاموس": "dingtalk_stream.chatbot.ChatbotMessage.from_dict",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير": "dingtalk_stream.chatbot.ChatbotHandler",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_جلب_يماج_دونلود_ورل": "dingtalk_stream.chatbot.ChatbotHandler.get_image_download_url",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_حدّث_كارد": "dingtalk_stream.chatbot.ChatbotHandler.update_card",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_ربا_بلوجين_كارد": "dingtalk_stream.chatbot.ChatbotHandler.reply_rpa_plugin_card",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_كاراوسيل_كارد": "dingtalk_stream.chatbot.ChatbotHandler.reply_carousel_card",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_كارد": "dingtalk_stream.chatbot.ChatbotHandler.reply_card",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_ماركدون": "dingtalk_stream.chatbot.ChatbotHandler.reply_markdown",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_ماركدون_بوتون": "dingtalk_stream.chatbot.ChatbotHandler.reply_markdown_button",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_ماركدون_كارد": "dingtalk_stream.chatbot.ChatbotHandler.reply_markdown_card",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_نص": "dingtalk_stream.chatbot.ChatbotHandler.reply_text",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ريبلي_ي_ماركدون_بوتون": "dingtalk_stream.chatbot.ChatbotHandler.reply_ai_markdown_button",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ضبط_وف_دوتي_برومبت": "dingtalk_stream.chatbot.ChatbotHandler.set_off_duty_prompt",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_ي_ماركدون_كارد_بدء": "dingtalk_stream.chatbot.ChatbotHandler.ai_markdown_card_start",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_يكستراكت_نص_فروم_ينكومينج_ميساج": "dingtalk_stream.chatbot.ChatbotHandler.extract_text_from_incoming_message",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_هاندلير_يكستراكت_يماج_فروم_ينكومينج_ميساج": "dingtalk_stream.chatbot.ChatbotHandler.extract_image_from_incoming_message",
    "دينجتالك_تدفق_تشاتبوت_ريبلي_سبيسيفيد_جمّع_تشات": "dingtalk_stream.chatbot.reply_specified_group_chat",
    "دينجتالك_تدفق_تشاتبوت_ريبلي_سبيسيفيد_سينجل_تشات": "dingtalk_stream.chatbot.reply_specified_single_chat",
    "دينجتالك_تدفق_تشاتبوت_ريتش_نص_كونتينت": "dingtalk_stream.chatbot.RichTextContent",
    "دينجتالك_تدفق_تشاتبوت_ريتش_نص_كونتينت_إلى_قاموس": "dingtalk_stream.chatbot.RichTextContent.to_dict",
    "دينجتالك_تدفق_تشاتبوت_ريتش_نص_كونتينت_فروم_قاموس": "dingtalk_stream.chatbot.RichTextContent.from_dict",
    "دينجتالك_تدفق_تشاتبوت_عند_وسير": "dingtalk_stream.chatbot.AtUser",
    "دينجتالك_تدفق_تشاتبوت_عند_وسير_إلى_قاموس": "dingtalk_stream.chatbot.AtUser.to_dict",
    "دينجتالك_تدفق_تشاتبوت_عند_وسير_فروم_قاموس": "dingtalk_stream.chatbot.AtUser.from_dict",
    "دينجتالك_تدفق_تشاتبوت_كونفيرساتيون_ميساج": "dingtalk_stream.chatbot.ConversationMessage",
    "دينجتالك_تدفق_تشاتبوت_كونفيرساتيون_ميساج_إلى_قاموس": "dingtalk_stream.chatbot.ConversationMessage.to_dict",
    "دينجتالك_تدفق_تشاتبوت_كونفيرساتيون_ميساج_اقرأ_حسب_مي": "dingtalk_stream.chatbot.ConversationMessage.read_by_me",
    "دينجتالك_تدفق_تشاتبوت_نص_كونتينت": "dingtalk_stream.chatbot.TextContent",
    "دينجتالك_تدفق_تشاتبوت_نص_كونتينت_إلى_قاموس": "dingtalk_stream.chatbot.TextContent.to_dict",
    "دينجتالك_تدفق_تشاتبوت_نص_كونتينت_فروم_قاموس": "dingtalk_stream.chatbot.TextContent.from_dict",
    "دينجتالك_تدفق_تشاتبوت_هوستينج_كونتيكست": "dingtalk_stream.chatbot.HostingContext",
    "دينجتالك_تدفق_تشاتبوت_هوستينج_كونتيكست_إلى_قاموس": "dingtalk_stream.chatbot.HostingContext.to_dict",
    "دينجتالك_تدفق_تشاتبوت_يماج_كونتينت": "dingtalk_stream.chatbot.ImageContent",
    "دينجتالك_تدفق_تشاتبوت_يماج_كونتينت_إلى_قاموس": "dingtalk_stream.chatbot.ImageContent.to_dict",
    "دينجتالك_تدفق_تشاتبوت_يماج_كونتينت_فروم_قاموس": "dingtalk_stream.chatbot.ImageContent.from_dict",
    "دينجتالك_تدفق_جراف_جراف_ريسبونس": "dingtalk_stream.graph.GraphResponse",
    "دينجتالك_تدفق_جراف_جراف_ريسبونس_إلى_قاموس": "dingtalk_stream.graph.GraphResponse.to_dict",
    "دينجتالك_تدفق_جراف_جراف_ريسبونس_فروم_قاموس": "dingtalk_stream.graph.GraphResponse.from_dict",
    "دينجتالك_تدفق_جراف_جراف_ريكويست": "dingtalk_stream.graph.GraphRequest",
    "دينجتالك_تدفق_جراف_جراف_ريكويست_إلى_قاموس": "dingtalk_stream.graph.GraphRequest.to_dict",
    "دينجتالك_تدفق_جراف_جراف_ريكويست_فروم_قاموس": "dingtalk_stream.graph.GraphRequest.from_dict",
    "دينجتالك_تدفق_جراف_جراف_ميساج": "dingtalk_stream.graph.GraphMessage",
    "دينجتالك_تدفق_جراف_جراف_هاندلير": "dingtalk_stream.graph.GraphHandler",
    "دينجتالك_تدفق_جراف_جراف_هاندلير_جلب_سوكسيس_ريسبونس": "dingtalk_stream.graph.GraphHandler.get_success_response",
    "دينجتالك_تدفق_جراف_جراف_هاندلير_ريبلي_ماركدون": "dingtalk_stream.graph.GraphHandler.reply_markdown",
    "دينجتالك_تدفق_جراف_ريكويست_سطر": "dingtalk_stream.graph.RequestLine",
    "دينجتالك_تدفق_جراف_ريكويست_سطر_إلى_قاموس": "dingtalk_stream.graph.RequestLine.to_dict",
    "دينجتالك_تدفق_جراف_ريكويست_سطر_فروم_قاموس": "dingtalk_stream.graph.RequestLine.from_dict",
    "دينجتالك_تدفق_جراف_ستاتوس_سطر": "dingtalk_stream.graph.StatusLine",
    "دينجتالك_تدفق_جراف_ستاتوس_سطر_إلى_قاموس": "dingtalk_stream.graph.StatusLine.to_dict",
    "دينجتالك_تدفق_جراف_ستاتوس_سطر_فروم_قاموس": "dingtalk_stream.graph.StatusLine.from_dict",
    "دينجتالك_تدفق_سجل_سيتوب_افتراضي_لوجير": "dingtalk_stream.log.setup_default_logger",
    "دينجتالك_تدفق_فراميس_اك_ميساج": "dingtalk_stream.frames.AckMessage",
    "دينجتالك_تدفق_فراميس_اك_ميساج_إلى_قاموس": "dingtalk_stream.frames.AckMessage.to_dict",
    "دينجتالك_تدفق_فراميس_رد_نداء_ميساج": "dingtalk_stream.frames.CallbackMessage",
    "دينجتالك_تدفق_فراميس_رد_نداء_ميساج_فروم_قاموس": "dingtalk_stream.frames.CallbackMessage.from_dict",
    "دينجتالك_تدفق_فراميس_سيستيم_ميساج": "dingtalk_stream.frames.SystemMessage",
    "دينجتالك_تدفق_فراميس_سيستيم_ميساج_فروم_قاموس": "dingtalk_stream.frames.SystemMessage.from_dict",
    "دينجتالك_تدفق_فراميس_هيديرس": "dingtalk_stream.frames.Headers",
    "دينجتالك_تدفق_فراميس_هيديرس_إلى_قاموس": "dingtalk_stream.frames.Headers.to_dict",
    "دينجتالك_تدفق_فراميس_هيديرس_فروم_قاموس": "dingtalk_stream.frames.Headers.from_dict",
    "دينجتالك_تدفق_فراميس_يفينت_ميساج": "dingtalk_stream.frames.EventMessage",
    "دينجتالك_تدفق_فراميس_يفينت_ميساج_فروم_قاموس": "dingtalk_stream.frames.EventMessage.from_dict",
    "دينجتالك_تدفق_كارد_رد_نداء_كارد_رد_نداء_ميساج": "dingtalk_stream.card_callback.CardCallbackMessage",
    "دينجتالك_تدفق_كارد_رد_نداء_كارد_رد_نداء_ميساج_إلى_قاموس": "dingtalk_stream.card_callback.CardCallbackMessage.to_dict",
    "دينجتالك_تدفق_كارد_رد_نداء_كارد_رد_نداء_ميساج_فروم_قاموس": "dingtalk_stream.card_callback.CardCallbackMessage.from_dict",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير": "dingtalk_stream.card_replier.AICardReplier",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_اسينك_بدء": "dingtalk_stream.card_replier.AICardReplier.async_start",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_اسينك_ستريمينج": "dingtalk_stream.card_replier.AICardReplier.async_streaming",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_اسينك_فيل": "dingtalk_stream.card_replier.AICardReplier.async_fail",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_اسينك_فينيش": "dingtalk_stream.card_replier.AICardReplier.async_finish",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_بدء": "dingtalk_stream.card_replier.AICardReplier.start",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_ستريمينج": "dingtalk_stream.card_replier.AICardReplier.streaming",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_فيل": "dingtalk_stream.card_replier.AICardReplier.fail",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ريبلير_فينيش": "dingtalk_stream.card_replier.AICardReplier.finish",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ستاتوس": "dingtalk_stream.card_replier.AICardStatus",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير": "dingtalk_stream.card_replier.CardReplier",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_إنشاء_اند_ديليفير_كارد": "dingtalk_stream.card_replier.CardReplier.create_and_deliver_card",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_إنشاء_اند_سيند_كارد": "dingtalk_stream.card_replier.CardReplier.create_and_send_card",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_اسينك_إنشاء_اند_ديليفير_كارد": "dingtalk_stream.card_replier.CardReplier.async_create_and_deliver_card",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_اسينك_إنشاء_اند_سيند_كارد": "dingtalk_stream.card_replier.CardReplier.async_create_and_send_card",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_اسينك_بوت_كارد_بيانات": "dingtalk_stream.card_replier.CardReplier.async_put_card_data",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_بوت_كارد_بيانات": "dingtalk_stream.card_replier.CardReplier.put_card_data",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_جلب_ريكويست_هيدير": "dingtalk_stream.card_replier.CardReplier.get_request_header",
    "دينجتالك_تدفق_كارد_ريبلير_كارد_ريبلير_جين_كارد_يد": "dingtalk_stream.card_replier.CardReplier.gen_card_id",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك": "dingtalk_stream.card_instance.AIMarkdownCardInstance",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_جلب_كارد_بيانات": "dingtalk_stream.card_instance.AIMarkdownCardInstance.get_card_data",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_حدّث": "dingtalk_stream.card_instance.AIMarkdownCardInstance.update",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_ضبط_تيتل_اند_لوجو": "dingtalk_stream.card_instance.AIMarkdownCardInstance.set_title_and_logo",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_ضبط_وردير": "dingtalk_stream.card_instance.AIMarkdownCardInstance.set_order",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_ي_بدء": "dingtalk_stream.card_instance.AIMarkdownCardInstance.ai_start",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_ي_ستريمينج": "dingtalk_stream.card_instance.AIMarkdownCardInstance.ai_streaming",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_ي_فيل": "dingtalk_stream.card_instance.AIMarkdownCardInstance.ai_fail",
    "دينجتالك_تدفق_كارد_ينستانك_AI_ماركدون_كارد_ينستانك_ي_فينيش": "dingtalk_stream.card_instance.AIMarkdownCardInstance.ai_finish",
    "دينجتالك_تدفق_كارد_ينستانك_RPA_بلوجين_كارد_ينستانك": "dingtalk_stream.card_instance.RPAPluginCardInstance",
    "دينجتالك_تدفق_كارد_ينستانك_RPA_بلوجين_كارد_ينستانك_ريبلي": "dingtalk_stream.card_instance.RPAPluginCardInstance.reply",
    "دينجتالك_تدفق_كارد_ينستانك_RPA_بلوجين_كارد_ينستانك_ضبط_جول": "dingtalk_stream.card_instance.RPAPluginCardInstance.set_goal",
    "دينجتالك_تدفق_كارد_ينستانك_RPA_بلوجين_كارد_ينستانك_ضبط_كورب_يد": "dingtalk_stream.card_instance.RPAPluginCardInstance.set_corp_id",
    "دينجتالك_تدفق_كارد_ينستانك_كاراوسيل_كارد_ينستانك": "dingtalk_stream.card_instance.CarouselCardInstance",
    "دينجتالك_تدفق_كارد_ينستانك_كاراوسيل_كارد_ينستانك_ريبلي": "dingtalk_stream.card_instance.CarouselCardInstance.reply",
    "دينجتالك_تدفق_كارد_ينستانك_كاراوسيل_كارد_ينستانك_ضبط_تيتل_اند_لوجو": "dingtalk_stream.card_instance.CarouselCardInstance.set_title_and_logo",
    "دينجتالك_تدفق_كارد_ينستانك_كاراوسيل_كارد_ينستانك_ي_بدء": "dingtalk_stream.card_instance.CarouselCardInstance.ai_start",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_بوتون_كارد_ينستانك": "dingtalk_stream.card_instance.MarkdownButtonCardInstance",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_بوتون_كارد_ينستانك_حدّث": "dingtalk_stream.card_instance.MarkdownButtonCardInstance.update",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_بوتون_كارد_ينستانك_ريبلي": "dingtalk_stream.card_instance.MarkdownButtonCardInstance.reply",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_بوتون_كارد_ينستانك_ضبط_تيتل_اند_لوجو": "dingtalk_stream.card_instance.MarkdownButtonCardInstance.set_title_and_logo",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_كارد_ينستانك": "dingtalk_stream.card_instance.MarkdownCardInstance",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_كارد_ينستانك_حدّث": "dingtalk_stream.card_instance.MarkdownCardInstance.update",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_كارد_ينستانك_ريبلي": "dingtalk_stream.card_instance.MarkdownCardInstance.reply",
    "دينجتالك_تدفق_كارد_ينستانك_ماركدون_كارد_ينستانك_ضبط_تيتل_اند_لوجو": "dingtalk_stream.card_instance.MarkdownCardInstance.set_title_and_logo",
    "دينجتالك_تدفق_كريدينتيال_كريدينتيال": "dingtalk_stream.credential.Credential",
    "دينجتالك_تدفق_هاندليرس_رد_نداء_هاندلير": "dingtalk_stream.handlers.CallbackHandler",
    "دينجتالك_تدفق_هاندليرس_رد_نداء_هاندلير_بر_بدء": "dingtalk_stream.handlers.CallbackHandler.pre_start",
    "دينجتالك_تدفق_هاندليرس_رد_نداء_هاندلير_بروسيس": "dingtalk_stream.handlers.CallbackHandler.process",
    "دينجتالك_تدفق_هاندليرس_رد_نداء_هاندلير_راو_بروسيس": "dingtalk_stream.handlers.CallbackHandler.raw_process",
    "دينجتالك_تدفق_هاندليرس_سيستيم_هاندلير": "dingtalk_stream.handlers.SystemHandler",
    "دينجتالك_تدفق_هاندليرس_سيستيم_هاندلير_بر_بدء": "dingtalk_stream.handlers.SystemHandler.pre_start",
    "دينجتالك_تدفق_هاندليرس_سيستيم_هاندلير_بروسيس": "dingtalk_stream.handlers.SystemHandler.process",
    "دينجتالك_تدفق_هاندليرس_سيستيم_هاندلير_راو_بروسيس": "dingtalk_stream.handlers.SystemHandler.raw_process",
    "دينجتالك_تدفق_هاندليرس_يفينت_هاندلير": "dingtalk_stream.handlers.EventHandler",
    "دينجتالك_تدفق_هاندليرس_يفينت_هاندلير_بر_بدء": "dingtalk_stream.handlers.EventHandler.pre_start",
    "دينجتالك_تدفق_هاندليرس_يفينت_هاندلير_بروسيس": "dingtalk_stream.handlers.EventHandler.process",
    "دينجتالك_تدفق_هاندليرس_يفينت_هاندلير_راو_بروسيس": "dingtalk_stream.handlers.EventHandler.raw_process",
    "دينجتالك_تدفق_وتيلس_هتب_بوست_جسون": "dingtalk_stream.utils.http_post_json",
    "دينجتالك_تدفق_ينتيراكتيف_كارد_جينيرات_مولتي_نص_سطر_كارد_بيانات": "dingtalk_stream.interactive_card.generate_multi_text_line_card_data",
    "دينجتالك_تدفق_ينتيراكتيف_كارد_جينيرات_مولتي_نص_يماج_كارد_بيانات": "dingtalk_stream.interactive_card.generate_multi_text_image_card_data",
}

DINGTALK_STREAM_CONSTS = {
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_OPEN_كونيكتيون_API": "dingtalk_stream.stream.DingTalkStreamClient.OPEN_CONNECTION_API",
    "دينجتالك_تدفق_تدفق_دينج_تالك_تدفق_كلينت_TAG_ديسكونيكت": "dingtalk_stream.stream.DingTalkStreamClient.TAG_DISCONNECT",
    "دينجتالك_تدفق_تدفق_دينجتالك_وبينابي_يندبوينت": "dingtalk_stream.stream.DINGTALK_OPENAPI_ENDPOINT",
    "دينجتالك_تدفق_تدفق_فيرسيون_نص": "dingtalk_stream.stream.VERSION_STRING",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_ميساج_TOPIC": "dingtalk_stream.chatbot.ChatbotMessage.TOPIC",
    "دينجتالك_تدفق_تشاتبوت_تشاتبوت_ميساج_ديليجات_TOPIC": "dingtalk_stream.chatbot.ChatbotMessage.DELEGATE_TOPIC",
    "دينجتالك_تدفق_تشاتبوت_دينجتالك_وبينابي_يندبوينت": "dingtalk_stream.chatbot.DINGTALK_OPENAPI_ENDPOINT",
    "دينجتالك_تدفق_جراف_جراف_ميساج_TOPIC": "dingtalk_stream.graph.GraphMessage.TOPIC",
    "دينجتالك_تدفق_جراف_جراف_هاندلير_ماركدون_تيمبلات_ID": "dingtalk_stream.graph.GraphHandler.MARKDOWN_TEMPLATE_ID",
    "دينجتالك_تدفق_فراميس_اك_ميساج_ستاتوس_BAD_ريكويست": "dingtalk_stream.frames.AckMessage.STATUS_BAD_REQUEST",
    "دينجتالك_تدفق_فراميس_اك_ميساج_ستاتوس_NOT_يمبليمينت": "dingtalk_stream.frames.AckMessage.STATUS_NOT_IMPLEMENT",
    "دينجتالك_تدفق_فراميس_اك_ميساج_ستاتوس_OK": "dingtalk_stream.frames.AckMessage.STATUS_OK",
    "دينجتالك_تدفق_فراميس_اك_ميساج_ستاتوس_سيستيم_استثناء": "dingtalk_stream.frames.AckMessage.STATUS_SYSTEM_EXCEPTION",
    "دينجتالك_تدفق_فراميس_رد_نداء_ميساج_TYPE": "dingtalk_stream.frames.CallbackMessage.TYPE",
    "دينجتالك_تدفق_فراميس_سيستيم_ميساج_TOPIC_ديسكونيكت": "dingtalk_stream.frames.SystemMessage.TOPIC_DISCONNECT",
    "دينجتالك_تدفق_فراميس_سيستيم_ميساج_TYPE": "dingtalk_stream.frames.SystemMessage.TYPE",
    "دينجتالك_تدفق_فراميس_هيديرس_كونتينت_TYPE_ابليكاتيون_JSON": "dingtalk_stream.frames.Headers.CONTENT_TYPE_APPLICATION_JSON",
    "دينجتالك_تدفق_فراميس_يفينت_ميساج_TYPE": "dingtalk_stream.frames.EventMessage.TYPE",
    "دينجتالك_تدفق_فيرسيون_فيرسيون_نص": "dingtalk_stream.version.VERSION_STRING",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ستاتوس_بروسيسينج": "dingtalk_stream.card_replier.AICardStatus.PROCESSING",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ستاتوس_فيليد": "dingtalk_stream.card_replier.AICardStatus.FAILED",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ستاتوس_فينيشيد": "dingtalk_stream.card_replier.AICardStatus.FINISHED",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ستاتوس_يكسيكوتينج": "dingtalk_stream.card_replier.AICardStatus.EXECUTING",
    "دينجتالك_تدفق_كارد_ريبلير_AI_كارد_ستاتوس_ينبوتينج": "dingtalk_stream.card_replier.AICardStatus.INPUTING",
    "دينجتالك_تدفق_كارد_ريبلير_TYPE_تشيكينج": "dingtalk_stream.card_replier.TYPE_CHECKING",
    "دينجتالك_تدفق_كارد_ريبلير_دينجتالك_وبينابي_يندبوينت": "dingtalk_stream.card_replier.DINGTALK_OPENAPI_ENDPOINT",
    "دينجتالك_تدفق_هاندليرس_TYPE_تشيكينج": "dingtalk_stream.handlers.TYPE_CHECKING",
    "دينجتالك_تدفق_هاندليرس_رد_نداء_هاندلير_TOPIC_CARD_رد_نداء": "dingtalk_stream.handlers.CallbackHandler.TOPIC_CARD_CALLBACK",
    "دينجتالك_تدفق_وتيلس_دينجتالك_وبينابي_يندبوينت": "dingtalk_stream.utils.DINGTALK_OPENAPI_ENDPOINT",
}

IMPORT_MODULES = ['dingtalk_stream', 'dingtalk_stream.card_callback', 'dingtalk_stream.card_instance', 'dingtalk_stream.card_replier', 'dingtalk_stream.chatbot', 'dingtalk_stream.credential', 'dingtalk_stream.frames', 'dingtalk_stream.graph', 'dingtalk_stream.handlers', 'dingtalk_stream.interactive_card', 'dingtalk_stream.log', 'dingtalk_stream.stream', 'dingtalk_stream.utils', 'dingtalk_stream.version']
IMPORT_CHECK = r"(?<![\w.])(?:dingtalk_stream)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DINGTALK_STREAM_HELP = [
    "# dingtalk_stream - مكتبة dingtalk_stream للغة APL",
]

_DINGTALK_STREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dingtalk_stream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DINGTALK_STREAM_CONSTS:
        return DINGTALK_STREAM_CONSTS[word]
    if word in DINGTALK_STREAM_FUNCS:
        return DINGTALK_STREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DINGTALK_STREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DINGTALK_STREAM_TOKEN.sub(_dingtalk_stream_replace, text)
