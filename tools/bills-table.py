"""Load a bills CSV into src/index.base.html. Run tools/build.py afterwards.

    python3 tools/bills-table.py [csv] [total bills in Airtable] [date label]
    python3 tools/bills-table.py src/data/ssccc-2026-active-bills.csv 24 "Dec 5, 2026"
"""
import csv,json,sys,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
B=ROOT/'src/index.base.html'
src=sys.argv[1] if len(sys.argv)>1 else ROOT/'src/data/ssccc-2026-active-bills.csv'
total=sys.argv[2] if len(sys.argv)>2 else '24'
upd=sys.argv[3] if len(sys.argv)>3 else 'Dec 5, 2026'
rows=list(csv.DictReader(open(src,newline='',encoding='utf-8')))
data=json.dumps({'total':int(total),'updated':upd,'rows':rows},ensure_ascii=False).replace('</','<\\/')
s=B.read_text(encoding='utf-8')
blk='<!--BILLS-DATA--><script type="application/json" id="billsData">'+data+'</script><!--/BILLS-DATA-->'
if '<!--BILLS-DATA-->' in s:
    s=re.sub(r'<!--BILLS-DATA-->.*?<!--/BILLS-DATA-->',lambda m:blk,s,flags=re.S)
else:
    raise SystemExit('markers missing')
B.write_text(s,encoding='utf-8');print(len(rows),'rows')
