# Day 19, Google search set 3: facility maintenance contracts (MNT-01). Writes search-ads.csv and prints character counts.
# Run from the workspace root:  python3 -I design/day-19/_count_ads.py design/day-19/search-ads.csv
# Counts are Python len() (Unicode code points). No price, no standby emergency teams (W-14), nothing electrical (R5).
import csv, sys
FINAL = "https://towering.sa/facility-maintenance/"
H = [  # (text, pin, note)
 ("شركة صيانة مباني بالرياض","","theme «شركة صيانة مباني الرياض»"),
 ("عقود صيانة لمجمعات سكنية","","theme «عقود صيانة مجمعات سكنية»"),
 ("صيانة مكاتب ومنشآت بالرياض","","theme «صيانة مكاتب ومنشآت»"),
 ("عقد صيانة على مقاس منشأتك","","brochure p.7: contract designed for each facility"),
 ("زيارات بجدول يناسب تشغيلكم","","brochure p.7: scheduled around operating hours"),
 ("نسجّل الملاحظات ونتابعها","","page: observations recorded and followed up"),
 ("أي شغل زيادة نشرحه قبل نبدأ","","page: extra work explained before execution"),
 ("ما يتنفذ شي زايد إلا بموافقتكم","","page: client approves extras first"),
 ("صيانة وقائية بزيارات مجدولة","","brochure p.7: preventive programmes"),
 ("تكييف وسباكة وتشطيبات خفيفة","","systems we may name (electrical left out, R5)"),
 ("اطلب عرض سعر لشركتك","","site CTA wording"),
 ("للمجمعات والمكاتب والفنادق","","customer types on page"),
 ("عقد صيانة مجمع سكني بالرياض","","theme variant"),
 ("فحوصات موثقة ضمن العقد","","page: inspections documented; no formal report promised"),
 ("تاورينج ستراكشر","","brand, as in live ads"),
]
D = [
 "عقد صيانة دوري لمبناك بالرياض: نحدد الأنظمة المشمولة وعدد الزيارات قبل ما يبدأ العقد.",
 "نرتب الزيارات حول ساعات تشغيلكم، ونسجّل الملاحظات والأعطال ونتابعها معكم بعد كل زيارة.",
 "أي إصلاح أو قطع خارج نطاق العقد نشرحها ونسعّرها لكم أول، وما تتنفذ إلا بعد موافقتكم.",
 "للمجمعات السكنية والمكاتب والفنادق وشركات إدارة الأملاك. اطلب عرض سعر لشركتك واتساب.",
]
S = [  # sitelink text <=25, desc1/desc2 <=35, url (each a different page from the final URL)
 ("صيانة السباكة","خلاطات وسخانات وتسريب ظاهر","حسب نطاق العقد المتفق عليه","https://towering.sa/plumbing-services/"),
 ("صيانة المكيفات","فحص وتنظيف المكيفات حسب النوع","بزيارات مجدولة ضمن العقد","https://towering.sa/ac-maintenance-services/"),
 ("تنظيف الأرضيات والزجاج","جلي الرخام وتنظيف الزجاج","نتفق على النطاق قبل نبدأ","https://towering.sa/floor-glass-cleaning/"),
 ("تواصل معنا","اطلب عرض سعر لشركتك","نرد عربي وEnglish","https://towering.sa/contact-us/"),
]
C = ["جدول زيارات متفق عليه","حول ساعات التشغيل","ملاحظات مسجّلة ومتابعة","الإضافات بموافقتكم أول","عقد حسب نوع المنشأة","داخل مدينة الرياض","نرد عربي وEnglish"]
P = ("صيانة-المنشآت","الرياض")
# Suggested keywords: [x]=exact, "x"=phrase.
K = ['"شركة صيانة مباني الرياض"','"شركة صيانة مباني بالرياض"','[شركة صيانة مباني]','"صيانة مباني الرياض"',
     '"عقود صيانة مجمعات سكنية"','"عقد صيانة مجمع سكني"','"صيانة مجمعات سكنية الرياض"','"صيانة كمباوند الرياض"',
     '"صيانة مكاتب الرياض"','"صيانة مكاتب ومنشآت"','"صيانة منشآت الرياض"','"شركة صيانة منشآت"','"عقد صيانة دورية"',
     '"صيانة وقائية للمباني"','"صيانة وتشغيل المنشآت"','"facility maintenance riyadh"','"building maintenance company riyadh"',
     '"compound maintenance riyadh"']
NEG = [
 ("electrical (R5)","كهرباء"),("electrical (R5)","كهربائي"),("electrical (R5)","كهربا"),("electrical (R5)","كهربائية"),("electrical (R5)","electrical"),("electrical (R5)","electrician"),
 ("electrical (R5)","مولد"),("electrical (R5)","مولدات"),("electrical (R5)","محولات"),("electrical (R5)","طبلون"),("electrical (R5)","لوحات توزيع"),
 ("not offered","مصاعد"),("not offered","مصعد"),("not offered","elevator"),("not offered","انذار حريق"),("not offered","إنذار حريق"),("not offered","مكافحة حريق"),
 ("not offered","fire alarm"),("not offered","كاميرات"),("not offered","مراقبة"),("not offered","مكافحة حشرات"),("not offered","نظافة يومية"),("not offered","عمالة"),
 ("no standby emergency teams (W-14)","طوارئ"),("no standby emergency teams (W-14)","24 ساعة"),("no standby emergency teams (W-14)","emergency"),
 ("jobs","وظائف"),("jobs","وظيفة"),("jobs","توظيف"),("jobs","راتب"),("jobs","مهندس صيانة"),("jobs","مشرف صيانة"),("jobs","فني صيانة مطلوب"),("jobs","jobs"),("jobs","job"),("jobs","vacancy"),("jobs","careers"),
 ("training","دورة"),("training","دورات"),("training","تدريب"),("training","كورس"),("training","شهادة"),("training","course"),("training","certification"),
 ("templates / research","نموذج عقد"),("templates / research","صيغة عقد"),("templates / research","نموذج"),("templates / research","pdf"),("templates / research","word"),
 ("templates / research","بحث"),("templates / research","تعريف"),("templates / research","ما هي"),
 ("software","برنامج صيانة"),("software","نظام إدارة الصيانة"),("software","cmms"),("software","software"),
 ("other cities","جدة"),("other cities","الدمام"),("other cities","الخبر"),("other cities","مكة"),("other cities","المدينة المنورة"),("other cities","dubai"),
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
banned=["الدفع بعد","تقسيط","تابي","تمارا","كهرب","ضمان","24 ساعة","٢٤ ساعة","أفضل","بيت بدون تعليمات","ريال","249","٢٤٩","طوارئ","فوري","متأهب","مستشفى"]
for r in rows:
    if r[0] in ("headline","description","sitelink","sitelink_desc1","sitelink_desc2","callout","path"):
        for w in banned:
            if w in r[2]: print("BANNED",w,r[2]); bad+=1
if len(sys.argv)>1:
    with open(sys.argv[1],"w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f); w.writerow(["asset_type","n","text","chars","limit","pin","final_url","note"]); w.writerows(rows)
print("problems:",bad)
