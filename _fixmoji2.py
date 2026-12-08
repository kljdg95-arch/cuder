from pathlib import Path
import re

def fix_text(s):
    def repl(m):
        chunk = m.group(0)
        try:
            fixed = chunk.encode('cp1252').decode('utf-8')
            if any(('\u0600' <= c <= '\u06FF') or c == '\u200c' or c in '،؛؟«»' for c in fixed):
                return fixed
        except Exception:
            pass
        return chunk
    pattern = re.compile(r'(?:[\u00C0-\u00FF\u0152\u0153\u0160\u0161\u0178\u017D\u017E\u0192\u02C6\u02DC\u2013\u2014\u2018-\u201A\u201C-\u201E\u2020-\u2022\u2030\u2039\u203A\u20AC\u2122]){2,}')
    return pattern.sub(repl, s)

root = Path(r"C:\Users\Void57i\Downloads\CUDER Project")
p = root / 'assets/js/core.js'
s = p.read_text(encoding='utf-8-sig')
fixed = fix_text(s)
print('before Persian chars:', sum(1 for c in s if '\u0600' <= c <= '\u06FF'))
print('after Persian chars:', sum(1 for c in fixed if '\u0600' <= c <= '\u06FF'))
print('still has mojibake:', ('Ù†' in fixed) or ('Ø±' in fixed) or ('â€Œ' in fixed))
for line in fixed.split('\n'):
    if 'CUDER Forest' in line:
        print(line[:220])
        break
p.write_text(fixed, encoding='utf-8', newline='\n')
print('wrote')
