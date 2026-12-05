#!/usr/bin/env python3
"""Rebuilds assets/js/bundle-<site>.<hash>.js from the editable sources (config, data, site-*, pages-extra,
product-extra, core) and points every page at the new file.  Run after editing any assets/js/*.js source:

    python3 assets/tools/build-bundles.py        (from the repository root)

Pages updated: index.html and 404.html in the root, and every .html under assets/ (including bizflow/, downflow/).
One deferred, content-hashed bundle per site means one request and a new URL whenever the code changes."""
import re,glob,hashlib,os
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'   # .../assets/
ROOT=os.path.dirname(A.rstrip('/'))+'/'                               # repository root
SETS={'main':['config','data','site-main','pages-extra','core'],'bizflow':['config','data','site-bizflow','product-extra','core'],'downflow':['config','data','site-downflow','product-extra','core']}
out={}
for k,parts in SETS.items():
    src='\n;\n'.join(open(A+'js/%s.js'%p,encoding='utf-8').read() for p in parts)+'\n'
    h=hashlib.sha256(src.encode('utf-8')).hexdigest()[:10]
    name='bundle-%s.%s.js'%(k,h)
    for old in glob.glob(A+'js/bundle-%s.*.js'%k): os.remove(old)
    open(A+'js/'+name,'w',encoding='utf-8').write(src); out[k]=name
pages=[ROOT+'index.html',ROOT+'404.html']+glob.glob(A+'*.html')+glob.glob(A+'bizflow/*.html')+glob.glob(A+'downflow/*.html')
done=0
for f in pages:
    if not os.path.exists(f): continue
    t=open(f,encoding='utf-8').read()
    t2=re.sub(r'<script defer src="([^"]*?)js/bundle-(main|bizflow|downflow)\.[0-9a-f]+\.js"></script>',lambda m:'<script defer src="%sjs/%s"></script>'%(m.group(1),out[m.group(2)]),t)
    if t2!=t: open(f,'w',encoding='utf-8').write(t2); done+=1
print('bundles:',out,'| pages updated:',done)
