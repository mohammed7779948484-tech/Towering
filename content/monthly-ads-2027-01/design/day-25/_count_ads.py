# Day 25, Google search set 4: marble polishing + glass cleaning before Ramadan (MNT-06). Writes search-ads.csv and prints counts.
# Run from the workspace root:  python3 -I design/day-25/_count_ads.py design/day-25/search-ads.csv
# Counts are Python len() (Unicode code points). No price, no 249, nothing electrical, no guarantee, no "best".
import csv, sys
FINAL = "https://towering.sa/floor-glass-cleaning/"
H = [  # (text, pin, note)
 ("جلي وتلميع رخام بالرياض","","theme «جلي وتلميع رخام الرياض»; page: «جلي وتلميع بحسب نوع السطح»"),
 ("تنظيف زجاج وواجهات بالرياض","","theme «تنظيف زجاج وواجهات»; page H1 «تنظيف واجهات زجاج وأرضيات بالرياض»"),
 ("جهّز بيتك قبل رمضان","","theme «صيانة البيت قبل رمضان»"),
 ("رخامك وقزازك قبل العزايم","","before-Ramadan angle, no outcome promised"),
 ("الطريقة حسب نوع الأرضية","","page FAQ: method chosen after the surface type is known"),
 ("نتفق على الشغل وسعره قبل نبدأ","","positioning promise (single-service wording)"),
 ("تلميع رخام وبورسلان","","page scope: marble and porcelain"),
 ("تنظيف قزاز النوافذ والواجهات","","page scope: windows and suitable glass façades"),
 ("معالجة البقع حسب نوع السطح","","page: suitable stains by surface; no 'removes every stain'"),
 ("تنظيف أرضيات داخل البيت وبرّا","","page scope: indoor and outdoor floors"),
 ("إزالة الغبار والرمل الخفيف","","page scope"),
 ("أرسل صورة الأرضية واتساب","","plan CTA"),
 ("للبيوت والمنشآت بالرياض","","page: homes, apartments, facilities, shops"),
 ("نرد عربي وEnglish","","R8"),
 ("تاورينج ستراكشر","","brand, as in live ads"),
]
D = [
 "جلي وتلميع الرخام والبورسلان، وتنظيف النوافذ والواجهات الزجاجية. جهّز بيتك قبل رمضان.",
 "نختار الطريقة حسب نوع السطح وحالته، مو كل أرضية تناسب الجلي. ونتفق على الشغل قبل نبدأ.",
 "السعر حسب نوع السطح والمساحة، ونوضحه لك قبل نبدأ. وأي شغل زيادة يصير بموافقتك.",
 "للبيوت والمنشآت داخل مدينة الرياض. أرسل صورة الأرضية واسم حيّك واتساب، ونرد عربي وEnglish.",
]
S = [  # sitelink text <=25, desc1/desc2 <=35, url (each a different page from the final URL)
 ("صيانة المكيفات","غسيل المكيفات السبليت قبل رمضان","نتفق على العدد والسعر قبل نبدأ","https://towering.sa/ac-maintenance-services/"),
 ("خدمة السباكة","الخلاط والحنفية والسيفون والشطاف","القطع بموافقتك المكتوبة","https://towering.sa/plumbing-services/"),
 ("الأبواب والتشطيب الخفيف","مفصلات وأبواب ولمسات دهان","نشوف الشغل ونتفق عليه أول","https://towering.sa/light-finishing/"),
 ("للمجمعات والمباني","ممرات ومداخل وقزاز الواجهات","اطلب عرض سعر لشركتك","https://towering.sa/facility-maintenance/"),
 ("تواصل معنا","نرد عربي وEnglish","أرسل صورة الأرضية واسم حيك","https://towering.sa/contact-us/"),
]
C = ["الطريقة حسب نوع السطح","نتفق على السعر قبل نبدأ","رخام وبورسلان وقزاز","للبيوت والمنشآت","داخل مدينة الرياض","نرد عربي وEnglish","أرسل صورة الأرضية واتساب","الواجهات حسب الوصول الآمن"]
P = ("تلميع-رخام","الرياض")
K = ['[جلي رخام الرياض]','[تلميع رخام الرياض]','[جلي رخام بالرياض]','"جلي وتلميع رخام"','"جلي رخام"','"تلميع رخام"','"جلي بلاط"',
     '"تلميع بورسلان"','"جلي بورسلان"','"تلميع ارضيات"','"جلي ارضيات"','"تنظيف رخام"','"تنظيف بلاط"','"تنظيف ارضيات الرياض"',
     '"تنظيف زجاج الرياض"','"تنظيف واجهات زجاج"','"تنظيف واجهات زجاجية"','"شركة تنظيف واجهات"','"تنظيف قزاز"','"تنظيف نوافذ"',
     '"تنظيف شبابيك"','"تنظيف رخام قبل رمضان"','"تجهيز البيت لرمضان"','"marble polishing riyadh"','"glass cleaning riyadh"']
