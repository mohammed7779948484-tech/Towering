# Writes search-ads.csv and prints character counts. Run from the workspace root:
#   python3 -I design/day-05/_count_ads.py design/day-05/search-ads.csv
import csv, sys
H = [
 ("زيارة صيانة للبيت بـ249 ريال","1","keep: live pinned H1"),
 ("249 ريال شامل الضريبة","","new: live says «الضريبة مشمولة في السعر»"),
 ("حتى 3 إصلاحات صغيرة بزيارة","","close to live"),
 ("غسيل حتى 4 مكيفات سبليت","","same as live"),
 ("فحص ظاهري للسباكة والسخان","","from live descriptions"),
 ("تقرير بالصور على واتساب","","close to live"),
 ("داخل مدينة الرياض فقط","","live says «داخل الرياض فقط»: city wording is stricter"),
 ("القطع بموافقتك المكتوبة","","new: adds «المكتوبة»"),
 ("الحجز يقفل الخميس 7 يناير","","new: owner end date"),
 ("عرض الشتاء لأول 30 بيت","","same as live"),
 ("نؤكد المشمول من صورك قبل نجيك","","new phrasing of scope-first"),
 ("صيانة منزل بالرياض","","theme: صيانة منزل الرياض"),
 ("سباك الرياض للأعطال الصغيرة","","theme: سباك الرياض (live plumbing H2)"),
 ("صيانة مكيفات سبليت بالرياض","","theme: صيانة مكيفات سبليت"),
 ("بدون اشتراك سنوي","","page promise; in live plumbing/ac ads"),
]
D = [
 "زيارة وحدة: حتى 3 إصلاحات صغيرة، غسيل حتى 4 مكيفات سبليت، وفحص ظاهري للسباكة والسخان.",
 "249 ريال شامل الضريبة، داخل مدينة الرياض فقط. الحجز يقفل الخميس 7 يناير أو بأول 30 بيت.",
 "خلاط، سيفون، ليّ شطاف أو دش، مفصلة أو مقبض باب: حتى 3 منها بحد 45 دقيقة. ويوصلك تقرير.",
 "القطع منفصلة وما تنركّب إلا بموافقتك المكتوبة وبفاتورة المحل. أرسل صورك واسم حيك واتساب.",
]
S = [  # sitelink text <=25, desc1/desc2 <=35, url
 ("وش تشمل الزيارة؟","3 إصلاحات وغسيل حتى 4 مكيفات","وفحص ظاهري وتقرير بالصور","https://towering.sa/winter249/"),
 ("خدمات السباكة","خلاط وسيفون وشطاف وتسريب ظاهر","نتفق على الشغل وسعره قبل نبدأ","https://towering.sa/plumbing-services/"),
 ("صيانة المكيفات","غسيل وتنظيف المكيفات السبليت","نؤكد العدد والنوع من صورك","https://towering.sa/ac-maintenance-services/"),
 ("تواصل معنا","نرد عربي وEnglish","أرسل صورك واسم حيك واتساب","https://towering.sa/contact-us/"),
]
C = ["249 شامل الضريبة","داخل مدينة الرياض","القطع بموافقتك المكتوبة","تقرير بالصور على واتساب","زيارة واحدة لكل بيت","بدون اشتراك سنوي","نرد عربي وEnglish","الحجز يقفل 7 يناير"]
P = ("عرض-الشتاء","الرياض")
bad=0
def chk(kind,t,lim):
    global bad
    n=len(t); ok=n<=lim
    if not ok: bad+=1
    return n,ok
rows=[]
print("HEADLINES (<=30)")
for i,(t,pin,note) in enumerate(H,1):
    n,ok=chk("H",t,30); print(f"H{i:02d} {n:2d} {'ok' if ok else 'OVER'}  {t}")
    rows.append(["headline",i,t,n,30,pin,"",note])
print("DESCRIPTIONS (<=90)")
for i,t in enumerate(D,1):
    n,ok=chk("D",t,90); print(f"D{i} {n:2d} {'ok' if ok else 'OVER'}  {t}")
    rows.append(["description",i,t,n,90,"","",""])
print("SITELINKS (text<=25, lines<=35)")
for i,(t,a,b,u) in enumerate(S,1):
    for x,l in ((t,25),(a,35),(b,35)):
        n,ok=chk("S",x,l); print(f"S{i} {n:2d}/{l} {'ok' if ok else 'OVER'}  {x}")
    rows.append(["sitelink",i,t,len(t),25,"",u,""])
    rows.append(["sitelink_desc1",i,a,len(a),35,"",u,""])
    rows.append(["sitelink_desc2",i,b,len(b),35,"",u,""])
print("CALLOUTS (<=25)")
for i,t in enumerate(C,1):
    n,ok=chk("C",t,25); print(f"C{i} {n:2d} {'ok' if ok else 'OVER'}  {t}")
    rows.append(["callout",i,t,n,25,"","",""])
for i,t in enumerate(P,1):
    n,ok=chk("P",t,15); print(f"Path{i} {n:2d}/15 {'ok' if ok else 'OVER'} {t}")
    rows.append(["path",i,t,n,15,"","",""])
rows.insert(0,["final_url",0,"https://towering.sa/winter249/","","","","",""])
banned=["الدفع بعد","تابي","تمارا","كهرب","ضمان","24 ساعة","٢٤ ساعة","أفضل","بيت بدون تعليمات"]
for r in rows:
    for w in banned:
        if w in str(r[2]): print("BANNED",w,r[2]); bad+=1
if len(sys.argv)>1:
    with open(sys.argv[1],"w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f); w.writerow(["asset_type","n","text","chars","limit","pin","final_url","reconcile_note"]); w.writerows(rows)
print("problems:",bad)
