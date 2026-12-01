# مكتبة dateutil للغة APL

حسابات التواريخ والأوقات المتقدمة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dateutil`.

## التثبيت

```
عمار مكتبة تحميل dateutil
```

أو من داخل مشروعك:

```apl
استورد dateutil
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dateutil`، فلازم تكون متسطبة:

```
pip install python-dateutil
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 63، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديتاتيل_تز_تز_تاريخ_ووقت_امبيجواوس` | `dateutil.tz.tz.datetime_ambiguous` | دالة |
| `ديتاتيل_تز_تز_تاريخ_ووقت_يكسيستس` | `dateutil.tz.tz.datetime_exists` | دالة |
| `ديتاتيل_تز_تز_تزرانج` | `dateutil.tz.tz.tzrange` | دالة |
| `ديتاتيل_تز_تز_تزرانج_ترانسيتيونس` | `dateutil.tz.tz.tzrange.transitions` | دالة |
| `ديتاتيل_تز_تز_تزستر` | `dateutil.tz.tz.tzstr` | دالة |
| `ديتاتيل_تز_تز_تزفيل` | `dateutil.tz.tz.tzfile` | دالة |
| `ديتاتيل_تز_تز_تزفيل_تزنام` | `dateutil.tz.tz.tzfile.tzname` | دالة |
| `ديتاتيل_تز_تز_تزفيل_دست` | `dateutil.tz.tz.tzfile.dst` | دالة |
| `ديتاتيل_تز_تز_تزفيل_فروموتك` | `dateutil.tz.tz.tzfile.fromutc` | دالة |
| `ديتاتيل_تز_تز_تزفيل_هل_امبيجواوس` | `dateutil.tz.tz.tzfile.is_ambiguous` | دالة |
| `ديتاتيل_تز_تز_تزفيل_وتكوفسيت` | `dateutil.tz.tz.tzfile.utcoffset` | دالة |
| `ديتاتيل_تز_تز_تزلوكال` | `dateutil.tz.tz.tzlocal` | دالة |
| `ديتاتيل_تز_تز_تزلوكال_تزنام` | `dateutil.tz.tz.tzlocal.tzname` | دالة |
| `ديتاتيل_تز_تز_تزلوكال_دست` | `dateutil.tz.tz.tzlocal.dst` | دالة |
| `ديتاتيل_تز_تز_تزلوكال_هل_امبيجواوس` | `dateutil.tz.tz.tzlocal.is_ambiguous` | دالة |
| `ديتاتيل_تز_تز_تزلوكال_وتكوفسيت` | `dateutil.tz.tz.tzlocal.utcoffset` | دالة |
| `ديتاتيل_تز_تز_تزوتك` | `dateutil.tz.tz.tzutc` | دالة |
| `ديتاتيل_تز_تز_تزوتك_تزنام` | `dateutil.tz.tz.tzutc.tzname` | دالة |
| `ديتاتيل_تز_تز_تزوتك_دست` | `dateutil.tz.tz.tzutc.dst` | دالة |
| `ديتاتيل_تز_تز_تزوتك_فروموتك` | `dateutil.tz.tz.tzutc.fromutc` | دالة |
| `ديتاتيل_تز_تز_تزوتك_هل_امبيجواوس` | `dateutil.tz.tz.tzutc.is_ambiguous` | دالة |
| `ديتاتيل_تز_تز_تزوتك_وتكوفسيت` | `dateutil.tz.tz.tzutc.utcoffset` | دالة |
| `ديتاتيل_تز_تز_تزوفسيت` | `dateutil.tz.tz.tzoffset` | دالة |
| `ديتاتيل_تز_تز_تزوفسيت_تزنام` | `dateutil.tz.tz.tzoffset.tzname` | دالة |
| `ديتاتيل_تز_تز_تزوفسيت_دست` | `dateutil.tz.tz.tzoffset.dst` | دالة |
| `ديتاتيل_تز_تز_تزوفسيت_فروموتك` | `dateutil.tz.tz.tzoffset.fromutc` | دالة |
| `ديتاتيل_تز_تز_تزوفسيت_هل_امبيجواوس` | `dateutil.tz.tz.tzoffset.is_ambiguous` | دالة |
| `ديتاتيل_تز_تز_تزوفسيت_وتكوفسيت` | `dateutil.tz.tz.tzoffset.utcoffset` | دالة |
| `ديتاتيل_تز_تز_تزيكال` | `dateutil.tz.tz.tzical` | دالة |
| `ديتاتيل_تز_تز_تزيكال_جلب` | `dateutil.tz.tz.tzical.get` | دالة |
| `ديتاتيل_تز_تز_تزيكال_مفاتيح` | `dateutil.tz.tz.tzical.keys` | دالة |
| `ديتاتيل_تز_تز_ريسولف_يماجيناري` | `dateutil.tz.tz.resolve_imaginary` | دالة |
| `ديتاتيل_تز_ديبريكاتيد_تز_فورمات_وارنينج` | `dateutil.tz.DeprecatedTzFormatWarning` | دالة |
| `ديتاتيل_رول_رول` | `dateutil.rrule.rrule` | دالة |
| `ديتاتيل_رول_رول_ريبلاك` | `dateutil.rrule.rrule.replace` | دالة |
| `ديتاتيل_رول_روليباس` | `dateutil.rrule.rrulebase` | دالة |
| `ديتاتيل_رول_روليباس_بعد` | `dateutil.rrule.rrulebase.after` | دالة |
| `ديتاتيل_رول_روليباس_بيتوين` | `dateutil.rrule.rrulebase.between` | دالة |
| `ديتاتيل_رول_روليباس_عدد` | `dateutil.rrule.rrulebase.count` | دالة |
| `ديتاتيل_رول_روليباس_قبل` | `dateutil.rrule.rrulebase.before` | دالة |
| `ديتاتيل_رول_روليباس_كسافتير` | `dateutil.rrule.rrulebase.xafter` | دالة |
| `ديتاتيل_رول_روليسيت` | `dateutil.rrule.rruleset` | دالة |
| `ديتاتيل_رول_روليسيت_ردات` | `dateutil.rrule.rruleset.rdate` | دالة |
| `ديتاتيل_رول_روليسيت_رول` | `dateutil.rrule.rruleset.rrule` | دالة |
| `ديتاتيل_رول_روليسيت_يكسدات` | `dateutil.rrule.rruleset.exdate` | دالة |
| `ديتاتيل_رول_روليسيت_يكسرول` | `dateutil.rrule.rruleset.exrule` | دالة |
| `ديتاتيل_رول_ويكدي` | `dateutil.rrule.weekday` | دالة |
| `ديتاتيل_ريلاتيفيديلتا_ريلاتيفيديلتا` | `dateutil.relativedelta.relativedelta` | دالة |
| `ديتاتيل_ريلاتيفيديلتا_ريلاتيفيديلتا_نورماليزيد` | `dateutil.relativedelta.relativedelta.normalized` | دالة |
| `ديتاتيل_زونينفو_تزفيل` | `dateutil.zoneinfo.tzfile` | دالة |
| `ديتاتيل_زونينفو_جلب_زونيفيل_ينستانك` | `dateutil.zoneinfo.get_zonefile_instance` | دالة |
| `ديتاتيل_زونينفو_جيتز` | `dateutil.zoneinfo.gettz` | دالة |
| `ديتاتيل_زونينفو_جيتز_دب_ميتاداتا` | `dateutil.zoneinfo.gettz_db_metadata` | دالة |
| `ديتاتيل_زونينفو_جيتزونينفوفيل_تدفق` | `dateutil.zoneinfo.getzoneinfofile_stream` | دالة |
| `ديتاتيل_زونينفو_ريبويلد_ريبويلد` | `dateutil.zoneinfo.rebuild.rebuild` | دالة |
| `ديتاتيل_زونينفو_زون_معلومات_ملف` | `dateutil.zoneinfo.ZoneInfoFile` | دالة |
| `ديتاتيل_زونينفو_زون_معلومات_ملف_جلب` | `dateutil.zoneinfo.ZoneInfoFile.get` | دالة |
| `ديتاتيل_وتيلس_افتراضي_تزينفو` | `dateutil.utils.default_tzinfo` | دالة |
| `ديتاتيل_وتيلس_تودي` | `dateutil.utils.today` | دالة |
| `ديتاتيل_وتيلس_ويثين_فرق` | `dateutil.utils.within_delta` | دالة |
| `ديتاتيل_يستير_يستير` | `dateutil.easter.easter` | دالة |
| `ديتاتيل_بارس` | `dateutil.parser.parse` | دالة |
| `ديتاتيل_ايسو_بارس` | `dateutil.parser.isoparse` | دالة |
| `ديتاتيل_تز_تز_يبوتشوردينال` | `dateutil.tz.tz.EPOCHORDINAL` | ثابت |
| `ديتاتيل_تز_يبوتشوردينال` | `dateutil.tz.EPOCHORDINAL` | ثابت |
| `ديتاتيل_رول_DAILY` | `dateutil.rrule.DAILY` | ثابت |
| `ديتاتيل_رول_سيكوندلي` | `dateutil.rrule.SECONDLY` | ثابت |
| `ديتاتيل_رول_مونثلي` | `dateutil.rrule.MONTHLY` | ثابت |
| `ديتاتيل_رول_مينوتيلي` | `dateutil.rrule.MINUTELY` | ثابت |
| `ديتاتيل_رول_هاورلي` | `dateutil.rrule.HOURLY` | ثابت |
| `ديتاتيل_رول_ويكلي` | `dateutil.rrule.WEEKLY` | ثابت |
| `ديتاتيل_رول_يرلي` | `dateutil.rrule.YEARLY` | ثابت |
| `ديتاتيل_زونينفو_ريبويلد_زونيفيلينام` | `dateutil.zoneinfo.rebuild.ZONEFILENAME` | ثابت |
| `ديتاتيل_زونينفو_ريبويلد_ميتاداتا_FN` | `dateutil.zoneinfo.rebuild.METADATA_FN` | ثابت |
| `ديتاتيل_زونينفو_زونيفيلينام` | `dateutil.zoneinfo.ZONEFILENAME` | ثابت |
| `ديتاتيل_زونينفو_ميتاداتا_FN` | `dateutil.zoneinfo.METADATA_FN` | ثابت |
| `ديتاتيل_يستير_يستير_جوليان` | `dateutil.easter.EASTER_JULIAN` | ثابت |
| `ديتاتيل_يستير_يستير_ورثودوكس` | `dateutil.easter.EASTER_ORTHODOX` | ثابت |
| `ديتاتيل_يستير_يستير_ويستيرن` | `dateutil.easter.EASTER_WESTERN` | ثابت |
