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
