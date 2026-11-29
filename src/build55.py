"""Reproducible V55 visual update, based on the V54 source build."""
from pathlib import Path
import base64, gzip, subprocess, sys
r=Path(__file__).resolve().parent
p=r.parent
subprocess.run([sys.executable,str(r/'build54.py')],check=True)
s=(r/'WortWald_English_54.html').read_text(encoding='utf-8')
s=s.replace('WortWald English 54','WortWald English 55')
marker='var en31GapReady=true;'
assert s.count(marker)==1
s=s.replace(marker,'WWEnglish.v55={...WWEnglish.v54,version:55};\n'+marker)
assert s.count('</head>')==1
s=s.replace('</head>','<style id="ww55-palette">'+(r/'style55.css').read_text(encoding='utf-8')+'</style></head>',1)
(r/'WortWald_English_55.html').write_text(s,encoding='utf-8')
t=(r/'compact_template.html').read_text(encoding='utf-8').replace('WortWald English 32','WortWald English 55')
compact=p/'WortWald_English_55_COMPACTO.html'
compact.write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()),encoding='utf-8')
print('V55 built:',compact.stat().st_size,'bytes',flush=True)
