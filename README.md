# مكتبة enzyme للغة APL

مكتبة enzyme للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `enzyme`.

## التثبيت

```
عمار مكتبة تحميل enzyme
```

أو من داخل مشروعك:

```apl
استورد enzyme
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `enzyme`، فلازم تكون متسطبة:

```
pip install enzyme
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 38، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_بيناري` | `enzyme.parsers.ebml.readers.read_element_binary` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_تاريخ` | `enzyme.parsers.ebml.readers.read_element_date` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_حجم` | `enzyme.parsers.ebml.readers.read_element_size` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_عشري` | `enzyme.parsers.ebml.readers.read_element_float` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_نص` | `enzyme.parsers.ebml.readers.read_element_string` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_ونيكود` | `enzyme.parsers.ebml.readers.read_element_unicode` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_وينتيجير` | `enzyme.parsers.ebml.readers.read_element_uinteger` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_يد` | `enzyme.parsers.ebml.readers.read_element_id` | دالة |
| `ينزيم_بارسيرس_يبمل_ريديرس_اقرأ_يليمينت_ينتيجير` | `enzyme.parsers.ebml.readers.read_element_integer` | دالة |
| `ينزيم_بارسيرس_يبمل_كور_بارس` | `enzyme.parsers.ebml.core.parse` | دالة |
| `ينزيم_بارسيرس_يبمل_كور_بارس_يليمينت` | `enzyme.parsers.ebml.core.parse_element` | دالة |
| `ينزيم_بارسيرس_يبمل_كور_جلب_ماتروسكا_سبيكس` | `enzyme.parsers.ebml.core.get_matroska_specs` | دالة |
| `ينزيم_بارسيرس_يبمل_كور_ماستير_يليمينت` | `enzyme.parsers.ebml.core.MasterElement` | دالة |
| `ينزيم_بارسيرس_يبمل_كور_ماستير_يليمينت_جلب` | `enzyme.parsers.ebml.core.MasterElement.get` | دالة |
| `ينزيم_بارسيرس_يبمل_كور_ماستير_يليمينت_حمّل` | `enzyme.parsers.ebml.core.MasterElement.load` | دالة |
| `ينزيم_بارسيرس_يبمل_كور_يليمينت` | `enzyme.parsers.ebml.core.Element` | دالة |
| `ينزيم_مكف_MKV` | `enzyme.mkv.MKV` | دالة |
| `ينزيم_مكف_MKV_إلى_قاموس` | `enzyme.mkv.MKV.to_dict` | دالة |
| `ينزيم_مكف_اوديو_تراك` | `enzyme.mkv.AudioTrack` | دالة |
| `ينزيم_مكف_اوديو_تراك_فروميليمينت` | `enzyme.mkv.AudioTrack.fromelement` | دالة |
| `ينزيم_مكف_تاج` | `enzyme.mkv.Tag` | دالة |
| `ينزيم_مكف_تاج_فروميليمينت` | `enzyme.mkv.Tag.fromelement` | دالة |
| `ينزيم_مكف_تراك` | `enzyme.mkv.Track` | دالة |
| `ينزيم_مكف_تراك_فروميليمينت` | `enzyme.mkv.Track.fromelement` | دالة |
| `ينزيم_مكف_تشابتير` | `enzyme.mkv.Chapter` | دالة |
| `ينزيم_مكف_تشابتير_فروميليمينت` | `enzyme.mkv.Chapter.fromelement` | دالة |
| `ينزيم_مكف_سوبتيتل_تراك` | `enzyme.mkv.SubtitleTrack` | دالة |
| `ينزيم_مكف_سيمبل_تاج` | `enzyme.mkv.SimpleTag` | دالة |
| `ينزيم_مكف_سيمبل_تاج_فروميليمينت` | `enzyme.mkv.SimpleTag.fromelement` | دالة |
| `ينزيم_مكف_فيديو_تراك` | `enzyme.mkv.VideoTrack` | دالة |
| `ينزيم_مكف_فيديو_تراك_فروميليمينت` | `enzyme.mkv.VideoTrack.fromelement` | دالة |
| `ينزيم_مكف_معلومات` | `enzyme.mkv.Info` | دالة |
| `ينزيم_مكف_معلومات_فروميليمينت` | `enzyme.mkv.Info.fromelement` | دالة |
| `ينزيم_يكسيبتيونس_اقرأ_خطأ` | `enzyme.exceptions.ReadError` | دالة |
| `ينزيم_يكسيبتيونس_بارسير_خطأ` | `enzyme.exceptions.ParserError` | دالة |
| `ينزيم_يكسيبتيونس_حجم_خطأ` | `enzyme.exceptions.SizeError` | دالة |
| `ينزيم_يكسيبتيونس_خطأ` | `enzyme.exceptions.Error` | دالة |
| `ينزيم_يكسيبتيونس_مالفورميد_MKV_خطأ` | `enzyme.exceptions.MalformedMKVError` | دالة |
| `ينزيم_AUDIO_TRACK` | `enzyme.AUDIO_TRACK` | ثابت |
| `ينزيم_VIDEO_TRACK` | `enzyme.VIDEO_TRACK` | ثابت |
| `ينزيم_بارسيرس_يبمل_DATE` | `enzyme.parsers.ebml.DATE` | ثابت |
| `ينزيم_بارسيرس_يبمل_FLOAT` | `enzyme.parsers.ebml.FLOAT` | ثابت |
| `ينزيم_بارسيرس_يبمل_بيناري` | `enzyme.parsers.ebml.BINARY` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_DATE` | `enzyme.parsers.ebml.core.DATE` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_FLOAT` | `enzyme.parsers.ebml.core.FLOAT` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_بيناري` | `enzyme.parsers.ebml.core.BINARY` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_ماستير` | `enzyme.parsers.ebml.core.MASTER` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_نص` | `enzyme.parsers.ebml.core.STRING` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_ونيكود` | `enzyme.parsers.ebml.core.UNICODE` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_وينتيجير` | `enzyme.parsers.ebml.core.UINTEGER` | ثابت |
| `ينزيم_بارسيرس_يبمل_كور_ينتيجير` | `enzyme.parsers.ebml.core.INTEGER` | ثابت |
| `ينزيم_بارسيرس_يبمل_ماستير` | `enzyme.parsers.ebml.MASTER` | ثابت |
| `ينزيم_بارسيرس_يبمل_نص` | `enzyme.parsers.ebml.STRING` | ثابت |
| `ينزيم_بارسيرس_يبمل_ونيكود` | `enzyme.parsers.ebml.UNICODE` | ثابت |
| `ينزيم_بارسيرس_يبمل_وينتيجير` | `enzyme.parsers.ebml.UINTEGER` | ثابت |
| `ينزيم_بارسيرس_يبمل_ينتيجير` | `enzyme.parsers.ebml.INTEGER` | ثابت |
| `ينزيم_سوبتيتل_TRACK` | `enzyme.SUBTITLE_TRACK` | ثابت |
| `ينزيم_مكف_AUDIO_TRACK` | `enzyme.mkv.AUDIO_TRACK` | ثابت |
| `ينزيم_مكف_VIDEO_TRACK` | `enzyme.mkv.VIDEO_TRACK` | ثابت |
| `ينزيم_مكف_سوبتيتل_TRACK` | `enzyme.mkv.SUBTITLE_TRACK` | ثابت |
