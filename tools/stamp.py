"""Set the single "Last checked <Month Year>" line on the home page.

Run during each fortnightly check (python3 tools/stamp.py) so the month rolls
over on the first check of a new month. Pass a month explicitly if needed:
    python3 tools/stamp.py "January 2027"
"""
import os, re, sys, datetime
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
p = os.path.join(ROOT, 'index.html')
month = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().strftime('%B %Y')
s = open(p).read()
s2, n = re.subn(r'(<p class="stamp" id="last-checked">)Last checked [A-Za-z]+ \d{4}(</p>)', r'\g<1>Last checked ' + month + r'\g<2>', s)
assert n == 1, 'last-checked line not found'
open(p, 'w').write(s2)
print('Last checked', month)
