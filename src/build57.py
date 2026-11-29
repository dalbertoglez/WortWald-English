"""Reproducible V57 patch, without changing the course data or promotion predicates."""
from pathlib import Path
import base64,gzip,re,subprocess,sys
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text(encoding='utf-8');m=re.search(r'const payload="([^"]+)"',s)
 if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
else:
 subprocess.run([sys.executable,str(r/'build56.py')],check=True)
 s=(r/'WortWald_English_56.html').read_text(encoding='utf-8')
s=s.replace('WortWald English 56','WortWald English 57');marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,(r/'assessment57.js').read_text()+'\n'+marker)
style='<style id="ww57-assessment">.ww57-grade{padding:10px 12px;border:1px solid #ca9bad;background:#fbf0f4;color:#64223a;border-radius:12px;font-weight:600;max-width:100%;margin-top:12px}.ww57-explanation{border-left:3px solid #ad6d83;padding-left:9px}</style>'
s=s.replace('</head>',style+'</head>',1)
(r/'WortWald_English_57.html').write_text(s,encoding='utf-8');t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 57');out=p/'WortWald_English_57_COMPACTO.html';out.write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()),encoding='utf-8');print(out.stat().st_size)
