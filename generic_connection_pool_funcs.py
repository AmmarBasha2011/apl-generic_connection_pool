"""مولّد تلقائياً — مكتبة generic_connection_pool لـ APL.

مكتبة generic_connection_pool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية generic_connection_pool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENERIC_CONNECTION_POOL_FUNCS = {
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير": "generic_connection_pool.asyncio.pool.BaseConnectionManager",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.asyncio.pool.BaseConnectionManager.create",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_تشيك_اليفينيس": "generic_connection_pool.asyncio.pool.BaseConnectionManager.check_aliveness",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.asyncio.pool.BaseConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_عند_اكوير": "generic_connection_pool.asyncio.pool.BaseConnectionManager.on_acquire",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_عند_ريليس": "generic_connection_pool.asyncio.pool.BaseConnectionManager.on_release",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_أساس_كونيكتيون_ماناجير_عند_كونيكتيون_ديد": "generic_connection_pool.asyncio.pool.BaseConnectionManager.on_connection_dead",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير": "generic_connection_pool.asyncio.pool.PoolManager",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_اكويريد": "generic_connection_pool.asyncio.pool.PoolManager.acquired",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_انتظار_فور": "generic_connection_pool.asyncio.pool.PoolManager.wait_for",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_تري_احذف": "generic_connection_pool.asyncio.pool.PoolManager.try_delete",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_جلب_حجم": "generic_connection_pool.asyncio.pool.PoolManager.get_size",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_بول_ماناجير_يندبوينتس": "generic_connection_pool.asyncio.pool.PoolManager.endpoints",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول": "generic_connection_pool.asyncio.pool.ConnectionPool",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_أغلق": "generic_connection_pool.asyncio.pool.ConnectionPool.close",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_اكوير": "generic_connection_pool.asyncio.pool.ConnectionPool.acquire",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_جلب_يندبوينت_بول_حجم": "generic_connection_pool.asyncio.pool.ConnectionPool.get_endpoint_pool_size",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_ريليس": "generic_connection_pool.asyncio.pool.ConnectionPool.release",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_كونيكتيون_بول_كونيكتيون": "generic_connection_pool.asyncio.pool.ConnectionPool.connection",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي": "generic_connection_pool.asyncio.pool.EventQueue",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_أدرج": "generic_connection_pool.asyncio.pool.EventQueue.insert",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_إيقاف": "generic_connection_pool.asyncio.pool.EventQueue.stop",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_احذف": "generic_connection_pool.asyncio.pool.EventQueue.remove",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_امسح": "generic_connection_pool.asyncio.pool.EventQueue.clear",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_انتظار": "generic_connection_pool.asyncio.pool.EventQueue.wait",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_توب": "generic_connection_pool.asyncio.pool.EventQueue.top",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يفينت_كويوي_جلب_حجم": "generic_connection_pool.asyncio.pool.EventQueue.get_size",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول": "generic_connection_pool.asyncio.pool.EndpointPool",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اتاتش": "generic_connection_pool.asyncio.pool.EndpointPool.attach",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اتاتش_اند_ونريسيرف": "generic_connection_pool.asyncio.pool.EndpointPool.attach_and_unreserve",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اكوير": "generic_connection_pool.asyncio.pool.EndpointPool.acquire",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_اكوير_اند_ديتاتش": "generic_connection_pool.asyncio.pool.EndpointPool.acquire_and_detach",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_تري_اكوير_ور_ريسيرف": "generic_connection_pool.asyncio.pool.EndpointPool.try_acquire_or_reserve",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_جلب_حجم": "generic_connection_pool.asyncio.pool.EndpointPool.get_size",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_حجم": "generic_connection_pool.asyncio.pool.EndpointPool.size",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ديتاتش": "generic_connection_pool.asyncio.pool.EndpointPool.detach",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ريسيرف": "generic_connection_pool.asyncio.pool.EndpointPool.reserve",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ريليس": "generic_connection_pool.asyncio.pool.EndpointPool.release",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_هل_وفيرفلويد": "generic_connection_pool.asyncio.pool.EndpointPool.is_overflowed",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_ونريسيرف": "generic_connection_pool.asyncio.pool.EndpointPool.unreserve",
    "جينيريك_كونيكتيون_بول_اسينسيو_بول_يندبوينت_بول_يملك_افيلابل_سلوت": "generic_connection_pool.asyncio.pool.EndpointPool.has_available_slot",
    "جينيريك_كونيكتيون_بول_اسينسيو_لوكس_جلب_يدينت": "generic_connection_pool.asyncio.locks.get_ident",
    "جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل": "generic_connection_pool.asyncio.locks.SharedLock",
    "جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل_اكوير": "generic_connection_pool.asyncio.locks.SharedLock.acquire",
    "جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل_اكويريد": "generic_connection_pool.asyncio.locks.SharedLock.acquired",
    "جينيريك_كونيكتيون_بول_اسينسيو_لوكس_شاريد_قفل_ريليس": "generic_connection_pool.asyncio.locks.SharedLock.release",
    "جينيريك_كونيكتيون_بول_اسينسيو_وتيلس_جوارد": "generic_connection_pool.asyncio.utils.guard",
    "جينيريك_كونيكتيون_بول_اسينسيو_وتيلس_جوارديد": "generic_connection_pool.asyncio.utils.guarded",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير": "generic_connection_pool.threading.pool.BaseConnectionManager",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.threading.pool.BaseConnectionManager.create",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_تشيك_اليفينيس": "generic_connection_pool.threading.pool.BaseConnectionManager.check_aliveness",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.threading.pool.BaseConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_عند_اكوير": "generic_connection_pool.threading.pool.BaseConnectionManager.on_acquire",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_عند_ريليس": "generic_connection_pool.threading.pool.BaseConnectionManager.on_release",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_أساس_كونيكتيون_ماناجير_عند_كونيكتيون_ديد": "generic_connection_pool.threading.pool.BaseConnectionManager.on_connection_dead",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير": "generic_connection_pool.threading.pool.PoolManager",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_اكويريد": "generic_connection_pool.threading.pool.PoolManager.acquired",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_انتظار_فور": "generic_connection_pool.threading.pool.PoolManager.wait_for",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_تري_احذف": "generic_connection_pool.threading.pool.PoolManager.try_delete",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_جلب_حجم": "generic_connection_pool.threading.pool.PoolManager.get_size",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_بول_ماناجير_يندبوينتس": "generic_connection_pool.threading.pool.PoolManager.endpoints",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول": "generic_connection_pool.threading.pool.ConnectionPool",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_أغلق": "generic_connection_pool.threading.pool.ConnectionPool.close",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_اكوير": "generic_connection_pool.threading.pool.ConnectionPool.acquire",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_جلب_حجم": "generic_connection_pool.threading.pool.ConnectionPool.get_size",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_جلب_يندبوينت_بول_حجم": "generic_connection_pool.threading.pool.ConnectionPool.get_endpoint_pool_size",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_ريليس": "generic_connection_pool.threading.pool.ConnectionPool.release",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_كونيكتيون_بول_كونيكتيون": "generic_connection_pool.threading.pool.ConnectionPool.connection",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي": "generic_connection_pool.threading.pool.EventQueue",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_أدرج": "generic_connection_pool.threading.pool.EventQueue.insert",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_إيقاف": "generic_connection_pool.threading.pool.EventQueue.stop",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_احذف": "generic_connection_pool.threading.pool.EventQueue.remove",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_امسح": "generic_connection_pool.threading.pool.EventQueue.clear",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_انتظار": "generic_connection_pool.threading.pool.EventQueue.wait",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_توب": "generic_connection_pool.threading.pool.EventQueue.top",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يفينت_كويوي_جلب_حجم": "generic_connection_pool.threading.pool.EventQueue.get_size",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول": "generic_connection_pool.threading.pool.EndpointPool",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اتاتش": "generic_connection_pool.threading.pool.EndpointPool.attach",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اتاتش_اند_ونريسيرف": "generic_connection_pool.threading.pool.EndpointPool.attach_and_unreserve",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اكوير": "generic_connection_pool.threading.pool.EndpointPool.acquire",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_اكوير_اند_ديتاتش": "generic_connection_pool.threading.pool.EndpointPool.acquire_and_detach",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_تري_اكوير_ور_ريسيرف": "generic_connection_pool.threading.pool.EndpointPool.try_acquire_or_reserve",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_جلب_حجم": "generic_connection_pool.threading.pool.EndpointPool.get_size",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_حجم": "generic_connection_pool.threading.pool.EndpointPool.size",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ديتاتش": "generic_connection_pool.threading.pool.EndpointPool.detach",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ريسيرف": "generic_connection_pool.threading.pool.EndpointPool.reserve",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ريليس": "generic_connection_pool.threading.pool.EndpointPool.release",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_هل_وفيرفلويد": "generic_connection_pool.threading.pool.EndpointPool.is_overflowed",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_ونريسيرف": "generic_connection_pool.threading.pool.EndpointPool.unreserve",
    "جينيريك_كونيكتيون_بول_ثريدينج_بول_يندبوينت_بول_يملك_افيلابل_سلوت": "generic_connection_pool.threading.pool.EndpointPool.has_available_slot",
    "جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل": "generic_connection_pool.threading.locks.SharedLock",
    "جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل_اكوير": "generic_connection_pool.threading.locks.SharedLock.acquire",
    "جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل_اكويريد": "generic_connection_pool.threading.locks.SharedLock.acquired",
    "جينيريك_كونيكتيون_بول_ثريدينج_لوكس_شاريد_قفل_ريليس": "generic_connection_pool.threading.locks.SharedLock.release",
    "جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق": "generic_connection_pool.rankmap.RankMap",
    "جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_أدرج": "generic_connection_pool.rankmap.RankMap.insert",
    "جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_أدرج_ور_ريبلاك": "generic_connection_pool.rankmap.RankMap.insert_or_replace",
    "جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_احذف": "generic_connection_pool.rankmap.RankMap.remove",
    "جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_التالي": "generic_connection_pool.rankmap.RankMap.next",
    "جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_امسح": "generic_connection_pool.rankmap.RankMap.clear",
    "جينيريك_كونيكتيون_بول_رانكماب_رانك_طبّق_توب": "generic_connection_pool.rankmap.RankMap.top",
    "جينيريك_كونيكتيون_بول_رانكماب_كومبارابل_P": "generic_connection_pool.rankmap.ComparableP",
    "جينيريك_كونيكتيون_بول_كومون_أساس_كونيكتيون_بول": "generic_connection_pool.common.BaseConnectionPool",
    "جينيريك_كونيكتيون_بول_كومون_أساس_كونيكتيون_بول_جلب_حجم": "generic_connection_pool.common.BaseConnectionPool.get_size",
    "جينيريك_كونيكتيون_بول_كومون_أساس_يفينت_كويوي": "generic_connection_pool.common.BaseEventQueue",
    "جينيريك_كونيكتيون_بول_كومون_أساس_يندبوينت_بول": "generic_connection_pool.common.BaseEndpointPool",
    "جينيريك_كونيكتيون_بول_كومون_تيمير": "generic_connection_pool.common.Timer",
    "جينيريك_كونيكتيون_بول_كومون_كونيكتيون_معلومات": "generic_connection_pool.common.ConnectionInfo",
    "جينيريك_كونيكتيون_بول_كومون_يفينت": "generic_connection_pool.common.Event",
    "جينيريك_كونيكتيون_بول_كومون_يفينت_نوع": "generic_connection_pool.common.EventType",
    "جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير": "generic_connection_pool.contrib.psycopg2.DbConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.psycopg2.DbConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_تشيك_اليفينيس": "generic_connection_pool.contrib.psycopg2.DbConnectionManager.check_aliveness",
    "جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.psycopg2.DbConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_عند_اكوير": "generic_connection_pool.contrib.psycopg2.DbConnectionManager.on_acquire",
    "جينيريك_كونيكتيون_بول_كونتريب_بسيكوبج_2_دب_كونيكتيون_ماناجير_عند_ريليس": "generic_connection_pool.contrib.psycopg2.DbConnectionManager.on_release",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تدفق_اليفينيس_تشيكينج_ميكسين": "generic_connection_pool.contrib.socket_async.StreamAlivenessCheckingMixin",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تدفق_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس": "generic_connection_pool.contrib.socket_async.StreamAlivenessCheckingMixin.check_aliveness",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_تدفق_كونيكتيون_ماناجير": "generic_connection_pool.contrib.socket_async.TcpStreamConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_تدفق_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.socket_async.TcpStreamConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_تدفق_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.socket_async.TcpStreamConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_سوكيت_كونيكتيون_ماناجير": "generic_connection_pool.contrib.socket_async.TcpSocketConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_سوكيت_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.socket_async.TcpSocketConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_تكب_سوكيت_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.socket_async.TcpSocketConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_سوكيت_اليفينيس_تشيكينج_ميكسين": "generic_connection_pool.contrib.socket_async.SocketAlivenessCheckingMixin",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_اسينك_سوكيت_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس": "generic_connection_pool.contrib.socket_async.SocketAlivenessCheckingMixin.check_aliveness",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_تكب_سوكيت_كونيكتيون_ماناجير": "generic_connection_pool.contrib.socket.TcpSocketConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_تكب_سوكيت_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.socket.TcpSocketConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_تكب_سوكيت_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.socket.TcpSocketConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_اليفينيس_تشيكينج_ميكسين": "generic_connection_pool.contrib.socket.SslSocketAlivenessCheckingMixin",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس": "generic_connection_pool.contrib.socket.SslSocketAlivenessCheckingMixin.check_aliveness",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_كونيكتيون_ماناجير": "generic_connection_pool.contrib.socket.SslSocketConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.socket.SslSocketConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سل_سوكيت_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.socket.SslSocketConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_اليفينيس_تشيكينج_ميكسين": "generic_connection_pool.contrib.socket.SocketAlivenessCheckingMixin",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_اليفينيس_تشيكينج_ميكسين_تشيك_اليفينيس": "generic_connection_pool.contrib.socket.SocketAlivenessCheckingMixin.check_aliveness",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_مهلة": "generic_connection_pool.contrib.socket.socket_timeout",
    "جينيريك_كونيكتيون_بول_كونتريب_سوكيت_سوكيت_نونبلوكينج": "generic_connection_pool.contrib.socket.socket_nonblocking",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_تدفق_كونيكتيون_ماناجير": "generic_connection_pool.contrib.unix_async.UnixSocketStreamConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_تدفق_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.unix_async.UnixSocketStreamConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_تدفق_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.unix_async.UnixSocketStreamConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_كونيكتيون_ماناجير": "generic_connection_pool.contrib.unix_async.UnixSocketConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.unix_async.UnixSocketConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_اسينك_ونيكس_سوكيت_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.unix_async.UnixSocketConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_تشيك_سوكيت_اليفينيس_ميكسين": "generic_connection_pool.contrib.unix.CheckSocketAlivenessMixin",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_تشيك_سوكيت_اليفينيس_ميكسين_تشيك_اليفينيس": "generic_connection_pool.contrib.unix.CheckSocketAlivenessMixin.check_aliveness",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_ونيكس_سوكيت_كونيكتيون_ماناجير": "generic_connection_pool.contrib.unix.UnixSocketConnectionManager",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_ونيكس_سوكيت_كونيكتيون_ماناجير_إنشاء": "generic_connection_pool.contrib.unix.UnixSocketConnectionManager.create",
    "جينيريك_كونيكتيون_بول_كونتريب_ونيكس_ونيكس_سوكيت_كونيكتيون_ماناجير_ديسبوس": "generic_connection_pool.contrib.unix.UnixSocketConnectionManager.dispose",
    "جينيريك_كونيكتيون_بول_يكسيبتيونس_أساس_خطأ": "generic_connection_pool.exceptions.BaseError",
    "جينيريك_كونيكتيون_بول_يكسيبتيونس_كونيكتيون_بول_كلوسيد_خطأ": "generic_connection_pool.exceptions.ConnectionPoolClosedError",
    "جينيريك_كونيكتيون_بول_يكسيبتيونس_كونيكتيون_بول_نوت_فاوند": "generic_connection_pool.exceptions.ConnectionPoolNotFound",
    "جينيريك_كونيكتيون_بول_يكسيبتيونس_كونيكتيون_بول_هل_فول": "generic_connection_pool.exceptions.ConnectionPoolIsFull",
}

GENERIC_CONNECTION_POOL_CONSTS = {
    "جينيريك_كونيكتيون_بول_كومون_يفينت_نوع_ليفيتيم": "generic_connection_pool.common.EventType.LIFETIME",
    "جينيريك_كونيكتيون_بول_كومون_يفينت_نوع_يدليتيم": "generic_connection_pool.common.EventType.IDLETIME",
}

IMPORT_MODULES = ['generic_connection_pool', 'generic_connection_pool.asyncio.locks', 'generic_connection_pool.asyncio.pool', 'generic_connection_pool.asyncio.utils', 'generic_connection_pool.common', 'generic_connection_pool.contrib.psycopg2', 'generic_connection_pool.contrib.socket', 'generic_connection_pool.contrib.socket_async', 'generic_connection_pool.contrib.unix', 'generic_connection_pool.contrib.unix_async', 'generic_connection_pool.exceptions', 'generic_connection_pool.rankmap', 'generic_connection_pool.threading.locks', 'generic_connection_pool.threading.pool']
IMPORT_CHECK = r"(?<![\w.])(?:generic_connection_pool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENERIC_CONNECTION_POOL_HELP = [
    "# generic_connection_pool - مكتبة generic_connection_pool للغة APL",
]

_GENERIC_CONNECTION_POOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _generic_connection_pool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENERIC_CONNECTION_POOL_CONSTS:
        return GENERIC_CONNECTION_POOL_CONSTS[word]
    if word in GENERIC_CONNECTION_POOL_FUNCS:
        return GENERIC_CONNECTION_POOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENERIC_CONNECTION_POOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENERIC_CONNECTION_POOL_TOKEN.sub(_generic_connection_pool_replace, text)
