from pathlib import Path
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')
repls = {
    'âœ“': '✓',
    'âœ•': '✕',
    'Ù\x81Ø¹Ø§ل': 'فعال',
    'در Ø±Ø§ه': 'در راه',
    'â€¢': '•',
    'â†’': '→',
    'â€Œ': '\u200c', # zwnj mojibake
    'Ø¨Ø³ØªÙ‡â€ŒÙ‡Ø§': 'بسته\u200cها',
}
for k,v in repls.items():
    if k in s:
        s=s.replace(k,v)
        print('replaced', repr(k)[:30])
# generic fix remaining Persian mojibake
import re
def fix_text(s):
    def repl(m):
        chunk = m.group(0)
        for enc in ('cp1252','latin-1'):
            try:
                fixed = chunk.encode(enc).decode('utf-8')
            except Exception:
                continue
            persian = sum(1 for c in fixed if '\u0600' <= c <= '\u06FF' or c == '\u200c')
            if persian >= 2:
                return fixed
        return chunk
    pattern = re.compile(r'(?:[\u00A0-\u00FF\u0100-\u024F\u2000-\u206F\u2010-\u2027\u2030-\u205E\u20AC\u2122\u0152\u0153\u0160\u0161\u0178\u017D\u017E\u0192\u02C6\u02DC]){2,}')
    return pattern.sub(repl, s)
s2 = fix_text(s)
p.write_text(s2,'utf-8',newline='\n')
# verify
rem = [(hex(ord(c)), repr(s2[max(0,i-25):i+35])) for i,c in enumerate(s2) if ord(c)>127 and not ('\u0600'<=c<='\u06FF') and c not in '‌–—…''""`€×·•→←↑↓✓✔✕✖©®™°±²³½¼٪']
print('remaining weird:', len(rem))
for r in rem[:15]: print(r)
print('ok')
