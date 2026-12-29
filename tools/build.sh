#!/usr/bin/env bash
# يعيد بناء بيانات الصفحة من نصوص الكتب التسعة
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
[ -d build/ohd ] || git clone --depth 1 https://github.com/mhashim6/Open-Hadith-Data build/ohd
export NMAX=640
python3 chains.py  > build/chains.log   # استخراج الأسانيد
python3 resolve.py > build/resolve.log  # تمييز الرواة
python3 export.py                       # names.json و chains.json
python3 texts.py                        # t/ و refs.json
[ -d build/hadith-api ] || { git clone --depth 1 --filter=blob:none --no-checkout https://github.com/fawazahmed0/hadith-api build/hadith-api
  git -C build/hadith-api checkout HEAD -- info.json editions/ara-{abudawud,tirmidhi,nasai,ibnmajah}.json; }
python3 grades.py                       # grades.json
python3 version.py                      # ختم نسخة العمل دون اتصال
