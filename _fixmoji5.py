from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
# restore from zip (corrupted) then re-fix properly? the zip has corrupted version. bad.
# Instead reconstruct: reverse mojibake only when result is mostly Persian/Arabic/ZWNJ/spaces/punctuation
s = p.read_text(encoding='utf-8')

# Fix PRE line manually by finding it
m = re.search(r"var PRE=\[.*?\];", s)
if m:
    new = "var PRE=[['جنگل CUDER','CUDER Forest',{}],['زغال','Charcoal',{bg:'#1c1e1c',pr:'#6f8a76',tx:'#F6F5F1'}],['مریم\u200cگلی','Sage',{bg:'#16211b',pr:'#78917D',tx:'#E8E5DE'}],['روشن گرم','Warm light',{bg:'#F6F5F1',pr:'#526B5A',tx:'#0d1612'}],['اقیانوس','Ocean',{bg:'#0f1a24',pr:'#4f8f8b',tx:'#EEF4F8'}]];"
    s = s[:m.start()] + new + s[m.end():]
    print('fixed PRE')
else:
    print('no PRE')

# Generic fix: only convert runs where cp1252->utf8 yields Persian
def fix_text(s):
    def repl(m):
        chunk = m.group(0)
        for enc in ('cp1252','latin-1'):
            try:
                fixed = chunk.encode(enc).decode('utf-8')
            except Exception:
                continue
            # accept only if it contains Persian letters and doesn't contain control chars
            persian = sum(1 for c in fixed if '\u0600' <= c <= '\u06FF' or c == '\u200c')
            if persian >= 2:
                return fixed
        return chunk
    # match runs of non-ascii chars (mojibake appears as latin-1 supplement / punctuation)
    pattern = re.compile(r'(?:[\u00A0-\u00FF\u0100-\u024F\u2000-\u206F\u2010-\u2027\u2030-\u205E\u20AC\u2122]){2,}')
    return pattern.sub(repl, s)

s2 = fix_text(s)
# Don't touch checkmarks which are legit unicode ✓ ✕ – — etc in original? 
# original checkmarks were '✓' and '✕' written as unicode chars - in UTF-8 they are E2 9C 93 etc.
# When mojibaked they became âœ“ . Our fixer would try to decode âœ“ (U+00E2 U+0153 U+201C) via cp1252->utf8 => gives ✓. That's GOOD.
# But we need to be careful not to break legit chars. The mojibake checkmark is 3 chars âœ“.
print('changed', s!=s2)
# spot check checkmarks
for needle in ['âœ“','âœ•']:
    print(needle, needle in s2)
p.write_text(s2, encoding='utf-8', newline='\n')
print('ok')
