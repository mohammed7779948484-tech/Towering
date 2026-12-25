# «في مثل هذا اليوم» V2 · Towering Structure

## الرندر النهائي على ويندوز (RTX 5070 Ti)
**قبل البداية:** ويندوز 10 أو 11، تعريف NVIDIA بإصدار 575 أو أحدث، ومساحة فاضية حوالي 40 GB. الأفضل مسار بحروف إنجليزية وقصير، مثل `C:\towering_v2`.

1. فك الضغط عن الملف كامل (كليك يمين ثم Extract All). لا تشغّل شي من داخل الملف المضغوط.
2. دبل كليك على `RENDER.bat`. بس.

أول مرة ينزّل Blender 5.1.2 المحمول وبايثون وChromium داخل مجلد المشروع فقط (حوالي 700 MB)، ويفحص كرت الشاشة، ثم يبدأ رندر كل اللقطات لحاله.

النتيجة في مجلد `output`:
- `towering_onthisday_v2_1080x1920_30fps.mp4` للنشر.
- `towering_onthisday_v2_master_prores422hq.mov` للأرشيف والمونتاج.

تقدر تقفل النافذة في أي وقت وتشغّل `RENDER.bat` مرة ثانية: يكمل من آخر لقطة. الوقت الباقي يظهر على الشاشة بعد أول لقطات.

المعاينة الخفيفة موجودة في `docs\preview_v2_2.mp4`، والكابشن في `docs\caption_ar.md`.

`render-preview.bat` يعطيك معاينة سريعة 540×960 على نفس الكرت قبل النهائي.

### إذا صار شي
| المشكلة | الحل |
|---|---|
| ويندوز يمنع الملف (SmartScreen) | اضغط More info ثم Run anyway |
| تبغاه أسرع بجودة أقل شوي | في `config\final.json` خلّ `spp_scale` = 8 |
| «No usable NVIDIA GPU» | حدّث تعريف NVIDIA ثم أعد `RENDER.bat` |
| توقف في مشهد | شغّل `RENDER.bat` مرة ثانية. لو تكرر، شوف `build\final\logs` |
| ذاكرة الكرت امتلأت | قفّل البرامج الثقيلة، أو أعد التشغيل: يكمل من نفس اللقطة |
| تبغى مشهد واحد فقط | `render-final.bat --stage cgi --shots house` |
| تعيد لقطات معيّنة | امسح صورها من `renders\final\<المشهد>` ثم شغّل الرندر، والتركيب ينعاد لحاله |

### نسخة «الدفع بعد الشغل» (محفوظة)
إذا احتجتها: فك `archive\payment_after_work.zip` فوق مجلد المشروع ووافق على الاستبدال، ثم شغّل `RENDER.bat`. ينعاد رندر اللوحة الصغيرة لحاله. وللرجوع للنسخة الحالية فك `archive\back_to_current.zip` بنفس الطريقة.

## Where things are
| Part | Files |
|---|---|
| Settings | `config/final.json` (production), `config/preview.json` (draft). They never share folders |
| Clock of the edit | `comp/timeline.json` (seconds). `blender/timeline.json` is the hero shot's own clock, leave it |
| 3D | `blender/scenes`: `hero_shots` (tap, drop), `arrive` (house number to tap), `house` (split units, villa, inspection), `end` (offer), `kit` + `split` (parts) |
| Type and interface | `comp/ui.js`, `comp/ui.html` |
| Compositor | `comp/film.py` |
| Voice, music, foley | `audio/mix.py`, stems in `audio/stems`, mix in `audio/mix.wav` |
| One command for all | `pipeline/render.py --profile final|preview --stage cgi,media,ui,audio,comp,encode` |

Change words in `comp/ui.js`, then: `render-final.bat --stage media,ui,comp,encode` after deleting `build\final\frames`.

## Licences
Models, textures, HDRIs: Poly Haven (CC0). Fonts: Aref Ruqaa, IBM Plex Sans Arabic (SIL OFL). WhatsApp glyph: simple-icons (CC0 file, the mark belongs to Meta). Memory photos, album photos, voice, music and most effects: ElevenLabs, on the owner's plan; no real person is pictured. Logo: official file, scaled only.
