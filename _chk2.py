from pathlib import Path
import re, zipfile

# Start from the zip version (corrupted by my bad fix) - not good.
# Better: take the current corrupted core.js and fix checkmarks back.
p = Path(r"C:\Users\Void57i\Downloads\CUDER Project/assets/js/core.js")
s = p.read_text(encoding='utf-8')
# The bad fixer turned âœ“ (mojibake for ✓) into ? maybe not. Let's see.
# show checkmarks area
idx = s.find('<span class="ck">')
print(repr(s[idx:idx+60]))
idx2 = s.find('<span class="xx">')
print(repr(s[idx2:idx2+60]))