NEG = [
 ("electrical (R5)","كهرباء"),("electrical (R5)","كهربائي"),("electrical (R5)","electrician"),
 ("general house cleaning (not this service)","تنظيف منازل"),("general house cleaning (not this service)","تنظيف شقق"),("general house cleaning (not this service)","تنظيف فلل بالساعة"),
 ("general house cleaning (not this service)","بالساعة"),("general house cleaning (not this service)","عاملات"),("general house cleaning (not this service)","عاملة"),
 ("general house cleaning (not this service)","شغالة"),("general house cleaning (not this service)","خادمات"),("general house cleaning (not this service)","تنظيف كنب"),
 ("general house cleaning (not this service)","تنظيف سجاد"),("general house cleaning (not this service)","تنظيف موكيت"),("general house cleaning (not this service)","تنظيف مجالس"),
 ("general house cleaning (not this service)","تنظيف مطابخ"),("general house cleaning (not this service)","تنظيف خزانات"),("general house cleaning (not this service)","مكافحة حشرات"),
 ("general house cleaning (not this service)","رش مبيد"),("general house cleaning (not this service)","تعقيم"),("general house cleaning (not this service)","نقل عفش"),
 ("out of scope: construction waste / after-build (package exclusions)","مخلفات بناء"),("out of scope: construction waste / after-build (package exclusions)","تنظيف بعد البناء"),
 ("out of scope: unsafe high glass","ابراج"),("out of scope: unsafe high glass","ناطحات"),("out of scope: unsafe high glass","حبال"),
 ("marble/tile supply and install","رخام للبيع"),("marble/tile supply and install","محل رخام"),("marble/tile supply and install","مصنع رخام"),("marble/tile supply and install","تركيب رخام"),
 ("marble/tile supply and install","تركيب بلاط"),("marble/tile supply and install","تركيب سيراميك"),("marble/tile supply and install","قص رخام"),("marble/tile supply and install","انواع الرخام"),
 ("marble/tile supply and install","اسعار الرخام"),("marble/tile supply and install","رخام مطابخ"),
 ("glass supply and install","تركيب زجاج"),("glass supply and install","تفصيل زجاج"),("glass supply and install","زجاج سيكوريت"),("glass supply and install","مرايا"),
 ("glass supply and install","تظليل"),("cars","زجاج سيارات"),("cars","سيارة"),("cars","سيارات"),("cars","تلميع سيارات"),
 ("shopping / tools","ماكينة جلي"),("shopping / tools","مكينة جلي"),("shopping / tools","مكينة تلميع"),("shopping / tools","مواد تلميع"),("shopping / tools","ملمع رخام"),
 ("shopping / tools","بيع"),("shopping / tools","شراء"),("shopping / tools","امازون"),("shopping / tools","حراج"),
 ("jobs","وظائف"),("jobs","وظيفة"),("jobs","توظيف"),("jobs","راتب"),("jobs","مطلوب عمال"),("jobs","jobs"),
 ("training","دورة"),("training","دورات"),("training","تدريب"),("training","course"),
 ("DIY","كيف"),("DIY","طريقة"),("DIY","طريقه"),("DIY","بنفسك"),("DIY","بنفسي"),("DIY","شرح"),("DIY","يوتيوب"),("DIY","خلطة"),("DIY","how to"),
 ("Ramadan decor (from «تجهيز البيت لرمضان»)","زينة"),("Ramadan decor (from «تجهيز البيت لرمضان»)","فوانيس"),("Ramadan decor (from «تجهيز البيت لرمضان»)","ديكور"),("Ramadan decor (from «تجهيز البيت لرمضان»)","اضاءة"),("Ramadan decor (from «تجهيز البيت لرمضان»)","مقاضي"),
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
banned=["الدفع بعد","تقسيط","تابي","تمارا","كهرب","ضمان","24 ساعة","٢٤ ساعة","أفضل","الأفضل","بيت بدون تعليمات","ريال","249","٢٤٩","طوارئ","فوري","تقرير","نضمن","يلمع","100%"]
for r in rows:
    if r[0] in ("headline","description","sitelink","sitelink_desc1","sitelink_desc2","callout","path"):
        for w in banned:
            if w in r[2]: print("BANNED",w,r[2]); bad+=1
# a keyword must not also be blocked by a negative
for k in K:
    kk=k.strip('[]"')
    for _,n in NEG:
        if n in kk: print("KEYWORD BLOCKED",k,"by",n); bad+=1
if len(sys.argv)>1:
    with open(sys.argv[1],"w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f); w.writerow(["asset_type","n","text","chars","limit","pin","final_url","note"]); w.writerows(rows)
print("problems:",bad)
