# يختم sw.js ببصمة الملفات، فيصل التحديث إلى من ثبّت التطبيق. شغّله قبل كل رفع
import hashlib,re,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
h=hashlib.sha256()
s=open('sw.js',encoding='utf-8').read();s0=re.sub(r"const V='[^']*'","const V=''",s);h.update(s0.encode())
for f in ['index.html','manifest.webmanifest','icon.svg','icons/192.png','names.json','chains.json','refs.json','grades.json']: h.update(open(f,'rb').read())
v=h.hexdigest()[:10];open('sw.js','w',encoding='utf-8').write(re.sub(r"const V='[^']*'","const V='%s'"%v,s));print(v)
