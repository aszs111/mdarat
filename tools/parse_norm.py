import re
dia=re.compile('[\u064b-\u0652\u0670\u0640]')
def norm(t):
    t=dia.sub('',t); t=re.sub('[أإآٱ]','ا',t)
    for a,b in ('ىي','یي','کك','ةه','ؤو','ئي'): t=t.replace(a,b)
    return re.sub(r'\s+',' ',t.replace('ء',''))
