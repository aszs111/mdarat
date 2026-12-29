# أحكام الألباني على السنن الأربع، ونظائر أحاديث المسند والموطأ والدارمي
import json,re,collections,sys,glob,pickle
from parse_norm import norm
R='../';FZ='build/hadith-api/'
BK=['البخاري','مسلم','أبو داود','الترمذي','النسائي','ابن ماجه','أحمد','مالك','الدارمي']
def ours(b):
    out=[]
    for i in range(len(glob.glob(f'{R}t/{b}-*.json'))): out+=json.load(open(f'{R}t/{b}-{i}.json'))
    return out
ST=re.compile(r'صلي الله عليه وسلم|رضي الله (?:تعالي )?(?:عنهما|عنها|عنهم|عنه)|عليه السلام')
def nz(s):
    s=re.sub('[\u200e\u200f]','',s); s=ST.sub(' ',norm(s)); s=s.replace('اسمعيل','اسماعيل').replace('اسحق','اسحاق')
    s=re.sub(r'(?<!\S)و (?=\S)','و',s)
    return re.sub(r'[^ء-ي ]',' ',s).split()
def gr(w,k=3): return {' '.join(w[i:i+k]) for i in range(len(w)-k+1)} or {' '.join(w)}
INFO=json.load(open(FZ+'info.json'))
KEY={2:'abudawud',3:'tirmidhi',4:'nasai',5:'ibnmajah'}
def run():
    MAP={}
    for b,k in KEY.items():
        A=[gr(nz(x)) for x in ours(b)]
        T=json.load(open(f'{FZ}editions/ara-{k}.json'))['hadiths']; H={h['hadithnumber']:h for h in INFO[k]['hadiths']}
        B=[(h['hadithnumber'],gr(nz(h['text'])),h) for h in T if h['text'].strip()]
        inv=collections.defaultdict(list)
        for i,a in enumerate(A):
            for g in a: inv[g].append(i)
        r=len(A)/len(B);res=collections.defaultdict(list);un=[];last=0
        cand=[]
        for j,(n,g,h) in enumerate(B):
            C=collections.Counter()
            for x in g:
                L=inv.get(x,())
                if len(L)<200:
                    for i in L: C[i]+=1
            best=[]
            for i,c in C.most_common(12):
                m=len(g&A[i]); s=m/len(g); jac=m/len(g|A[i]); best.append((s-.0,jac,i))
            cand.append(best)
        # محاذاة متصاعدة: موضع متوقع من الجيران الواثقين
        anc=[]
        for j,b_ in enumerate(cand):
            if b_:
                t=sorted(b_,key=lambda z:-z[1]); 
                if t[0][1]>.8 and (len(t)<2 or t[0][1]-t[1][1]>.2): anc.append((j,t[0][2]))
        # أطول سلسلة متصاعدة
        import bisect
        d=[];pos=[];prev=[-1]*len(anc)
        for q,(j,i) in enumerate(anc):
            z=bisect.bisect_right(d,i)
            if z==len(d): d.append(i);pos.append(q)
            else: d[z]=i;pos[z]=q
            prev[q]=pos[z-1] if z else -1
        ch=[];q=pos[-1]
        while q>=0: ch.append(anc[q]);q=prev[q]
        ch=ch[::-1];js=[x for x,_ in ch]
        for j,(n,g,h) in enumerate(B):
            q=bisect.bisect_right(js,j)-1
            lo=ch[q][1] if q>=0 else 0; hi=ch[q+1][1] if q+1<len(ch) else len(A)-1
            t=[(s*.5+jc*.5-(0 if lo-1<=i<=hi+1 else .25),s,jc,i) for s,jc,i in cand[j]]
            t.sort(reverse=True)
            if t and t[0][0]>=.5 and t[0][1]>=.6: res[t[0][3]].append((n,round(t[0][1],2),round(t[0][2],2)))
            else: un.append(n)
        MAP[b]={i:v for i,v in res.items()}
        cov=len(res);print(BK[b],'أحاديثنا',len(A),'عندهم',len(B),'مغطى',cov,f'{cov/len(A):.1%}','غير مطابق عندهم',len(un),'مرساة',len(anc),'متصاعدة',len(ch),'متعدد',sum(len(v)>1 for v in res.values()))
    pickle.dump(MAP,open('build/albmap.pkl','wb'))
run()
M=pickle.load(open('build/albmap.pkl','rb'))
g_={b:{h['hadithnumber']:next((x['grade'] for x in h['grades'] if 'lban' in x['name']),None) for h in INFO[k]['hadiths']} for b,k in KEY.items()}
NM=json.load(open(R+'names.json'));CH=json.load(open(R+'chains.json'));RF=json.load(open(R+'refs.json'))
CO={}
for c,r in zip(CH,RF):
    s=c[-1]
    if s>=0 and NM[s][1]==1:
        for n in r: CO[c[1],n]=s
