from pathlib import Path
import re
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')

repls = [
    ("CUDER؛ مجموعه\u200cی ناوری با نگاه بلندمدت. Ù†Ø±Ù…\u200cØ§زارهای امروز: BizFlow برای مدیریت Ú©Ø³Ø¨\u200cوکار و DownFlow برای مدیریت دانلود.",
     "CUDER؛ مجموعه\u200cی ناوری با نگاه بلندمدت. نرم\u200cافزارهای امروز: BizFlow برای مدیریت کسب\u200cوکار و DownFlow برای مدیریت دانلود."),
    ("'+t('Ù†Ø±Ù…\u200cØ§زارها','Software')+",
     "'+t('نرم\u200cافزارها','Software')+"),
    ("جستجو در Øµحه\u200cها و Ù†Ø±Ù…\u200cØ§زارها…','Search pages and software…",
     "جستجو در صفحه\u200cها و نرم\u200cافزارها…','Search pages and software…"),
    ("Ù†Ø±Ù…\u200cازارها", "نرم\u200cافزارها"),
    ("Ù†Ø±Ù…\u200cازارهای", "نرم\u200cافزارهای"),
    ("Ú©Ø³Ø¨\u200cوکار", "کسب\u200cوکار"),
    ("Øµحه", "صفحه"),
    ("Ù†Ø±Ù…", "نرم"),
    ("Ø§زارها", "افزارها"),
    ("Ø§زارهای", "افزارهای"),
    ("Ø³Ø¨", "سب"),
    ("Ú©", "ک"),
]
for a,b in repls:
    if a in s:
        s=s.replace(a,b)

# final generic pass for remaining mojibake runs
def fix_chunk(chunk):
    if all(('\u0600'<=c<='\u06FF') or c in '\u200c\u200f\u200e\u060c\u061b\u061f\u066b\u066c٪«»؟،؛✓✔✕✖–—…•·×' for c in chunk):
        return chunk
    try:
        b = chunk.encode('latin-1')
        fixed = b.decode('utf-8')
        if any('\u0600'<=c<='\u06FF' for c in fixed):
            return fixed
    except Exception:
        pass
    return chunk
s = re.sub(r'[^\x00-\x7F]+', lambda m: fix_chunk(m.group(0)), s)
s = s.lstrip('\ufeff')
p.write_text(s, encoding='utf-8', newline='\n')

# verify
checks = ['نرم‌افزارها','نرم‌افزارهای امروز','کسب‌وکار','بسته‌ها','به‌زودی','مقایسه‌ی نرم‌افزارها','صفحه‌ها','جستجو در صفحه‌ها','صفحه اصلی CUDER']
for c in checks:
    print(c, '=>', c in s)
bad=[]
for i,c in enumerate(s):
    o=ord(c)
    if o>127 and not (0x0600<=o<=0x06FF) and c not in "\u200c\u200f\u200e\u060c\u061b\u061f\u066b٪«»–—…\u00b7•✓✔✕✖→←↑↓©®™°±²³½¼×'\"’‘“”":
        bad.append((hex(o), s[max(0,i-20):i+35]))
print('remaining bad:', len(bad))
for r in bad[:10]: print(r)
