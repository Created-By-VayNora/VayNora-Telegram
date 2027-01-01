#!/usr/bin/env python3
import base64, json, re, urllib.request, pathlib
SRC='https://raw.githubusercontent.com/Created-By/Telegram-Eag1e_YT/main/%40Eag1e_YT'
OUT=pathlib.Path('VayNora')
text=urllib.request.urlopen(SRC,timeout=30).read().decode('utf-8','ignore')
lines=[]
for line in text.splitlines():
    s=line.strip()
    if not s:
        continue
    original=s
    skip='eag1e' in s.lower()
    if s.startswith('vmess://'):
        raw=s[8:].split('#',1)[0]
        try:
            obj=json.loads(base64.b64decode(raw+'='*(-len(raw)%4)).decode('utf-8'))
            skip=skip or 'eag1e' in json.dumps(obj,ensure_ascii=False).lower()
            obj['ps']='VayNora'
            s='vmess://'+base64.b64encode(json.dumps(obj,ensure_ascii=False,separators=(',', ': ')).encode()).decode()
        except Exception:
            pass
    elif '://' in s:
        s=s.split('#',1)[0]+'#VayNora'
    if skip or 'eag1e' in s.lower():
        continue
    lines.append(s)
OUT.write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'Updated {len(lines)} configs')
