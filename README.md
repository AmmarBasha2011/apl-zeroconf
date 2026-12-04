# مكتبة zeroconf للغة APL

اكتشاف الأجهزة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zeroconf`.

## التثبيت

```
عمار مكتبة تحميل zeroconf
```

أو من داخل مشروعك:

```apl
استورد zeroconf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zeroconf`، فلازم تكون متسطبة:

```
pip install zeroconf
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 15، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف` | `zeroconf.asyncio.AsyncZeroconf` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_أضف_سيرفيك_ليستينير` | `zeroconf.asyncio.AsyncZeroconf.async_add_service_listener` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_أغلق` | `zeroconf.asyncio.AsyncZeroconf.async_close` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_احذف_سيرفيك_ليستينير` | `zeroconf.asyncio.AsyncZeroconf.async_remove_service_listener` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_احذف_كل_سيرفيك_ليستينيرس` | `zeroconf.asyncio.AsyncZeroconf.async_remove_all_service_listeners` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_جلب_سيرفيك_معلومات` | `zeroconf.asyncio.AsyncZeroconf.async_get_service_info` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_حدّث_سيرفيك` | `zeroconf.asyncio.AsyncZeroconf.async_update_service` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_حدّث_ينتيرفاسيس` | `zeroconf.asyncio.AsyncZeroconf.async_update_interfaces` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_ريجيستير_سيرفيك` | `zeroconf.asyncio.AsyncZeroconf.async_register_service` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_ونريجيستير_سيرفيك` | `zeroconf.asyncio.AsyncZeroconf.async_unregister_service` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_اسينك_ونريجيستير_كل_سيرفيسيس` | `zeroconf.asyncio.AsyncZeroconf.async_unregister_all_services` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_سيرفيك_أنواع` | `zeroconf.asyncio.AsyncZeroconfServiceTypes` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_زيروكونف_سيرفيك_أنواع_اسينك_جد` | `zeroconf.asyncio.AsyncZeroconfServiceTypes.async_find` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_سيرفيك_بروسير` | `zeroconf.asyncio.AsyncServiceBrowser` | دالة |
| `زيرو_كونف_اسينسيو_اسينك_سيرفيك_بروسير_اسينك_كانسيل` | `zeroconf.asyncio.AsyncServiceBrowser.async_cancel` | دالة |
