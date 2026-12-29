import csv,glob,sys,re,json,os,pickle,shutil,collections;sys.path.insert(0,'.');sys.path.insert(0,'nahr')
csv.field_size_limit(10**9)
from nine import B,F
from parse_norm import norm
BK=['البخاري','مسلم','أبو داود','الترمذي','النسائي','ابن ماجه','أحمد','مالك','الدارمي'];SH=600
shutil.rmtree('../t',ignore_errors=True);os.makedirs('../t')
z=lambda s:re.sub(r'\W','',norm(s)); nf=0;tot=0;bad=[]
TX={}
for bi,b in enumerate(BK):
    f=[x for x in F if B[b] in x][0]; g=[x for x in glob.glob(f.rsplit('/',1)[0]+'/*') if 'mushak' in x][0]
    A=list(csv.reader(open(f,encoding='utf-8-sig')));M=list(csv.reader(open(g,encoding='utf-8-sig')));out=[];df=0
    for i,(x,y) in enumerate(zip(A,M)):
        assert int(x[0])==int(y[0])==i+1
        s=y[1]
        if z(s)!=z(x[-1]):
            df+=1
            if len(bad)<4: bad.append((b,i+1,s[-90:],x[-1][-90:]))
            if abs(len(z(s))-len(z(x[-1])))>12: s=x[-1]
        s=re.sub('[\u200e\u200f\ufeff]','',s); s=re.sub(r'\s+',' ',s).strip(); s=re.sub(r' ([،:.؛؟])',r'\1',s); s=re.sub(r'(?<!\S)و (?=\S)','و',s)
        s=re.sub(r'(?<!\S)(وَ) (?=\S)',r'\1',s)
        out.append(s)
    TX[b]=out
    for k in range(0,len(out),SH):
        p=f'../t/{bi}-{k//SH}.json';json.dump(out[k:k+SH],open(p,'w'),ensure_ascii=False,separators=(',',':'));nf+=1;tot+=os.path.getsize(p)
    print(b,len(out),'اختلاف',df)
print(nf,tot//1024,'KB',max(os.path.getsize(x) for x in glob.glob('../t/*'))//1024);print(bad)
# أرقام الأحاديث لكل سلسلة بمطابقة ترتيب المحلل
import io,contextlib
src=open('chains.py').read().split("pickle.dump")[0].replace("CH.append((b,c,t[:330]))","CH.append((b,c,t[:330]));NU.append(int(r[0]))").replace("CH=[]","CH=[];NU=[]")
d={};exec(src,d); assert d['CH']==pickle.load(open('build/ch.pkl','rb'))
import resolve as res2
IDX=[i for i,(b,c,t) in enumerate(res2.CH) if res2.res(b,c,t)[1]]
SM=res2.SM; assert len(IDX)==len(SM)
nm=json.load(open('../names.json'));ID={n:i for i,(n,l) in enumerate(nm)}
G=collections.defaultdict(list)
for i,(b,c,r,t) in zip(IDX,SM):
    x=[]
    for q in r:
        v=ID.get(q,-1)
        if v==-1 and x and x[-1]==-1: continue
        x.append(v)
    if sum(v>=0 for v in x)<2: continue
    G[(BK.index(b),*x)].append(d['NU'][i])
O=json.load(open('../chains.json')); 
R=[sorted(G[tuple(o[1:])]) for o in O]; assert all(len(a)==o[0] for a,o in zip(R,O)); assert len(G)==len(O)
json.dump(R,open('../refs.json','w'),separators=(',',':'));print('refs',os.path.getsize('../refs.json')//1024,sum(map(len,R)))
import random;random.seed(5)
for k in random.sample(range(len(O)),6): print(BK[O[k][1]],R[k][0],[nm[v][0] if v>=0 else '…' for v in O[k][2:]],'\n   ',TX[BK[O[k][1]]][R[k][0]-1][:260])
