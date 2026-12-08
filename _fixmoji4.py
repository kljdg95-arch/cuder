from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')
m = re.search(r"var PRE=\[\['.*?CUDER Forest.*?\]\];", s, re.DOTALL)
if not m:
    print('NOT FOUND')
    raise SystemExit(2)
new = "var PRE=[['جنگل CUDER','CUDER Forest',{}],['زغال','Charcoal',{bg:'#1c1e1c',pr:'#6f8a76',tx:'#F6F5F1'}],['مریم\u200cگلی','Sage',{bg:'#16211b',pr:'#78917D',tx:'#E8E5DE'}],['روشن گرم','Warm light',{bg:'#F6F5F1',pr:'#526B5A',tx:'#0d1612'}],['اقیانوس','Ocean',{bg:'#0f1a24',pr:'#4f8f8b',tx:'#EEF4F8'}]];"
s = s[:m.start()] + new + s[m.end():]

def fix_text(s):
    def repl(m):
        chunk = m.group(0)
        for enc in ('cp1252','latin-1'):
            try:
                fixed = chunk.encode(enc).decode('utf-8')
                if any('\u0600' <= c <= '\u06FF' for c in fixed):
                    return fixed
            except Exception:
                pass
        return chunk
    pattern = re.compile(r'[^\x00-\x7F]{2,}')
    return pattern.sub(repl, s)
s = fix_text(s)
rem = [(hex(ord(c)), repr(s[max(0,i-20):i+40])) for i,c in enumerate(s) if ord(c)>127 and not ('\u0600'<=c<='\u06FF') and c not in '‌–—…''""`€×·•→←↑↓✓✔✕✖©®™°±²³½¼']
print('remaining weird:', len(rem))
for r in rem[:10]: print(r)
p.write_text(s, encoding='utf-8', newline='\n')
print('ok')
