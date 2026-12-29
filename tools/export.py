import pickle,json,collections
O,N,LV,SM=pickle.load(open('build/res.pkl','rb'))
BK=['البخاري','مسلم','أبو داود','الترمذي','النسائي','ابن ماجه','أحمد','مالك','الدارمي']
nm=sorted([n for n,k in N.items() if k>=12],key=lambda n:(LV[n],-N[n])); ID={n:i for i,n in enumerate(nm)}
C=collections.Counter()
for (b,r),k in O.items():
    x=[]
    for z in r:
        i=ID.get(z,-1)
        if i==-1 and x and x[-1]==-1: continue
        x.append(i)
    if sum(i>=0 for i in x)<2: continue
    C[(BK.index(b),*x)]+=k
json.dump([[n,LV[n]] for n in nm],open('../names.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump([[k,*r] for r,k in C.most_common()],open('../chains.json','w'),separators=(',',':'))
print(len(nm),len(C),sum(C.values()))
tot=sum(len(r) for _,_,r,_ in SM);print('نسبة غير المضبوط',1-sum(x is not None for _,_,r,_ in SM for x in r)/tot)
M=collections.Counter()
for (b,*x),k in C.items():
    for i in set(x):
        if i>=0: M[nm[i]]+=k
print([(n,M[n]) for n in ['الزهري','شعبة','قتادة','مالك','سفيان الثوري','الأعمش','سفيان بن عيينة','حماد بن سلمة']])
