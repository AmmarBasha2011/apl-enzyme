"""مولّد تلقائياً — مكتبة enzyme لـ APL.

مكتبة enzyme للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية enzyme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENZYME_FUNCS = {
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_بيناري": "enzyme.parsers.ebml.readers.read_element_binary",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_تاريخ": "enzyme.parsers.ebml.readers.read_element_date",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_حجم": "enzyme.parsers.ebml.readers.read_element_size",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_عشري": "enzyme.parsers.ebml.readers.read_element_float",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_نص": "enzyme.parsers.ebml.readers.read_element_string",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_ونيكود": "enzyme.parsers.ebml.readers.read_element_unicode",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_وينتيجير": "enzyme.parsers.ebml.readers.read_element_uinteger",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_يد": "enzyme.parsers.ebml.readers.read_element_id",
    "ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_ينتيجير": "enzyme.parsers.ebml.readers.read_element_integer",
    "ينزيم_بارسيرس_يبمل_كور_بارس": "enzyme.parsers.ebml.core.parse",
    "ينزيم_بارسيرس_يبمل_كور_بارس_يليمينت": "enzyme.parsers.ebml.core.parse_element",
    "ينزيم_بارسيرس_يبمل_كور_جلب_ماتروسكا_سبيكس": "enzyme.parsers.ebml.core.get_matroska_specs",
    "ينزيم_بارسيرس_يبمل_كور_ماستير_يليمينت": "enzyme.parsers.ebml.core.MasterElement",
    "ينزيم_بارسيرس_يبمل_كور_ماستير_يليمينت_جلب": "enzyme.parsers.ebml.core.MasterElement.get",
    "ينزيم_بارسيرس_يبمل_كور_ماستير_يليمينت_حمّل": "enzyme.parsers.ebml.core.MasterElement.load",
    "ينزيم_بارسيرس_يبمل_كور_يليمينت": "enzyme.parsers.ebml.core.Element",
    "ينزيم_مكف_MKV": "enzyme.mkv.MKV",
    "ينزيم_مكف_MKV_إلى_قاموس": "enzyme.mkv.MKV.to_dict",
    "ينزيم_مكف_اوديو_تراك": "enzyme.mkv.AudioTrack",
    "ينزيم_مكف_اوديو_تراك_فروميليمينت": "enzyme.mkv.AudioTrack.fromelement",
    "ينزيم_مكف_تاج": "enzyme.mkv.Tag",
    "ينزيم_مكف_تاج_فروميليمينت": "enzyme.mkv.Tag.fromelement",
    "ينزيم_مكف_تراك": "enzyme.mkv.Track",
    "ينزيم_مكف_تراك_فروميليمينت": "enzyme.mkv.Track.fromelement",
    "ينزيم_مكف_تشابتير": "enzyme.mkv.Chapter",
    "ينزيم_مكف_تشابتير_فروميليمينت": "enzyme.mkv.Chapter.fromelement",
    "ينزيم_مكف_سوبتيتل_تراك": "enzyme.mkv.SubtitleTrack",
    "ينزيم_مكف_سيمبل_تاج": "enzyme.mkv.SimpleTag",
    "ينزيم_مكف_سيمبل_تاج_فروميليمينت": "enzyme.mkv.SimpleTag.fromelement",
    "ينزيم_مكف_فيديو_تراك": "enzyme.mkv.VideoTrack",
    "ينزيم_مكف_فيديو_تراك_فروميليمينت": "enzyme.mkv.VideoTrack.fromelement",
    "ينزيم_مكف_معلومات": "enzyme.mkv.Info",
    "ينزيم_مكف_معلومات_فروميليمينت": "enzyme.mkv.Info.fromelement",
    "ينزيم_يكسيبتيونس_اقرأ_خطأ": "enzyme.exceptions.ReadError",
    "ينزيم_يكسيبتيونس_بارسير_خطأ": "enzyme.exceptions.ParserError",
    "ينزيم_يكسيبتيونس_حجم_خطأ": "enzyme.exceptions.SizeError",
    "ينزيم_يكسيبتيونس_خطأ": "enzyme.exceptions.Error",
    "ينزيم_يكسيبتيونس_مالفورميد_MKV_خطأ": "enzyme.exceptions.MalformedMKVError",
}

ENZYME_CONSTS = {
    "ينزيم_AUDIO_TRACK": "enzyme.AUDIO_TRACK",
    "ينزيم_VIDEO_TRACK": "enzyme.VIDEO_TRACK",
    "ينزيم_بارسيرس_يبمل_DATE": "enzyme.parsers.ebml.DATE",
    "ينزيم_بارسيرس_يبمل_FLOAT": "enzyme.parsers.ebml.FLOAT",
    "ينزيم_بارسيرس_يبمل_بيناري": "enzyme.parsers.ebml.BINARY",
    "ينزيم_بارسيرس_يبمل_كور_DATE": "enzyme.parsers.ebml.core.DATE",
    "ينزيم_بارسيرس_يبمل_كور_FLOAT": "enzyme.parsers.ebml.core.FLOAT",
    "ينزيم_بارسيرس_يبمل_كور_بيناري": "enzyme.parsers.ebml.core.BINARY",
    "ينزيم_بارسيرس_يبمل_كور_ماستير": "enzyme.parsers.ebml.core.MASTER",
    "ينزيم_بارسيرس_يبمل_كور_نص": "enzyme.parsers.ebml.core.STRING",
    "ينزيم_بارسيرس_يبمل_كور_ونيكود": "enzyme.parsers.ebml.core.UNICODE",
    "ينزيم_بارسيرس_يبمل_كور_وينتيجير": "enzyme.parsers.ebml.core.UINTEGER",
    "ينزيم_بارسيرس_يبمل_كور_ينتيجير": "enzyme.parsers.ebml.core.INTEGER",
    "ينزيم_بارسيرس_يبمل_ماستير": "enzyme.parsers.ebml.MASTER",
    "ينزيم_بارسيرس_يبمل_نص": "enzyme.parsers.ebml.STRING",
    "ينزيم_بارسيرس_يبمل_ونيكود": "enzyme.parsers.ebml.UNICODE",
    "ينزيم_بارسيرس_يبمل_وينتيجير": "enzyme.parsers.ebml.UINTEGER",
    "ينزيم_بارسيرس_يبمل_ينتيجير": "enzyme.parsers.ebml.INTEGER",
    "ينزيم_سوبتيتل_TRACK": "enzyme.SUBTITLE_TRACK",
    "ينزيم_مكف_AUDIO_TRACK": "enzyme.mkv.AUDIO_TRACK",
    "ينزيم_مكف_VIDEO_TRACK": "enzyme.mkv.VIDEO_TRACK",
    "ينزيم_مكف_سوبتيتل_TRACK": "enzyme.mkv.SUBTITLE_TRACK",
}

IMPORT_MODULES = ['enzyme', 'enzyme.exceptions', 'enzyme.mkv', 'enzyme.parsers.ebml', 'enzyme.parsers.ebml.core', 'enzyme.parsers.ebml.readers']
IMPORT_CHECK = r"(?<![\w.])(?:enzyme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENZYME_HELP = [
    "# enzyme - مكتبة enzyme للغة APL",
]

_ENZYME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _enzyme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENZYME_CONSTS:
        return ENZYME_CONSTS[word]
    if word in ENZYME_FUNCS:
        return ENZYME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENZYME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENZYME_TOKEN.sub(_enzyme_replace, text)
