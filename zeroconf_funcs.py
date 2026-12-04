"""مولّد تلقائياً — مكتبة zeroconf لـ APL.

اكتشاف الأجهزة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zeroconf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZEROCONF_FUNCS = {
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف": "zeroconf.asyncio.AsyncZeroconf",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_أضف_سيرفيك_ليستينير": "zeroconf.asyncio.AsyncZeroconf.async_add_service_listener",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_أغلق": "zeroconf.asyncio.AsyncZeroconf.async_close",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_احذف_سيرفيك_ليستينير": "zeroconf.asyncio.AsyncZeroconf.async_remove_service_listener",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_احذف_كل_سيرفيك_ليستينيرس": "zeroconf.asyncio.AsyncZeroconf.async_remove_all_service_listeners",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_جلب_سيرفيك_معلومات": "zeroconf.asyncio.AsyncZeroconf.async_get_service_info",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_حدّث_سيرفيك": "zeroconf.asyncio.AsyncZeroconf.async_update_service",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_حدّث_ينتيرفاسيس": "zeroconf.asyncio.AsyncZeroconf.async_update_interfaces",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_ريجيستير_سيرفيك": "zeroconf.asyncio.AsyncZeroconf.async_register_service",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_ونريجيستير_سيرفيك": "zeroconf.asyncio.AsyncZeroconf.async_unregister_service",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_ونريجيستير_كل_سيرفيسيس": "zeroconf.asyncio.AsyncZeroconf.async_unregister_all_services",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_سيرفيك_أنواع": "zeroconf.asyncio.AsyncZeroconfServiceTypes",
    "زيرو_كونف_اسينسيو_اسينك_زيروكونف_سيرفيك_أنواع_اسينك_جد": "zeroconf.asyncio.AsyncZeroconfServiceTypes.async_find",
    "زيرو_كونف_اسينسيو_اسينك_سيرفيك_بروسير": "zeroconf.asyncio.AsyncServiceBrowser",
    "زيرو_كونف_اسينسيو_اسينك_سيرفيك_بروسير_اسينك_كانسيل": "zeroconf.asyncio.AsyncServiceBrowser.async_cancel",
}

ZEROCONF_CONSTS = {
}

IMPORT_MODULES = ['zeroconf', 'zeroconf.asyncio']
IMPORT_CHECK = r"(?<![\w.])(?:zeroconf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZEROCONF_HELP = [
    "# zeroconf - اكتشاف الأجهزة",
]

_ZEROCONF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zeroconf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZEROCONF_CONSTS:
        return ZEROCONF_CONSTS[word]
    if word in ZEROCONF_FUNCS:
        return ZEROCONF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZEROCONF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZEROCONF_TOKEN.sub(_zeroconf_replace, text)
