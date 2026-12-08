from pathlib import Path
import re

p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')

# robust fix: try to decode any non-ascii run as mojibake
pattern = re.compile(r'[^\x00-\x7F]+')
def repl(m):
    chunk = m.group(0)
    # if already valid Persian/ZWNJ/punctuation, keep
    if all(('\u0600'<=c<='\u06FF') or c in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b\u066c٪«»؟،؛' for c in chunk):
        return chunk
    # try to fix by latin1->utf8 maybe multiple passes
    cur = chunk
    for _ in range(3):
        try:
            b = cur.encode('latin-1')
            nxt = b.decode('utf-8')
        except Exception:
            break
        if nxt == cur:
            break
        # accept if it increases Persian chars or produces known good symbols
        persian_n = sum(1 for c in nxt if '\u0600'<=c<='\u06FF' or c=='\u200c')
        persian_c = sum(1 for c in cur if '\u0600'<=c<='\u06FF' or c=='\u200c')
        if persian_n > persian_c or any(c in nxt for c in '✓✕–—…•''""→←'):
            cur = nxt
        else:
            break
    return cur

s2 = pattern.sub(repl, s)
# cleanup
s2 = s2.lstrip('\ufeff')
p.write_text(s2, encoding='utf-8', newline='\n')
checks = ['جنگل CUDER','مریم‌گلی','روشن گرم','اقیانوس','✓','✕','بسته‌ها','فعال','در راه','به‌زودی','تنظیمات و ظاهر','صفحه اصلی CUDER','مقایسه','نرم‌افزارهای امروز','کسب‌وکار']
for c in checks:
    print(c, '=>', c in s2)
rem=[]
for i,c in enumerate(s2):
    o=ord(c)
    if o>127 and not (0x0600<=o<=0x06FF) and c not in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»–—…\u00b7•✓✔✕✖→←↑↓©®™°±²³½¼×\'':
        rem.append((hex(o), s2[max(0,i-20):i+35]))
print('remaining weird:', len(rem))
for r in rem[:20]: print(r)
