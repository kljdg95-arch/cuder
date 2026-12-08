from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')
# fix the remaining known string
s = s.replace("و به\u200cترتیب اولویت Ø§Ø¶Ø§Ù‡ Ù…ÛŒ\u200cشوند.", "و به\u200cترتیب اولویت اضافه می\u200cشوند.")
# generic fix any remaining mojibake
def fix_chunk(chunk):
    if all(('\u0600'<=c<='\u06FF') or c in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b\u066c٪«»؟،؛✓✔✕✖–—…•·×' for c in chunk):
        return chunk
    try:
        b = chunk.encode('latin-1')
        fixed = b.decode('utf-8')
        if sum(1 for c in fixed if '\u0600'<=c<='\u06FF') >= 1:
            return fixed
    except Exception:
        pass
    return chunk
s = re.sub(r'[^\x00-\x7F]+', lambda m: fix_chunk(m.group(0)), s)
s = s.lstrip('\ufeff')
p.write_text(s, encoding='utf-8', newline='\n')
bad=[]
for i,c in enumerate(s):
    o=ord(c)
    if o>127 and not (0x0600<=o<=0x06FF) and c not in "\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»–—…\u00b7•✓✔✕✖→←↑↓©®™°±²³½¼×'\"’‘“”":
        bad.append((hex(o), s[max(0,i-20):i+35]))
print('remaining bad:', len(bad))
for r in bad[:10]: print(r)
print('has بسته‌ها', 'بسته‌ها' in s)
print('has صفحه‌ها', 'صفحه‌ها' in s)
