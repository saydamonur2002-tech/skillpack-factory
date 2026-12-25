#!/bin/sh
# kullanım: kur.sh <ad>...   (chain/ içinden) kilitler, hakemi koşar, özet yazar
PY=/home/py312/bin/python
for A in "$@"; do
  $PY fabrika/hat.py kilitle $A /tmp/claude-0/s/829310560760/scratchpad/ods/yaz/$A.py > /dev/null || { echo "KILIT HATASI $A"; continue; }
  $PY fabrika/hat.py hakem $A > /dev/null 2>/tmp/claude-0/s/829310560760/scratchpad/ods/yaz/$A.hakem-err.txt
  $PY -c "
import json,os
h=json.load(open('fabrika/kayit/$A/hukum.json'))
z=(h.get('cli') or {}).get('cikti','')
print('$A', h['karar'], h.get('sayim'), (h.get('cli') or {}).get('pytest'), os.path.getsize('catalog/'+z.split()[0]) if z and h['cli']['uret']==0 else z[-300:])
for v in h.get('vektorler',[]):
    if v['karar']!='PASS': print('   ', v['id'], v['karar'], v.get('cikis'), str(v.get('gozlenen'))[:200])"
done
