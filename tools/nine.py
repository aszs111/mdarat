import csv,glob
csv.field_size_limit(10**9)
B={'مالك':'maliks_muwataa','أحمد':'musnad_ahmad','البخاري':'sahih_al-b','مسلم':'sahih_mus','أبو داود':'sunan_abu','الدارمي':'sunan_al-d','النسائي':'sunan_al-n','الترمذي':'sunan_al-t','ابن ماجه':'sunan_ibn'}
F=glob.glob('build/ohd/*/*_ahadith.utf8.csv')
