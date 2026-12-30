# Day 12, Google search set 2: plumbing (MNT-03). Writes search-ads.csv and prints character counts.
# Run from the workspace root:  python3 -I design/day-12/_count_ads.py design/day-12/search-ads.csv
# Counts are Python len() (Unicode code points). No price, no 249 (offer ended 7 Jan), nothing electrical.
import csv, sys
FINAL = "https://towering.sa/plumbing-services/"
H = [  # (text, pin, note)
 ("سباك الرياض للبيوت والمنشآت","","theme «سباك الرياض»; page H1 «شركة سباكة بالرياض», homes + facilities"),
 ("نتفق على الشغل وسعره قبل نبدأ","","positioning promise (single-service wording)"),
 ("تسريب خلاط؟ صوّره وأرسله لنا","","theme «تسريب خلاط»; plan CTA (photo on WhatsApp)"),
 ("تصليح تهريب الخلاط والحنفية","","theme «تسريب خلاط»; live plumbing ad uses «تهريب خلاط»"),
 ("صيانة سخان الموية بالرياض","","theme «صيانة سخان موية»; D1/D3 keep it to the water side"),
 ("فحص السخان وصمام الأمان","","page: water heater and safety valve checks"),
 ("القطع بموافقتك المكتوبة","","standing parts line"),
 ("تصليح سيفون وشطاف ودش","","visible fittings; no concealed-cistern promise (R6)"),
 ("أرسل صورة العطل واتساب","","plan CTA"),
 ("فحص مصادر التسريب الظاهرة","","page wording: visible leaks only, no hidden-leak promise"),
 ("فحص ضغط الموية عند الحاجة","","page FAQ: pressure test only when needed"),
 ("أي شغل زيادة نشرحه لك أول","","how-we-work: extras explained and approved first"),
 ("داخل مدينة الرياض","","city wording, as on the 249 set"),
 ("نرد عربي وEnglish","","R8"),
 ("تاورينج ستراكشر","","brand, as in live ads"),
]
D = [
 "سباكة البيت بالرياض: تسريب الخلاط والحنفية، السيفون والشطاف، وفحص السخان من جهة الموية.",
 "توصف لنا العطل وترسل صورته، ونتفق على الشغل وسعره قبل نبدأ. وأي شغل زيادة يصير بموافقتك.",
 "نفحص السخان وصمام الأمان من جهة الموية. والقطع نسعّرها لك وتنركّب بموافقتك المكتوبة.",
 "للبيوت والمنشآت داخل مدينة الرياض. أرسل صورة العطل واسم حيّك واتساب، ونرد عربي وEnglish.",
]
S = [  # sitelink text <=25, desc1/desc2 <=35, url (each a different page from the final URL)
 ("سباكة المنشآت والمباني","فحص بنود السباكة ضمن العقد","ونرتب الإصلاح حول تشغيل المنشأة","https://towering.sa/facility-maintenance/"),
 ("صيانة المكيفات","غسيل وتنظيف المكيفات السبليت","نتفق على العدد والسعر قبل نبدأ","https://towering.sa/ac-maintenance-services/"),
 ("الأبواب والتشطيب الخفيف","مفصلات وأبواب ولمسات دهان","نشوف الشغل ونتفق عليه أول","https://towering.sa/light-finishing/"),
 ("تواصل معنا","نرد عربي وEnglish","أرسل صورة العطل واسم حيّك","https://towering.sa/contact-us/"),
]
C = ["نتفق على السعر قبل نبدأ","القطع بموافقتك المكتوبة","فحص السخان من جهة الموية","داخل مدينة الرياض","للبيوت والمنشآت","نرد عربي وEnglish","أرسل صورة العطل واتساب"]
P = ("سباكة","الرياض")
# Suggested keywords: [x]=exact, "x"=phrase. Water side only for heaters.
K = ['[سباك الرياض]','[سباك بالرياض]','"سباك شمال الرياض"','"شركة سباكة بالرياض"','"فني سباكة الرياض"','"سباك قريب مني"',
     '"تسريب خلاط"','"خلاط يهرب"','"خلاط يخر"','"تهريب خلاط"','"تصليح خلاط"','"تغيير خلاط"','"حنفية تنقط"','"تسريب حنفية"',
     '"سخان يهرب موية"','"تسريب سخان"','"سخان يخر"','"صمام امان السخان"','"صيانة سخان موية"','"صيانة سخانات الرياض"',
     '"تصليح سيفون"','"سيفون يهرب"','"تصليح شطاف"','"تغيير لي شطاف"','"plumber riyadh"']
