from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')

def fix_mojibake(s):
    def repl(m):
        chunk = m.group(0)
        # if already good Persian/Arabic block, keep
        if all(('\u0600'<=c<='\u06FF') or c in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»1234567890 ' for c in chunk):
            return chunk
        try:
            b = chunk.encode('latin-1')
            fixed = b.decode('utf-8')
            # accept if it produced Persian or common symbols
            if any('\u0600'<=c<='\u06FF' or c in '✓✕–—…•''""' for c in fixed):
                return fixed
        except Exception:
            pass
        return chunk
    # match runs of non-ascii
    pattern = re.compile(r'[^\x00-\x7F]+')
    return pattern.sub(repl, s)

s2 = fix_mojibake(s)
# clean BOM/leftovers
s2 = s2.lstrip('\ufeff')
p.write_text(s2, encoding='utf-8', newline='\n')

# verify
checks = ['جنگل CUDER','مریم‌گلی','روشن گرم','اقیانوس','✓','✕','بسته‌ها','فعال','در راه','به‌زودی','تنظیمات و ظاهر','صفحه اصلی CUDER','مقایسهٔ نرم‌افزارها','نرم‌افزارهای امروز']
for c in checks:
    print(c, '=>', c in s2)
rem=[]
for i,c in enumerate(s2):
    o=ord(c)
    if o>127 and not (0x0600<=o<=0x06FF) and c not in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»–—…\u00b7•✓✔✕✖→←↑↓©®™°±²³½¼×':
        rem.append((hex(o), s2[max(0,i-15):i+30]))
print('remaining weird:', len(rem))
for r in rem[:15]: print(r)
