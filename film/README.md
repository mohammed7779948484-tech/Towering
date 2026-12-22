# دليل سلامة البيت: مشروع الفيلم

**تغيير السعر:** غيّر `PRICE` في `src/config.py` ثم:

```bash
./src/build.sh ending
```

يعيد إخراج الخاتمة فقط ويركّبها على باقي الفيلم. السعر غير منطوق في الصوت.

**إعادة بناء كل شي** (صوت، موسيقى، مؤثرات، صورة):

```bash
./src/build.sh
```

**المتطلبات:** Python 3.11+ و ffmpeg، ثم:

```bash
pip install skia-python uharfbuzz numpy scipy soundfile pyloudnorm pillow
```

| ملف | وظيفته |
|---|---|
| `src/config.py` | السعر ورقم الواتساب |
| `src/cues.py` | ساعة واحدة للصورة والصوت |
| `src/scenes.py`, `src/ending.py` | المشاهد والخاتمة |
| `src/actors.py`, `src/props.py`, `src/sets.py` | الشخصيات والأغراض والغرف |
| `src/kit.py` | الكاميرا والخط العربي (HarfBuzz) والطباعة |
| `src/voice.py` | يحوّل التسجيل إلى توقيت الفيلم (`audio/voice/takes.json` يحدد القراءة المختارة لكل جملة) |
| `src/score.py`, `src/foley.py`, `src/mix.py` | الموسيقى والمؤثرات والمكساج |
| `src/render.py` | الإخراج على أجزاء قابلة للاستئناف |

**عينات الآلات** (لازمة فقط لإعادة عزف الموسيقى؛ النسخة المعزوفة موجودة في `audio/music/waltz.wav`):

```bash
git clone --depth 1 https://github.com/sgossner/VSCO-2-CE audio/instruments
```

**أسرع تغيير للسعر** يحتاج مجلد `out/segments` من آخر إخراج. إذا كان غير موجود، نفس الأمر يخرج الفيلم كاملًا تلقائيًا.

**الشعار** غير محفوظ في Git حسب قواعد المستودع. نزّله قبل الإخراج:

```bash
curl -o assets/logo.png https://towering.sa/wp-content/uploads/2026/10/Frame-9-1.png
```
