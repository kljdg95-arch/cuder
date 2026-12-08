from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')

# First fix known broken mixed fragments manually
manual = {
    "Ù\x81عال": "فعال",
    "Ø¨Ù‡\u200cØ²Ùˆدی": "به\u200cزودی",
    "ØµÙ\x81حه اصلی CUDER": "صفحه اصلی CUDER",
    "Ø¨Ø³ØªÙ‡\u200cها": "بسته\u200cها",
}
for k,v in manual.items():
    if k in s:
        s=s.replace(k,v)
        print('manual', v)

# Now fix remaining mojibake runs: any run containing typical mojibake lead chars
def is_mojibake_char(c):
    o=ord(c)
    return (0x00C0 <= o <= 0x00FF) or c in 'ÚÛŒâ€˜’“”•…™œžŸŠšŽžƒˆ˜'

def fix_text(s):
    out=[]; i=0; n=len(s)
    while i < n:
        c=s[i]
        if is_mojibake_char(c):
            j=i
            while j<n and (is_mojibake_char(s[j]) or s[j]=='\u200c' or (s[j] in ' ' and j+1<n and is_mojibake_char(s[j+1]))):
                # allow spaces inside mojibake runs (like "ØµÙ\x81حه اصلی CUDER" won't match here since اصلی is Persian)
                j+=1
            chunk=s[i:j]
            fixed=None
            try:
                fixed = chunk.encode('cp1252').decode('utf-8')
            except Exception:
                try:
                    fixed = chunk.encode('latin-1').decode('utf-8')
                except Exception:
                    fixed=None
            if fixed and any('\u0600'<=ch<='\u06FF' for ch in fixed):
                out.append(fixed)
            else:
                out.append(chunk)
            i=j
        else:
            out.append(c); i+=1
    return ''.join(out)

s2 = fix_text(s)
# also fix stray U+00D9 U+0081 sequences (Ù + control)
s2 = s2.replace('\u00D9\u0081', '') # leftover
p.write_text(s2, encoding='utf-8', newline='\n')
rem=[]
for i,c in enumerate(s2):
    o=ord(c)
    if o>127 and not (0x0600<=o<=0x06FF) and c not in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»–—…\u00b7•✓✔✕✖':
        rem.append((hex(o), s2[max(0,i-15):i+30]))
print('remaining weird:', len(rem))
for r in rem[:15]: print(r)
print('ok')
