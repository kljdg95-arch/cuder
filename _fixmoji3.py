from pathlib import Path
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')
# manual fixes for the theme presets (known values)
repls = [
    ("['Ø¬Ù†Ú¯ل CUDER','CUDER Forest',{}]", "['جنگل CUDER','CUDER Forest',{}]"),
    ("['Ø²ØºØ§ل','Charcoal',{bg:'#1c1e1c',pr:'#6f8a76',tx:'#F6F5F1'}]", "['زغال','Charcoal',{bg:'#1c1e1c',pr:'#6f8a76',tx:'#F6F5F1'}]"),
    ("['Ù…Ø±ÛŒÙ…â€ŒÚ¯لی','Sage',{bg:'#16211b',pr:'#78917D',tx:'#E8E5DE'}]", "['مریم‌گلی','Sage',{bg:'#16211b',pr:'#78917D',tx:'#E8E5DE'}]"),
    ("['Ø±ÙˆØ´ن Ú¯Ø±Ù…','Warm light',{bg:'#F6F5F1',pr:'#526B5A',tx:'#0d1612'}]", "['روشن گرم','Warm light',{bg:'#F6F5F1',pr:'#526B5A',tx:'#0d1612'}]"),
    ("['Ø§Ù‚ÛŒØ§Ù†ÙˆØ³','Ocean',{bg:'#0f1a24',pr:'#4f8f8b',tx:'#EEF4F8'}]", "['اقیانوس','Ocean',{bg:'#0f1a24',pr:'#4f8f8b',tx:'#EEF4F8'}]"),
]
for a,b in repls:
    assert a in s, a
    s=s.replace(a,b)

# fix any other mojibake remnants by trying generic decode on remaining suspicious runs
import re
def fix_text(s):
    def repl(m):
        chunk = m.group(0)
        try:
            fixed = chunk.encode('cp1252').decode('utf-8')
            if any('\u0600' <= c <= '\u06FF' for c in fixed):
                return fixed
        except Exception:
            pass
        # try latin-1
        try:
            fixed = chunk.encode('latin-1').decode('utf-8')
            if any('\u0600' <= c <= '\u06FF' for c in fixed):
                return fixed
        except Exception:
            pass
        return chunk
    pattern = re.compile(r'(?:[^\x00-\x7F]){3,}')
    out = pattern.sub(repl, s)
    return out

s2 = fix_text(s)
# count remaining suspicious
rem = sum(1 for c in s2 if ord(c)>127 and not ('\u0600'<=c<='\u06FF') and c not in '‌–—…''""€×·•→←↑↓✓✔✕✖©®™°±²³½¼áéíóúüñöäàèìòùÁÉÍÓÚÜÑÖÄÀÈÌÒÙ')
print('remaining suspicious:', rem)
# show any remaining
for i,c in enumerate(s2):
    if ord(c)>127 and not ('\u0600'<=c<='\u06FF') and c not in '‌–—…''""€×·•→←↑↓✓✔✕✖©®™°±²³½¼áéíóúüñöäàèìòùÁÉÍÓÚÜÑÖÄÀÈÌÒÙâêîôûÂÊÎÔÛãõÃÕçÇ':
        print('REM', hex(ord(c)), repr(s2[max(0,i-20):i+40]))
        break
p.write_text(s2, encoding='utf-8', newline='\n')
print('ok')
