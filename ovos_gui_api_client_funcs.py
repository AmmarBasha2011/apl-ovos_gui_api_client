"""مولّد تلقائياً — مكتبة ovos_gui_api_client لـ APL.

مكتبة ovos_gui_api_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ovos_gui_api_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OVOS_GUI_API_CLIENT_FUNCS = {
    "باي_موجة_ثالثة_GUI_ينتيرفاك": "ovos_gui_api_client.GUIInterface",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_امسح": "ovos_gui_api_client.GUIInterface.clear",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_جلب": "ovos_gui_api_client.GUIInterface.get",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_حدّث": "ovos_gui_api_client.GUIInterface.update",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_ريجيستير_هاندلير": "ovos_gui_api_client.GUIInterface.register_handler",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_ريليس": "ovos_gui_api_client.GUIInterface.release",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_سيند_يفينت": "ovos_gui_api_client.GUIInterface.send_event",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_انيماتيد_يماج": "ovos_gui_api_client.GUIInterface.show_animated_image",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_تابل": "ovos_gui_api_client.GUIInterface.show_table",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_تيمير": "ovos_gui_api_client.GUIInterface.show_timer",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_جريد": "ovos_gui_api_client.GUIInterface.show_grid",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_خطأ": "ovos_gui_api_client.GUIInterface.show_error",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_ستاتوس": "ovos_gui_api_client.GUIInterface.show_status",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_سيليكت": "ovos_gui_api_client.GUIInterface.show_select",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_طبّق": "ovos_gui_api_client.GUIInterface.show_map",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_فاك": "ovos_gui_api_client.GUIInterface.show_face",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_قائمة": "ovos_gui_api_client.GUIInterface.show_list",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_كلوك": "ovos_gui_api_client.GUIInterface.show_clock",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_كونفيرم": "ovos_gui_api_client.GUIInterface.show_confirm",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_لودينج": "ovos_gui_api_client.GUIInterface.show_loading",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_ميديا_بلير": "ovos_gui_api_client.GUIInterface.show_media_player",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_نص": "ovos_gui_api_client.GUIInterface.show_text",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_هتمل": "ovos_gui_api_client.GUIInterface.show_html",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_ورل": "ovos_gui_api_client.GUIInterface.show_url",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_ويثير": "ovos_gui_api_client.GUIInterface.show_weather",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شو_يماج": "ovos_gui_api_client.GUIInterface.show_image",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_شوتدون": "ovos_gui_api_client.GUIInterface.shutdown",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_ضبط_بوس": "ovos_gui_api_client.GUIInterface.set_bus",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_ضبط_عند_جوي_تشانجيد": "ovos_gui_api_client.GUIInterface.set_on_gui_changed",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_عناصر": "ovos_gui_api_client.GUIInterface.items",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_قيم": "ovos_gui_api_client.GUIInterface.values",
    "باي_موجة_ثالثة_GUI_ينتيرفاك_مفاتيح": "ovos_gui_api_client.GUIInterface.keys",
    "باي_موجة_ثالثة_باج_تيمبلاتيس": "ovos_gui_api_client.PageTemplates",
    "باي_موجة_ثالثة_جريد_عنصر": "ovos_gui_api_client.GridItem",
    "باي_موجة_ثالثة_جريد_عنصر_اس_قاموس": "ovos_gui_api_client.GridItem.as_dict",
    "باي_موجة_ثالثة_سيليكت_عنصر": "ovos_gui_api_client.SelectItem",
    "باي_موجة_ثالثة_سيليكت_عنصر_اس_قاموس": "ovos_gui_api_client.SelectItem.as_dict",
    "باي_موجة_ثالثة_فيل_نمط": "ovos_gui_api_client.FillMode",
    "باي_موجة_ثالثة_قائمة_عنصر": "ovos_gui_api_client.ListItem",
    "باي_موجة_ثالثة_قائمة_عنصر_اس_قاموس": "ovos_gui_api_client.ListItem.as_dict",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API": "ovos_gui_api_client.enclosure.EnclosureAPI",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_جلب_يس_بيكسيل_كولور": "ovos_gui_api_client.enclosure.EnclosureAPI.get_eyes_pixel_color",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_جلب_يس_كولور": "ovos_gui_api_client.enclosure.EnclosureAPI.get_eyes_color",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ريجيستير": "ovos_gui_api_client.enclosure.EnclosureAPI.register",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ريسيت": "ovos_gui_api_client.enclosure.EnclosureAPI.reset",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_سيستيم_بلينك": "ovos_gui_api_client.enclosure.EnclosureAPI.system_blink",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_سيستيم_ريسيت": "ovos_gui_api_client.enclosure.EnclosureAPI.system_reset",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_سيستيم_موت": "ovos_gui_api_client.enclosure.EnclosureAPI.system_mute",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_سيستيم_ونموت": "ovos_gui_api_client.enclosure.EnclosureAPI.system_unmute",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ضبط_بوس": "ovos_gui_api_client.enclosure.EnclosureAPI.set_bus",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ضبط_يد": "ovos_gui_api_client.enclosure.EnclosureAPI.set_id",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_عطّل_ماوث_يفينتس": "ovos_gui_api_client.enclosure.EnclosureAPI.deactivate_mouth_events",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_فعّل_ماوث_يفينتس": "ovos_gui_api_client.enclosure.EnclosureAPI.activate_mouth_events",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_تالك": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_talk",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_ثينك": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_think",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_ديسبلي": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_display",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_ديسبلي_بنج": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_display_png",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_ريسيت": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_reset",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_سميل": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_smile",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_فيسيم": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_viseme",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_ليستين": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_listen",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ماوث_نص": "ovos_gui_api_client.enclosure.EnclosureAPI.mouth_text",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_ويثير_ديسبلي": "ovos_gui_api_client.enclosure.EnclosureAPI.weather_display",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_بريغتنيس": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_brightness",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_بلينك": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_blink",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_تيميد_سبين": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_timed_spin",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_ريسيت": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_reset",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_سبين": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_spin",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_سيتبيكسيل": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_setpixel",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_عند": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_on",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_فولوم": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_volume",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_فيل": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_fill",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_كولور": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_color",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_لوك": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_look",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_نارو": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_narrow",
    "باي_موجة_ثالثة_ينكلوسور_ينكلوسور_API_يس_وف": "ovos_gui_api_client.enclosure.EnclosureAPI.eyes_off",
}

OVOS_GUI_API_CLIENT_CONSTS = {
    "باي_موجة_ثالثة_باج_تيمبلاتيس_CLOCK": "ovos_gui_api_client.PageTemplates.CLOCK",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_ERROR": "ovos_gui_api_client.PageTemplates.ERROR",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_FACE": "ovos_gui_api_client.PageTemplates.FACE",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_GRID": "ovos_gui_api_client.PageTemplates.GRID",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_HTML": "ovos_gui_api_client.PageTemplates.HTML",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_IDLE": "ovos_gui_api_client.PageTemplates.IDLE",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_IMAGE": "ovos_gui_api_client.PageTemplates.IMAGE",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_LIST": "ovos_gui_api_client.PageTemplates.LIST",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_MAP": "ovos_gui_api_client.PageTemplates.MAP",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_MEDIA_بلير": "ovos_gui_api_client.PageTemplates.MEDIA_PLAYER",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_TABLE": "ovos_gui_api_client.PageTemplates.TABLE",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_TEXT": "ovos_gui_api_client.PageTemplates.TEXT",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_TIMER": "ovos_gui_api_client.PageTemplates.TIMER",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_URL": "ovos_gui_api_client.PageTemplates.URL",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_انيماتيد_IMAGE": "ovos_gui_api_client.PageTemplates.ANIMATED_IMAGE",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_ستاتوس": "ovos_gui_api_client.PageTemplates.STATUS",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_سيليكت": "ovos_gui_api_client.PageTemplates.SELECT",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_كونفيرم": "ovos_gui_api_client.PageTemplates.CONFIRM",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_لودينج": "ovos_gui_api_client.PageTemplates.LOADING",
    "باي_موجة_ثالثة_باج_تيمبلاتيس_ويثير": "ovos_gui_api_client.PageTemplates.WEATHER",
    "باي_موجة_ثالثة_فيرسيون_فيرسيون_ALPHA": "ovos_gui_api_client.version.VERSION_ALPHA",
    "باي_موجة_ثالثة_فيرسيون_فيرسيون_BUILD": "ovos_gui_api_client.version.VERSION_BUILD",
    "باي_موجة_ثالثة_فيرسيون_فيرسيون_MAJOR": "ovos_gui_api_client.version.VERSION_MAJOR",
    "باي_موجة_ثالثة_فيرسيون_فيرسيون_MINOR": "ovos_gui_api_client.version.VERSION_MINOR",
    "باي_موجة_ثالثة_فيل_نمط_CROP": "ovos_gui_api_client.FillMode.CROP",
    "باي_موجة_ثالثة_فيل_نمط_FIT": "ovos_gui_api_client.FillMode.FIT",
    "باي_موجة_ثالثة_فيل_نمط_ستريتش": "ovos_gui_api_client.FillMode.STRETCH",
}

IMPORT_MODULES = ['ovos_gui_api_client', 'ovos_gui_api_client.enclosure', 'ovos_gui_api_client.version']
IMPORT_CHECK = r"(?<![\w.])(?:ovos_gui_api_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OVOS_GUI_API_CLIENT_HELP = [
    "# ovos_gui_api_client - مكتبة ovos_gui_api_client للغة APL",
]

_OVOS_GUI_API_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ovos_gui_api_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OVOS_GUI_API_CLIENT_CONSTS:
        return OVOS_GUI_API_CLIENT_CONSTS[word]
    if word in OVOS_GUI_API_CLIENT_FUNCS:
        return OVOS_GUI_API_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OVOS_GUI_API_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OVOS_GUI_API_CLIENT_TOKEN.sub(_ovos_gui_api_client_replace, text)
