from pathlib import Path
import base64,gzip,re,subprocess,sys
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text();m=re.search(r'const payload="([^"]+)"',s);s=gzip.decompress(base64.b64decode(m[1])).decode() if m else s
else:
 subprocess.run([sys.executable,str(r/'build63.py')],check=True);s=(r/'WortWald_English_63.html').read_text()
s=s.replace('WortWald English 63','WortWald English 64')
# Align legacy explanatory text with the unchanged en21LevelExcellent predicate.
s=s.replace('Promoción: 90/100, 90 % del nivel objetivo y 18/25 por destreza.', 'Promoción: 90/100, 90 % del nivel objetivo y 20/25 por destreza.').replace('en cada destreza (18/25).','en cada destreza (20/25).')
marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,(r/'diagnostics64.js').read_text()+'\n'+marker)
s=s.replace('</head>','<style id="ww64-diagnostics-style">'+(r/'diagnostics64.css').read_text()+'</style>\n</head>',1)
(r/'WortWald_English_64.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 64');(p/'WortWald_English_64_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()))