AN=re.compile(r'(?<!\S)(?:حدثنا|حدثني|اخبرنا|اخبرني|انبانا|ثنا|عن|سمعت|حدثه|اخبره)(?!\S)')
def matn(x):
    t=' '.join(nz(re.sub(r'\s+',' ',x)))
    raw=norm(re.sub('[\u200e\u200f]','',x)); m=re.search(r'رسول الله|(?<!\S)النبي(?!\S)|نبي الله',t)
    if not m: return []
    # من أول ذكر للنبي: إن سبقه كلام من الصحابي بعد آخر أداة رواية فأدخله
    p=t[:m.start()]; last=[q.end() for q in AN.finditer(p)]
    k=last[-1] if last else 0
    w=t[k:].split(); w=[z for z in w if z not in('قال','ان','رسول','الله','النبي','انه','قالت','عن','وسلم')]
    w=w[2:] if len(w)>10 else w
    j=next((i for i,z in enumerate(w) if z=='ابو' and i+1<len(w) and w[i+1] in('عيسي','داود','عبد')),None)
    if j and j>5: w=w[:j]
    return w
def build():
    D={}
    for b in range(9): D[b]=[matn(x) for x in ours(b)]
    src=[(b,i) for b in(0,1,2,3,4,5) for i in range(len(D[b])) if len(D[b][i])>=5]
    G={s:gr(D[s[0]][s[1]],2) for s in src}
    inv=collections.defaultdict(list)
    for s in src:
        for x in G[s]: inv[x].append(s)
    X={}
    for b in(6,7,8):
        for i,w in enumerate(D[b]):
            if len(w)<5: continue
            a=gr(w,2);C=collections.Counter()
            for x in a:
                L=inv.get(x,())
                if len(L)<400:
                    for s in L: C[s]+=1
            c1=CO.get((b,i+1));best=[]
            for s,_ in C.most_common(60):
                if len(D[s[0]][s[1]])>len(w)*1.7 or len(D[s[0]][s[1]])<len(w)*.6: continue
                q=G[s];j=len(a&q)/len(a|q);c2=CO.get((s[0],s[1]+1))
                if c1 is None or c2 is None:
                    if j<.8: continue
                    # الصحابي مجهول الضبط: لا يثبت الاتحاد إلا بذكره
                    continue
                elif c1!=c2: continue
                if j>=.6: best.append((round(j,2),s))
            if best: best.sort(key=lambda z:-z[0]);X[b,i]=best
        n=len(D[b]);k=sum(1 for z in X if z[0]==b);print(BK[b],n,'له نظير',k,f'{k/n:.0%}','في الصحيحين',sum(1 for z,v in X.items() if z[0]==b and any(s[0]<2 for _,s in v)))
    return D,X

TR={'Very':'','Daif':'ضعيف','Sahih':'صحيح','Hasan':'حسن','Isnaad':'الإسناد','Sanad':'السند','Shadh':'شاذ','Munkar':'منكر','Maqtu':'مقطوع','Muquf':'موقوف','Mauquf':'موقوف','Mursal':'مرسل','Mawdu':'موضوع','Mutawatir':'متواتر','Matn':'المتن','Hadith':'','Lighairihi':'لغيره'}
SP={'Hasan Sahih':'حسن صحيح','Very Daif':'ضعيف جدًا','Very Daif Isnaad':'ضعيف الإسناد جدًا','Sanad Daif':'ضعيف السند','Isnaad Malool':'معلول الإسناد','Munkar Daif':'ضعيف منكر','Hasan Sahih Isnaad':'حسن صحيح الإسناد'}
def ar(g): return SP.get(g) or ' '.join(TR[t] for t in g.split() if TR[t])
def cls(g):
    if 'Very' in g or 'Mawdu' in g: return 4
    if any(t in g for t in('Daif','Shadh','Munkar','Malool')): return 3
    if 'Sahih' in g: return 1
    if 'Hasan' in g: return 2
    return 0
D,X=build()
gl=sorted({g for b in g_ for g in g_[b].values() if g});GI={g:i for i,g in enumerate(gl)}
S={}
for b in KEY:
    A=[]
    for i in range(len(D[b])):
        e=[]
        for n,_,_ in sorted(M[b].get(i,[])):
            g=g_[b].get(n)
            if g and [int(n),GI[g]] not in e: e+=[[int(n),GI[g]]]
        A.append([z for q in e for z in q])
    S[b]=A;print(BK[b],'بحكم',sum(map(bool,A)),'من',len(A))
N={}
for (b,i),v in X.items():
    seen=set();e=[]
    for _,(sb,si) in v:
        if sb in seen: continue
        if sb>1 and not S[sb][si]: continue
        seen.add(sb);e+=[sb,si+1]
    if e: N.setdefault(b,{})[i+1]=e
print('نظائر',{BK[b]:len(v) for b,v in N.items()})
json.dump({'l':[[ar(g),cls(g)] for g in gl],'s':S,'x':N},open(R+'grades.json','w'),ensure_ascii=False,separators=(',',':'))
print([(g,ar(g),cls(g)) for g in gl])
