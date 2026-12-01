"""مولّد تلقائياً — مكتبة dateutil لـ APL.

حسابات التواريخ والأوقات المتقدمة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dateutil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATEUTIL_FUNCS = {
    "ديتاتيل_بارس": "dateutil.parser.parse",
    "ديتاتيل_ايسو_بارس": "dateutil.parser.isoparse",
    "ديتاتيل_تز_تز_تاريخ_ووقت_امبيجواوس": "dateutil.tz.tz.datetime_ambiguous",
    "ديتاتيل_تز_تز_تاريخ_ووقت_يكسيستس": "dateutil.tz.tz.datetime_exists",
    "ديتاتيل_تز_تز_تزرانج": "dateutil.tz.tz.tzrange",
    "ديتاتيل_تز_تز_تزرانج_ترانسيتيونس": "dateutil.tz.tz.tzrange.transitions",
    "ديتاتيل_تز_تز_تزستر": "dateutil.tz.tz.tzstr",
    "ديتاتيل_تز_تز_تزفيل": "dateutil.tz.tz.tzfile",
    "ديتاتيل_تز_تز_تزفيل_تزنام": "dateutil.tz.tz.tzfile.tzname",
    "ديتاتيل_تز_تز_تزفيل_دست": "dateutil.tz.tz.tzfile.dst",
    "ديتاتيل_تز_تز_تزفيل_فروموتك": "dateutil.tz.tz.tzfile.fromutc",
    "ديتاتيل_تز_تز_تزفيل_هل_امبيجواوس": "dateutil.tz.tz.tzfile.is_ambiguous",
    "ديتاتيل_تز_تز_تزفيل_وتكوفسيت": "dateutil.tz.tz.tzfile.utcoffset",
    "ديتاتيل_تز_تز_تزلوكال": "dateutil.tz.tz.tzlocal",
    "ديتاتيل_تز_تز_تزلوكال_تزنام": "dateutil.tz.tz.tzlocal.tzname",
    "ديتاتيل_تز_تز_تزلوكال_دست": "dateutil.tz.tz.tzlocal.dst",
    "ديتاتيل_تز_تز_تزلوكال_هل_امبيجواوس": "dateutil.tz.tz.tzlocal.is_ambiguous",
    "ديتاتيل_تز_تز_تزلوكال_وتكوفسيت": "dateutil.tz.tz.tzlocal.utcoffset",
    "ديتاتيل_تز_تز_تزوتك": "dateutil.tz.tz.tzutc",
    "ديتاتيل_تز_تز_تزوتك_تزنام": "dateutil.tz.tz.tzutc.tzname",
    "ديتاتيل_تز_تز_تزوتك_دست": "dateutil.tz.tz.tzutc.dst",
    "ديتاتيل_تز_تز_تزوتك_فروموتك": "dateutil.tz.tz.tzutc.fromutc",
    "ديتاتيل_تز_تز_تزوتك_هل_امبيجواوس": "dateutil.tz.tz.tzutc.is_ambiguous",
    "ديتاتيل_تز_تز_تزوتك_وتكوفسيت": "dateutil.tz.tz.tzutc.utcoffset",
    "ديتاتيل_تز_تز_تزوفسيت": "dateutil.tz.tz.tzoffset",
    "ديتاتيل_تز_تز_تزوفسيت_تزنام": "dateutil.tz.tz.tzoffset.tzname",
    "ديتاتيل_تز_تز_تزوفسيت_دست": "dateutil.tz.tz.tzoffset.dst",
    "ديتاتيل_تز_تز_تزوفسيت_فروموتك": "dateutil.tz.tz.tzoffset.fromutc",
    "ديتاتيل_تز_تز_تزوفسيت_هل_امبيجواوس": "dateutil.tz.tz.tzoffset.is_ambiguous",
    "ديتاتيل_تز_تز_تزوفسيت_وتكوفسيت": "dateutil.tz.tz.tzoffset.utcoffset",
    "ديتاتيل_تز_تز_تزيكال": "dateutil.tz.tz.tzical",
    "ديتاتيل_تز_تز_تزيكال_جلب": "dateutil.tz.tz.tzical.get",
    "ديتاتيل_تز_تز_تزيكال_مفاتيح": "dateutil.tz.tz.tzical.keys",
    "ديتاتيل_تز_تز_ريسولف_يماجيناري": "dateutil.tz.tz.resolve_imaginary",
    "ديتاتيل_تز_ديبريكاتيد_تز_فورمات_وارنينج": "dateutil.tz.DeprecatedTzFormatWarning",
    "ديتاتيل_رول_رول": "dateutil.rrule.rrule",
    "ديتاتيل_رول_رول_ريبلاك": "dateutil.rrule.rrule.replace",
    "ديتاتيل_رول_روليباس": "dateutil.rrule.rrulebase",
    "ديتاتيل_رول_روليباس_بعد": "dateutil.rrule.rrulebase.after",
    "ديتاتيل_رول_روليباس_بيتوين": "dateutil.rrule.rrulebase.between",
    "ديتاتيل_رول_روليباس_عدد": "dateutil.rrule.rrulebase.count",
    "ديتاتيل_رول_روليباس_قبل": "dateutil.rrule.rrulebase.before",
    "ديتاتيل_رول_روليباس_كسافتير": "dateutil.rrule.rrulebase.xafter",
    "ديتاتيل_رول_روليسيت": "dateutil.rrule.rruleset",
    "ديتاتيل_رول_روليسيت_ردات": "dateutil.rrule.rruleset.rdate",
    "ديتاتيل_رول_روليسيت_رول": "dateutil.rrule.rruleset.rrule",
    "ديتاتيل_رول_روليسيت_يكسدات": "dateutil.rrule.rruleset.exdate",
    "ديتاتيل_رول_روليسيت_يكسرول": "dateutil.rrule.rruleset.exrule",
    "ديتاتيل_رول_ويكدي": "dateutil.rrule.weekday",
    "ديتاتيل_ريلاتيفيديلتا_ريلاتيفيديلتا": "dateutil.relativedelta.relativedelta",
    "ديتاتيل_ريلاتيفيديلتا_ريلاتيفيديلتا_نورماليزيد": "dateutil.relativedelta.relativedelta.normalized",
    "ديتاتيل_زونينفو_تزفيل": "dateutil.zoneinfo.tzfile",
    "ديتاتيل_زونينفو_جلب_زونيفيل_ينستانك": "dateutil.zoneinfo.get_zonefile_instance",
    "ديتاتيل_زونينفو_جيتز": "dateutil.zoneinfo.gettz",
    "ديتاتيل_زونينفو_جيتز_دب_ميتاداتا": "dateutil.zoneinfo.gettz_db_metadata",
    "ديتاتيل_زونينفو_جيتزونينفوفيل_تدفق": "dateutil.zoneinfo.getzoneinfofile_stream",
    "ديتاتيل_زونينفو_ريبويلد_ريبويلد": "dateutil.zoneinfo.rebuild.rebuild",
    "ديتاتيل_زونينفو_زون_معلومات_ملف": "dateutil.zoneinfo.ZoneInfoFile",
    "ديتاتيل_زونينفو_زون_معلومات_ملف_جلب": "dateutil.zoneinfo.ZoneInfoFile.get",
    "ديتاتيل_وتيلس_افتراضي_تزينفو": "dateutil.utils.default_tzinfo",
    "ديتاتيل_وتيلس_تودي": "dateutil.utils.today",
    "ديتاتيل_وتيلس_ويثين_فرق": "dateutil.utils.within_delta",
    "ديتاتيل_يستير_يستير": "dateutil.easter.easter",
}

DATEUTIL_CONSTS = {
    "ديتاتيل_تز_تز_يبوتشوردينال": "dateutil.tz.tz.EPOCHORDINAL",
    "ديتاتيل_تز_يبوتشوردينال": "dateutil.tz.EPOCHORDINAL",
    "ديتاتيل_رول_DAILY": "dateutil.rrule.DAILY",
    "ديتاتيل_رول_سيكوندلي": "dateutil.rrule.SECONDLY",
    "ديتاتيل_رول_مونثلي": "dateutil.rrule.MONTHLY",
    "ديتاتيل_رول_مينوتيلي": "dateutil.rrule.MINUTELY",
    "ديتاتيل_رول_هاورلي": "dateutil.rrule.HOURLY",
    "ديتاتيل_رول_ويكلي": "dateutil.rrule.WEEKLY",
    "ديتاتيل_رول_يرلي": "dateutil.rrule.YEARLY",
    "ديتاتيل_زونينفو_ريبويلد_زونيفيلينام": "dateutil.zoneinfo.rebuild.ZONEFILENAME",
    "ديتاتيل_زونينفو_ريبويلد_ميتاداتا_FN": "dateutil.zoneinfo.rebuild.METADATA_FN",
    "ديتاتيل_زونينفو_زونيفيلينام": "dateutil.zoneinfo.ZONEFILENAME",
    "ديتاتيل_زونينفو_ميتاداتا_FN": "dateutil.zoneinfo.METADATA_FN",
    "ديتاتيل_يستير_يستير_جوليان": "dateutil.easter.EASTER_JULIAN",
    "ديتاتيل_يستير_يستير_ورثودوكس": "dateutil.easter.EASTER_ORTHODOX",
    "ديتاتيل_يستير_يستير_ويستيرن": "dateutil.easter.EASTER_WESTERN",
}

IMPORT_MODULES = ['dateutil', 'dateutil.easter', 'dateutil.parser', 'dateutil.parser.isoparser', 'dateutil.relativedelta', 'dateutil.rrule', 'dateutil.tz', 'dateutil.tz.tz', 'dateutil.utils', 'dateutil.zoneinfo', 'dateutil.zoneinfo.rebuild']
IMPORT_CHECK = r"(?<![\w.])(?:dateutil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATEUTIL_HELP = [
    "# dateutil - حسابات التواريخ والأوقات المتقدمة",
]

_DATEUTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dateutil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATEUTIL_CONSTS:
        return DATEUTIL_CONSTS[word]
    if word in DATEUTIL_FUNCS:
        return DATEUTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATEUTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATEUTIL_TOKEN.sub(_dateutil_replace, text)
