from pathlib import Path
root = Path(r"C:\Users\Void57i\Downloads\CUDER Project")
# check sources
for name in ['assets/js/core.js','assets/js/config.js','assets/js/pages-extra.js','assets/js/site-bizflow.js','assets/js/site-main.js','assets/js/site-downflow.js','assets/js/data.js']:
    p=root/name
    b=p.read_bytes()
    t=b.decode('utf-8', errors='replace')
    moj = ('Ù' in t and 'Ø' in t) or ('â€' in t)
    persian = sum(1 for c in t if '\u0600'<=c<='\u06FF')
    print(name, 'mojibake=',moj, 'persian=',persian, 'bom=',b.startswith(b'\xef\xbb\xbf'))
