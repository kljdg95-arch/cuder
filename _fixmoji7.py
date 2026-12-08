from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8-sig')  # remove BOM

def fix_mojibake(s):
    # Build a reverse map: for mojibake, chars were: utf8 bytes -> interpreted as cp1252 -> saved as utf8
    # So reverse: take the unicode chars, encode as cp1252 to get back original utf8 bytes, decode as utf8.
    # But some cp1252 chars map to specific codepoints (0x80-0x9F range maps to unicode chars like € ‚ ƒ „ … † ‡ ˆ ‰ Š ‹ Œ Ž ' ' " " • – — ˜ ™ š › œ ž Ÿ)
    def repl(m):
        chunk = m.group(0)
        # skip if it's already clean Persian/Arabic/ZWNJ/common punctuation
        if all('\u0600'<=c<='\u06FF' or c in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b\u066c٪«»' for c in chunk):
            return chunk
        try:
            b = chunk.encode('cp1252')
            fixed = b.decode('utf-8')
            return fixed
        except Exception:
            pass
        try:
            b = chunk.encode('latin-1')
            fixed = b.decode('utf-8')
            return fixed
        except Exception:
            pass
        return chunk
    # Match sequences containing non-ascii chars
    pattern = re.compile(r'[^\x00-\x7F]+')
    return pattern.sub(repl, s)

s2 = fix_mojibake(s)
# verify key strings
checks = ['CUDER Forest','جنگل CUDER','مریم‌گلی','روشن گرم','اقیانوس','✓','✕','بسته‌ها','فعال','در راه','به‌زودی','تنظیمات']
for c in checks:
    print(c, c in s2)
# show remaining non-ascii that are not Persian/arabic/common
rem = []
for i,c in enumerate(s2):
    o=ord(c)
    if o>127 and not (0x0600<=o<=0x06FF) and c not in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»–—…\u00b7•':
        rem.append((hex(o), s2[max(0,i-15):i+25]))
print('remaining weird count:', len(rem))
for r in rem[:12]: print(r)
p.write_text(s2, encoding='utf-8', newline='\n')
print('ok')
