from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')

def fix_chunk(chunk):
    # if all already-good, return
    if all(('\u0600'<=c<='\u06FF') or c in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b\u066c٪«»؟،؛✓✔✕✖–—…•·×' for c in chunk):
        return chunk
    # try to convert whole chunk latin1->utf8
    try:
        b = chunk.encode('latin-1')
        fixed = b.decode('utf-8')
        if any('\u0600'<=c<='\u06FF' for c in fixed):
            return fixed
    except Exception:
        pass
    # mixed chunk: try to fix subruns of mojibake-only chars
    # mojibake chars are latin-1 supplement/punctuation that when encoded latin1 and decoded utf8 give Persian
    out = []
    i=0
    while i < len(chunk):
        c = chunk[i]
        o = ord(c)
        # Persian/Arabic already ok
        if ('\u0600'<=c<='\u06FF') or c in '\u200c\u200f\u200e\u060c\u061b\u061f٪«»؟،؛✓✔✕✖–—…•·×':
            out.append(c); i+=1; continue
        # collect a run of suspicious non-ascii
        j=i
        while j < len(chunk):
            cj = chunk[j]
            oj = ord(cj)
            if ('\u0600'<=cj<='\u06FF') or cj in '\u200c\u200f\u200e\u060c\u061b\u061f٪«»؟،؛✓✔✕✖–—…•·×':
                break
            if oj < 128:
                break
            j+=1
        sub = chunk[i:j]
        if sub:
            try:
                fixed = sub.encode('latin-1').decode('utf-8')
                if any('\u0600'<=c<='\u06FF' for c in fixed):
                    out.append(fixed)
                else:
                    out.append(sub)
            except Exception:
                out.append(sub)
        else:
            out.append(chunk[i]); i+=1
            continue
        i=j
    return ''.join(out)

pattern = re.compile(r'[^\x00-\x7F]+')
s2 = pattern.sub(lambda m: fix_chunk(m.group(0)), s)
s2 = s2.lstrip('\ufeff')
p.write_text(s2, encoding='utf-8', newline='\n')
checks = ['نرم‌افزارها','نرم‌افزارهای امروز','کسب‌وکار','بسته‌ها','به‌زودی','مقایسه‌ی نرم‌افزارها','فعال','در راه','صفحه اصلی CUDER']
for c in checks:
    print(c, '=>', c in s2)
# remaining
bad=[]
for i,c in enumerate(s2):
    o=ord(c)
    if o>127 and not (0x0600<=o<=0x06FF) and c not in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»–—…\u00b7•✓✔✕✖→←↑↓©®™°±²³½¼×\'"':
        bad.append((hex(o), s2[max(0,i-20):i+35]))
print('remaining bad:', len(bad))
for r in bad[:10]: print(r)