# Campaign negatives (phrase). Electrical first (R5), then out-of-scope plumbing, then jobs/training/DIY/shopping/places.
NEG = [
 ("electrical","كهرباء"),("electrical","كهربائي"),("electrical","كهربا"),("electrical","كهرباء السخان"),("electrical","كهربائي سخان"),
 ("electrical","مقاومة سخان"),("electrical","ثرموستات"),("electrical","ترموستات"),("electrical","سخان ما يسخن"),("electrical","سخان ما يحمي"),
 ("electrical","فيش"),("electrical","طبلون"),("electrical","قاطع"),("electrical","تماس"),("electrical","electrician"),("electrical","electrical"),
 ("out of scope: drains (C-10 website-only)","تسليك"),("out of scope: drains (C-10 website-only)","التسليك"),("out of scope: drains (C-10 website-only)","انسداد"),
 ("out of scope: drains (C-10 website-only)","مجاري"),("out of scope: drains (C-10 website-only)","المجاري"),("out of scope: drains (C-10 website-only)","بيارة"),
 ("out of scope: drains (C-10 website-only)","بيارات"),("out of scope: drains (C-10 website-only)","بالوعة"),("out of scope: drains (C-10 website-only)","شفط"),
 ("out of scope: hidden leaks","كشف تسربات"),("out of scope: hidden leaks","كشف تسريب"),("out of scope: hidden leaks","تسربات مخفية"),("out of scope: hidden leaks","جهاز كشف"),
 ("out of scope: hidden leaks","تسربات الخزان"),("out of scope: concealed cistern not promised (R6)","سيفون مخفي"),("out of scope: concealed cistern not promised (R6)","كرسي معلق"),
 ("out of scope: install / gas / tanks","تركيب سخان"),("out of scope: install / gas / tanks","سخان غاز"),("out of scope: install / gas / tanks","غاز"),
 ("out of scope: install / gas / tanks","خزان"),("out of scope: install / gas / tanks","تنظيف خزانات"),("out of scope: install / gas / tanks","مسابح"),
 ("out of scope: install / gas / tanks","تأسيس"),("out of scope: install / gas / tanks","تاسيس"),("out of scope: install / gas / tanks","تمديدات"),("out of scope: install / gas / tanks","مضخة"),("out of scope: install / gas / tanks","غطاس"),
 ("jobs","وظائف"),("jobs","وظيفة"),("jobs","توظيف"),("jobs","راتب"),("jobs","مطلوب سباك"),("jobs","jobs"),("jobs","job"),
 ("training","دورة سباكة"),("training","دورات"),("training","تدريب"),("training","كورس"),("training","تعلم"),("training","course"),
 ("DIY","كيف"),("DIY","طريقة"),("DIY","طريقه"),("DIY","بنفسك"),("DIY","بنفسي"),("DIY","شرح"),("DIY","يوتيوب"),("DIY","how to"),
 ("shopping","سعر خلاط"),("shopping","اسعار خلاطات"),("shopping","اسعار سخانات"),("shopping","محل ادوات صحية"),("shopping","قطع غيار"),("shopping","بيع"),("shopping","شراء"),("shopping","امازون"),("shopping","حراج"),
 ("free","مجاني"),("free","ببلاش"),
 ("other cities","جدة"),("other cities","الدمام"),("other cities","الخبر"),("other cities","مكة"),("other cities","المدينة المنورة"),("other cities","الخرج"),
]
bad=0
def chk(t,lim):
    global bad
    n=len(t)
    if n>lim: bad+=1
    return n, ("ok" if n<=lim else "OVER")
rows=[["final_url",0,FINAL,"","","","",""]]
print("HEADLINES (<=30)")
for i,(t,pin,note) in enumerate(H,1):
    n,s=chk(t,30); print(f"H{i:02d} {n:2d} {s}  {t}"); rows.append(["headline",i,t,n,30,pin,"",note])
print("DESCRIPTIONS (<=90)")
for i,t in enumerate(D,1):
    n,s=chk(t,90); print(f"D{i} {n:2d} {s}  {t}"); rows.append(["description",i,t,n,90,"","",""])
print("SITELINKS (text<=25, lines<=35)")
for i,(t,a,b,u) in enumerate(S,1):
    for kind,x,l in (("sitelink",t,25),("sitelink_desc1",a,35),("sitelink_desc2",b,35)):
        n,s=chk(x,l); print(f"S{i} {n:2d}/{l} {s}  {x}"); rows.append([kind,i,x,n,l,"",u,""])
print("CALLOUTS (<=25)")
for i,t in enumerate(C,1):
    n,s=chk(t,25); print(f"C{i} {n:2d} {s}  {t}"); rows.append(["callout",i,t,n,25,"","",""])
for i,t in enumerate(P,1):
    n,s=chk(t,15); print(f"Path{i} {n:2d}/15 {s} {t}"); rows.append(["path",i,t,n,15,"","",""])
for i,t in enumerate(K,1): rows.append(["keyword",i,t,"","","","",""])
for i,(why,t) in enumerate(NEG,1): rows.append(["negative_phrase",i,t,"","","","",why])
print(f"keywords {len(K)}, negatives {len(NEG)}")
# Ad text must not carry these (negatives and notes may).
banned=["الدفع بعد","تقسيط","تابي","تمارا","كهرب","ضمان","24 ساعة","٢٤ ساعة","أفضل","بيت بدون تعليمات","ريال","249","٢٤٩","تسليك","مخفي","طوارئ","فوري"]
for r in rows:
    if r[0] in ("headline","description","sitelink","sitelink_desc1","sitelink_desc2","callout","path"):
        for w in banned:
            if w in r[2]: print("BANNED",w,r[2]); bad+=1
if len(sys.argv)>1:
    with open(sys.argv[1],"w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f); w.writerow(["asset_type","n","text","chars","limit","pin","final_url","note"]); w.writerows(rows)
print("problems:",bad)
