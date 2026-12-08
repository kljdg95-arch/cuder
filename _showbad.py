from pathlib import Path
s = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js").read_text(encoding='utf-8')
# find all mojibake-like sequences (latin extended/supplement mixed)
import re
# show lines containing suspicious chars
for i,line in enumerate(s.split('\n'),1):
    if re.search(r'[ÙØÚÛâÃÂ]', line):
        print('LINE',i, repr(line[:220]))
