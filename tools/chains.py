import csv,re,glob,collections,pickle,sys
sys.path.insert(0,'.')
from parse_norm import norm
from nine import B,F
V='حدثنا|حدثني|حدثناه|حدثنيه|حدثه|حدثهم|حدثته|حدثتني|حدثتنا|حدثك|اخبرنا|اخبرني|اخبرناه|اخبره|اخبرته|اخبرهم|اخبرتني|اخبرتنا|انبانا|انباني|انباه|انا|ثنا|سمعت|سمع|سمعه|عن|وعن|سمعا|سمعنا|وحدثنا|وحدثني|واخبرنا|واخبرني'
SP=re.compile(r'(?<!\S)(?:'+V+r')(?!\S)')
CUT=re.compile(r'(?<!\S)(?:قال|قالت|قالا|قالوا|وقال|انه|انها|يقول|تقول|يعني|يعنيان|كلاهما|جميعا|ان|يحدث|وهو|ح|كلهم|رفعه|ذكر|زعم|وكان|كان|صاحب|هذا|بهذا|رضي|املا|قراه|كلاهما|في|من|فيما|وهذا|واللفظ|المعني|ايضا|قراءه|يرفعه|روايه|يبلغ|عليه|به|قرات|علي مالك|زوج|ام المومنين|لفظه|بن مالك الاشجعي)(?!\S).*')
CH=[]
for b,k in B.items():
    f=[x for x in F if k in x][0]
    for r in csv.reader(open(f,encoding='utf-8-sig')):
        t=norm(r[-1]); m0=re.search(r'رسول الله|(?<!\S)النبي(?!\S)|نبي الله',t)
        if not m0: continue
        s=re.sub(r'[،:.\-"؛]',' ',t[:min(m0.start(),1100)]); s=re.sub(r'\s+',' ',s)
        s=re.sub(r'(?<!\S)(?:رضي الله (?:عنه|عنها|عنهما|عنهم|تعالي عنه)|رحمه الله)(?!\S)','',s)
        if ' ح ' in s: s=s[s.rindex(' ح ')+3:]
        ps=SP.split(s)[1:]; c=[]
        for p in ps:
            q=CUT.sub('',p.strip()).strip()
            if 2<len(q)<70: c.append(q)
            elif c and len(p.split())>9: break
        c=[re.sub(r'\s+',' ',x) for x in c]
        if len(c)>=3: CH.append((b,c,t[:330]))
pickle.dump(CH,open('build/ch.pkl','wb'))
print(len(CH),collections.Counter(len(c) for _,c,_ in CH).most_common(9))
C=collections.Counter(x for _,c,_ in CH for x in c);L=collections.Counter(c[-1] for _,c,_ in CH)
print(' | '.join(f'{a} {n}' for a,n in C.most_common(330)))
print('=== آخر السلسلة');print(' | '.join(f'{a} {n}' for a,n in L.most_common(90)))
for a in('سفيان','حماد','هشام','يحيي','محمد','سعيد','عبد الله','عبد الرحمن','عمرو','يونس','سليمان','اسماعيل','ابيه','جده','يزيد','خالد','عبيد الله','اسحاق','جرير','الحسن'):
    st=collections.Counter();te=collections.Counter()
    for _,c,_ in CH:
        for i,x in enumerate(c):
            if x==a:
                if i: st[c[i-1]]+=1
                if i+1<len(c): te[c[i+1]]+=1
    print('##',a,'عنه',st.most_common(12),'عن',te.most_common(12))
