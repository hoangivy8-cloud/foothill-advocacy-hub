"""Turn src/discussion-guide.md into a printable web page (used by build.py)."""
import html
import re

PAGE = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Boba &amp; Bills Discussion Guide</title>
<link rel="icon" type="image/png" href="img/logo-tile.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400..800&display=swap" rel="stylesheet">
<script>/* Apple devices use their own font, San Francisco, like React Bits Pro. Everyone else gets Geist. */
if(/Mac|iPhone|iPad|iPod/.test(navigator.platform))document.documentElement.style.setProperty('--font','system-ui,-apple-system,sans-serif')</script>
<style>
*{box-sizing:border-box}
:root{--font:"Geist",system-ui,sans-serif}
h1,h2{font-weight:400}h3,b,strong,th{font-weight:500}
body{margin:0;background:#f7f1e6;color:#262222;font:16px/1.6 var(--font)}
main{max-width:760px;margin:0 auto;padding:24px 20px 64px}
.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:32px}
a{color:#7b1e2e}
.bar a,.bar button{min-height:44px;display:inline-flex;align-items:center;font:inherit;font-weight:500}
.bar button{border:0;background:#7b1e2e;color:#fff;padding:0 18px;cursor:pointer}
:focus-visible{outline:3px solid #a87d55;outline-offset:3px}
h1,h2,h3{line-height:1.15;letter-spacing:-.02em;text-wrap:balance}
h1{font-size:clamp(32px,6vw,48px);margin:0 0 8px;color:#7b1e2e}
h2{font-size:26px;margin:44px 0 10px;color:#7b1e2e}
h3{font-size:19px;margin:28px 0 6px}
p{margin:0 0 12px}ul,ol{padding-left:24px;margin:0 0 16px}li{margin-bottom:6px}
.todo{list-style:none;padding-left:0}
.todo li{padding-left:28px;position:relative}
.todo li::before{content:"";position:absolute;left:0;top:5px;width:14px;height:14px;border:2px solid #7b1e2e}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;vertical-align:top;padding:10px;border-bottom:1px solid #d9c9b2}
@media print{body{background:#fff;font-size:11pt}.bar{display:none}main{max-width:none;padding:0}h2,h3{break-after:avoid}li,tr{break-inside:avoid}}
</style>
</head>
<body>
<main>
<div class="bar"><a href="index.html#boba-bills">Back to Boba &amp; Bills</a><button type="button" onclick="print()">Print this guide</button></div>
%s
</main>
</body>
</html>
'''


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)


def block(chunk):
    lines = chunk.split('\n')
    first = lines[0]
    heading = re.match(r'(#{1,3}) (.*)', first)
    if heading:
        n = len(heading[1])
        return f'<h{n}>{inline(heading[2])}</h{n}>'
    if first.startswith('|'):
        rows = [[c.strip() for c in l.strip('|').split('|')] for l in lines if not re.match(r'\|\s*-', l)]
        head = ''.join(f'<th scope="col">{inline(c)}</th>' for c in rows[0])
        body = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
        return f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'
    for pattern, tag in ((r'- \[ \] ', 'ul class="todo"'), (r'- ', 'ul'), (r'\d+\. ', 'ol')):
        if re.match(pattern, first):
            items = ''.join(f'<li>{inline(re.sub(pattern, "", l, count=1))}</li>' for l in lines)
            return f'<{tag}>{items}</{tag.split()[0]}>'
    return f'<p>{inline(" ".join(lines))}</p>'


def build_guide(source, target):
    chunks = re.split(r'\n\s*\n', source.read_text(encoding='utf-8').strip())
    target.write_text(PAGE.replace('%s', '\n'.join(map(block, chunks))), encoding='utf-8')
