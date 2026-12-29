Last updated: 2026-12-06

# مكتبة generic_connection_pool للغة APL

مكتبة generic_connection_pool للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `generic_connection_pool`.

## التثبيت

```
عمار مكتبة تحميل generic_connection_pool
```

أو من داخل مشروعك:

```apl
استورد generic_connection_pool
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `generic_connection_pool`، فلازم تكون متسطبة:

```
pip install generic-connection-pool
```

## الكلمات اللي بتضيفها

**155 عنصراً عربياً** (الدوال: 153، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير` | `generic_connection_pool.asyncio.pool.BaseConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.asyncio.pool.BaseConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_تشيك_اليفينيس` | `generic_connection_pool.asyncio.pool.BaseConnectionManager.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.asyncio.pool.BaseConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_عند_اكوير` | `generic_connection_pool.asyncio.pool.BaseConnectionManager.on_acquire` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_عند_ريليس` | `generic_connection_pool.asyncio.pool.BaseConnectionManager.on_release` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_عند_كونيكتيون_ديد` | `generic_connection_pool.asyncio.pool.BaseConnectionManager.on_connection_dead` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير` | `generic_connection_pool.asyncio.pool.PoolManager` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_اكويريد` | `generic_connection_pool.asyncio.pool.PoolManager.acquired` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_انتظار_فور` | `generic_connection_pool.asyncio.pool.PoolManager.wait_for` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_تري_احذف` | `generic_connection_pool.asyncio.pool.PoolManager.try_delete` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_جلب_حجم` | `generic_connection_pool.asyncio.pool.PoolManager.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_يندبوينتس` | `generic_connection_pool.asyncio.pool.PoolManager.endpoints` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول` | `generic_connection_pool.asyncio.pool.ConnectionPool` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_أغلق` | `generic_connection_pool.asyncio.pool.ConnectionPool.close` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_اكوير` | `generic_connection_pool.asyncio.pool.ConnectionPool.acquire` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_جلب_يندبوينت_بول_حجم` | `generic_connection_pool.asyncio.pool.ConnectionPool.get_endpoint_pool_size` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_ريليس` | `generic_connection_pool.asyncio.pool.ConnectionPool.release` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_كونيكتيون` | `generic_connection_pool.asyncio.pool.ConnectionPool.connection` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي` | `generic_connection_pool.asyncio.pool.EventQueue` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_أدرج` | `generic_connection_pool.asyncio.pool.EventQueue.insert` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_إيقاف` | `generic_connection_pool.asyncio.pool.EventQueue.stop` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_احذف` | `generic_connection_pool.asyncio.pool.EventQueue.remove` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_امسح` | `generic_connection_pool.asyncio.pool.EventQueue.clear` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_انتظار` | `generic_connection_pool.asyncio.pool.EventQueue.wait` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_توب` | `generic_connection_pool.asyncio.pool.EventQueue.top` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_جلب_حجم` | `generic_connection_pool.asyncio.pool.EventQueue.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول` | `generic_connection_pool.asyncio.pool.EndpointPool` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اتاتش` | `generic_connection_pool.asyncio.pool.EndpointPool.attach` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اتاتش_اند_ونريسيرف` | `generic_connection_pool.asyncio.pool.EndpointPool.attach_and_unreserve` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اكوير` | `generic_connection_pool.asyncio.pool.EndpointPool.acquire` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اكوير_اند_ديتاتش` | `generic_connection_pool.asyncio.pool.EndpointPool.acquire_and_detach` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_تري_اكوير_ور_ريسيرف` | `generic_connection_pool.asyncio.pool.EndpointPool.try_acquire_or_reserve` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_جلب_حجم` | `generic_connection_pool.asyncio.pool.EndpointPool.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_حجم` | `generic_connection_pool.asyncio.pool.EndpointPool.size` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ديتاتش` | `generic_connection_pool.asyncio.pool.EndpointPool.detach` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ريسيرف` | `generic_connection_pool.asyncio.pool.EndpointPool.reserve` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ريليس` | `generic_connection_pool.asyncio.pool.EndpointPool.release` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_هل_وفيرفلويد` | `generic_connection_pool.asyncio.pool.EndpointPool.is_overflowed` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ونريسيرف` | `generic_connection_pool.asyncio.pool.EndpointPool.unreserve` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_يملك_افيلابل_سلوت` | `generic_connection_pool.asyncio.pool.EndpointPool.has_available_slot` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_لوكس_جلب_يدينت` | `generic_connection_pool.asyncio.locks.get_ident` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل` | `generic_connection_pool.asyncio.locks.SharedLock` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل_اكوير` | `generic_connection_pool.asyncio.locks.SharedLock.acquire` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل_اكويريد` | `generic_connection_pool.asyncio.locks.SharedLock.acquired` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل_ريليس` | `generic_connection_pool.asyncio.locks.SharedLock.release` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_وتيلس_جوارد` | `generic_connection_pool.asyncio.utils.guard` | دالة |
| `جينيريك_كونيكتيون_بول_اسينسيو_وتيلس_جوارديد` | `generic_connection_pool.asyncio.utils.guarded` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير` | `generic_connection_pool.threading.pool.BaseConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.threading.pool.BaseConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_تشيك_اليفينيس` | `generic_connection_pool.threading.pool.BaseConnectionManager.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.threading.pool.BaseConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_عند_اكوير` | `generic_connection_pool.threading.pool.BaseConnectionManager.on_acquire` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_عند_ريليس` | `generic_connection_pool.threading.pool.BaseConnectionManager.on_release` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_عند_كونيكتيون_ديد` | `generic_connection_pool.threading.pool.BaseConnectionManager.on_connection_dead` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير` | `generic_connection_pool.threading.pool.PoolManager` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_اكويريد` | `generic_connection_pool.threading.pool.PoolManager.acquired` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_انتظار_فور` | `generic_connection_pool.threading.pool.PoolManager.wait_for` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_تري_احذف` | `generic_connection_pool.threading.pool.PoolManager.try_delete` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_جلب_حجم` | `generic_connection_pool.threading.pool.PoolManager.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_يندبوينتس` | `generic_connection_pool.threading.pool.PoolManager.endpoints` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول` | `generic_connection_pool.threading.pool.ConnectionPool` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_أغلق` | `generic_connection_pool.threading.pool.ConnectionPool.close` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_اكوير` | `generic_connection_pool.threading.pool.ConnectionPool.acquire` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_جلب_حجم` | `generic_connection_pool.threading.pool.ConnectionPool.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_جلب_يندبوينت_بول_حجم` | `generic_connection_pool.threading.pool.ConnectionPool.get_endpoint_pool_size` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_ريليس` | `generic_connection_pool.threading.pool.ConnectionPool.release` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_كونيكتيون` | `generic_connection_pool.threading.pool.ConnectionPool.connection` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي` | `generic_connection_pool.threading.pool.EventQueue` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_أدرج` | `generic_connection_pool.threading.pool.EventQueue.insert` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_إيقاف` | `generic_connection_pool.threading.pool.EventQueue.stop` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_احذف` | `generic_connection_pool.threading.pool.EventQueue.remove` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_امسح` | `generic_connection_pool.threading.pool.EventQueue.clear` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_انتظار` | `generic_connection_pool.threading.pool.EventQueue.wait` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_توب` | `generic_connection_pool.threading.pool.EventQueue.top` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_جلب_حجم` | `generic_connection_pool.threading.pool.EventQueue.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول` | `generic_connection_pool.threading.pool.EndpointPool` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اتاتش` | `generic_connection_pool.threading.pool.EndpointPool.attach` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اتاتش_اند_ونريسيرف` | `generic_connection_pool.threading.pool.EndpointPool.attach_and_unreserve` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اكوير` | `generic_connection_pool.threading.pool.EndpointPool.acquire` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اكوير_اند_ديتاتش` | `generic_connection_pool.threading.pool.EndpointPool.acquire_and_detach` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_تري_اكوير_ور_ريسيرف` | `generic_connection_pool.threading.pool.EndpointPool.try_acquire_or_reserve` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_جلب_حجم` | `generic_connection_pool.threading.pool.EndpointPool.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_حجم` | `generic_connection_pool.threading.pool.EndpointPool.size` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ديتاتش` | `generic_connection_pool.threading.pool.EndpointPool.detach` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ريسيرف` | `generic_connection_pool.threading.pool.EndpointPool.reserve` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ريليس` | `generic_connection_pool.threading.pool.EndpointPool.release` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_هل_وفيرفلويد` | `generic_connection_pool.threading.pool.EndpointPool.is_overflowed` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ونريسيرف` | `generic_connection_pool.threading.pool.EndpointPool.unreserve` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_يملك_افيلابل_سلوت` | `generic_connection_pool.threading.pool.EndpointPool.has_available_slot` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل` | `generic_connection_pool.threading.locks.SharedLock` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل_اكوير` | `generic_connection_pool.threading.locks.SharedLock.acquire` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل_اكويريد` | `generic_connection_pool.threading.locks.SharedLock.acquired` | دالة |
| `جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل_ريليس` | `generic_connection_pool.threading.locks.SharedLock.release` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق` | `generic_connection_pool.rankmap.RankMap` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_أدرج` | `generic_connection_pool.rankmap.RankMap.insert` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_أدرج_ور_ريبلاك` | `generic_connection_pool.rankmap.RankMap.insert_or_replace` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_احذف` | `generic_connection_pool.rankmap.RankMap.remove` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_التالي` | `generic_connection_pool.rankmap.RankMap.next` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_امسح` | `generic_connection_pool.rankmap.RankMap.clear` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_توب` | `generic_connection_pool.rankmap.RankMap.top` | دالة |
| `جينيريك_كونيكتيون_بول_رانكماب_كومبارابل_P` | `generic_connection_pool.rankmap.ComparableP` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_أساس_كونيكتيون_بول` | `generic_connection_pool.common.BaseConnectionPool` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_أساس_كونيكتيون_بول_جلب_حجم` | `generic_connection_pool.common.BaseConnectionPool.get_size` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_أساس_يفينت_كويوي` | `generic_connection_pool.common.BaseEventQueue` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_أساس_يندبوينت_بول` | `generic_connection_pool.common.BaseEndpointPool` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_تيمير` | `generic_connection_pool.common.Timer` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_كونيكتيون_معلومات` | `generic_connection_pool.common.ConnectionInfo` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_يفينت` | `generic_connection_pool.common.Event` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_يفينت_نوع` | `generic_connection_pool.common.EventType` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.psycopg2.DbConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.psycopg2.DbConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_تشيك_اليفينيس` | `generic_connection_pool.contrib.psycopg2.DbConnectionManager.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.psycopg2.DbConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_عند_اكوير` | `generic_connection_pool.contrib.psycopg2.DbConnectionManager.on_acquire` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_عند_ريليس` | `generic_connection_pool.contrib.psycopg2.DbConnectionManager.on_release` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تدفق_اليفينيس_تشيكينج_ميكسين` | `generic_connection_pool.contrib.socket_async.StreamAlivenessCheckingMixin` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تدفق_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس` | `generic_connection_pool.contrib.socket_async.StreamAlivenessCheckingMixin.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_تدفق_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.socket_async.TcpStreamConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_تدفق_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.socket_async.TcpStreamConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_تدفق_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.socket_async.TcpStreamConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_سوكيت_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.socket_async.TcpSocketConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_سوكيت_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.socket_async.TcpSocketConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_سوكيت_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.socket_async.TcpSocketConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_سوكيت_اليفينيس_تشيكينج_ميكسين` | `generic_connection_pool.contrib.socket_async.SocketAlivenessCheckingMixin` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_سوكيت_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس` | `generic_connection_pool.contrib.socket_async.SocketAlivenessCheckingMixin.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_تكب_سوكيت_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.socket.TcpSocketConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_تكب_سوكيت_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.socket.TcpSocketConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_تكب_سوكيت_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.socket.TcpSocketConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_اليفينيس_تشيكينج_ميكسين` | `generic_connection_pool.contrib.socket.SslSocketAlivenessCheckingMixin` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس` | `generic_connection_pool.contrib.socket.SslSocketAlivenessCheckingMixin.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.socket.SslSocketConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.socket.SslSocketConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.socket.SslSocketConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_اليفينيس_تشيكينج_ميكسين` | `generic_connection_pool.contrib.socket.SocketAlivenessCheckingMixin` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس` | `generic_connection_pool.contrib.socket.SocketAlivenessCheckingMixin.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_مهلة` | `generic_connection_pool.contrib.socket.socket_timeout` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_نونبلوكينج` | `generic_connection_pool.contrib.socket.socket_nonblocking` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_تدفق_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.unix_async.UnixSocketStreamConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_تدفق_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.unix_async.UnixSocketStreamConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_تدفق_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.unix_async.UnixSocketStreamConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.unix_async.UnixSocketConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.unix_async.UnixSocketConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.unix_async.UnixSocketConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_تشيك_سوكيت_اليفينيس_ميكسين` | `generic_connection_pool.contrib.unix.CheckSocketAlivenessMixin` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_تشيك_سوكيت_اليفينيس_ميكسين_تشيك_اليفينيس` | `generic_connection_pool.contrib.unix.CheckSocketAlivenessMixin.check_aliveness` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_ونيكس_سوكيت_كونيكتيون_ماناجير` | `generic_connection_pool.contrib.unix.UnixSocketConnectionManager` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_ونيكس_سوكيت_كونيكتيون_ماناجير_إنشاء` | `generic_connection_pool.contrib.unix.UnixSocketConnectionManager.create` | دالة |
| `جينيريك_كونيكتيون_بول_كونتريب_ونيكس_ونيكس_سوكيت_كونيكتيون_ماناجير_ديسبوس` | `generic_connection_pool.contrib.unix.UnixSocketConnectionManager.dispose` | دالة |
| `جينيريك_كونيكتيون_بول_يكسيبتيونس_أساس_خطأ` | `generic_connection_pool.exceptions.BaseError` | دالة |
| `جينيريك_كونيكتيون_بول_يكسيبتيونس_كونيكتيون_بول_كلوسيد_خطأ` | `generic_connection_pool.exceptions.ConnectionPoolClosedError` | دالة |
| `جينيريك_كونيكتيون_بول_يكسيبتيونس_كونيكتيون_بول_نوت_فاوند` | `generic_connection_pool.exceptions.ConnectionPoolNotFound` | دالة |
| `جينيريك_كونيكتيون_بول_يكسيبتيونس_كونيكتيون_بول_هل_فول` | `generic_connection_pool.exceptions.ConnectionPoolIsFull` | دالة |
| `جينيريك_كونيكتيون_بول_كومون_يفينت_نوع_ليفيتيم` | `generic_connection_pool.common.EventType.LIFETIME` | ثابت |
| `جينيريك_كونيكتيون_بول_كومون_يفينت_نوع_يدليتيم` | `generic_connection_pool.common.EventType.IDLETIME` | ثابت |
