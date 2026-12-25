"""Build the website: src/ -> docs/ (docs/ is what GitHub Pages serves).

    python3 tools/build.py

Joins src/index.base.html (every page except Boba & Bills) with src/boba-bills.html,
scoping the Boba & Bills styles so they don't leak, and turns src/discussion-guide.md
into a printable page. Uses only the Python standard library.
"""
import re
from pathlib import Path
from guide import build_guide
ROOT=Path(__file__).resolve().parent.parent
SRC,OUT=ROOT/'src',ROOT/'docs'
SC='#v-boba-bills'
SC2=':is(#v-boba-bills,.bbx)'
bb=(SRC/'boba-bills.html').read_text(encoding='utf-8')
ix=(SRC/'index.base.html').read_text(encoding='utf-8')
HUB='index.html'
# The site's public address. Change this one line when the site moves to its own domain.
SITE='https://hoangivy8-cloud.github.io/foothill-advocacy-hub/'
NAME='Foothill Student Advocacy Hub'
ABOUT='See the decisions shaping your education, meet your student representatives, and find ways to speak up at Foothill College and across California.'
# What people see when the link is texted or posted. Link previews need full addresses, not relative ones.
SHARE=f'''<meta name="description" content="{ABOUT}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{NAME}">
<meta property="og:description" content="{ABOUT}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Your voice goes beyond the classroom, with photos of Foothill students">
<meta name="twitter:card" content="summary_large_image">'''

css=re.search(r'<style>(.*?)</style>',bb,re.S).group(1)
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)

def scope_sel(sel):
    out=[]
    for s in sel.split(','):
        s=s.strip()
        if not s: continue
        m=re.match(r':root(\[data-theme=\w+\])?$',s)
        if m:
            out.append((':root'+m.group(1)+' ' if m.group(1) else '')+SC2); continue
        if s in('html','body'): out.append(SC2); continue
        if s=='*': out.append(SC2+','+SC2+' *'); continue
        out.append(SC2+' '+s)
    return ','.join(out)

def scope(block):
    res='';i=0;n=len(block)
    while i<n:
        j=block.find('{',i)
        if j<0: res+=block[i:];break
        head=block[i:j].strip()
        # find matching brace
        d=0;k=j
        while True:
            if block[k]=='{': d+=1
            elif block[k]=='}':
                d-=1
                if d==0: break
            k+=1
        body=block[j+1:k]
        if head.startswith('@media') or head.startswith('@supports'):
            res+=head+'{'+scope(body)+'}\n'
        elif head.startswith('@keyframes'):
            res+=head+'{'+body+'}\n'
        else:
            res+=scope_sel(head)+'{'+body+'}\n'
        i=k+1
    return res
scoped=scope(css)
# rename keyframes to avoid clashes with main site's (bb- prefix)
kfs=re.findall(r'@keyframes\s+([\w-]+)',scoped)
for k in kfs:
    scoped=re.sub(r'@keyframes\s+'+k+r'\b','@keyframes bb-'+k,scoped)
    scoped=re.sub(r'(animation(?:-name)?:\s*)'+k+r'\b',r'\1bb-'+k,scoped)
# neutralise main-site component rules leaking in
reset=f'''{SC}{{display:none;background:var(--bg);color:var(--ink)}}
{SC}.on{{display:block}}
{SC2} p{{max-width:none}}
{SC2} .card{{display:block;gap:0}}
{SC2} .route{{position:static;border-radius:24px}}
{SC2} .quick a{{min-height:0}}
{SC2} .hero{{padding-bottom:clamp(32px,5vw,72px)}}
{SC2} .btn{{gap:0}}
{SC2} .tag{{color:inherit;margin-bottom:0}}
{SC} section{{scroll-margin-top:calc(var(--hdrH,108px) + 64px)}}
{SC} .sub{{position:sticky;top:var(--hdrH,108px);z-index:6}}
'''
scoped=reset+scoped

body=re.search(r'<body>(.*?)<script>',bb,re.S).group(1)
script=re.search(r'<script>(.*)</script>',bb,re.S).group(1)
# drop own header and footer
body=re.sub(r'<header class="top">.*?</header>\s*','',body,flags=re.S)
body=re.sub(r'<footer class="band">.*?</footer>\s*','',body,flags=re.S)
# id renames
secs=re.findall(r'<section[^>]*\sid="([\w-]+)"',body)
for a,b in [('sky','bbSky'),('trk','bbTrk')]:
    body=body.replace(f'id="{a}"',f'id="{b}"').replace(f'url(#{a})',f'url(#{b})').replace(f'href="#{a}"',f'href="#{b}"')
    script=script.replace(f"getElementById('{a}')",f"getElementById('{b}')")
# duplicate pearls ids: first (cup svg g) -> bbCupPearls; second (rating) -> bbRate
body=body.replace('<g id="pearls">','<g id="bbCupPearls">',1)
body=body.replace('class="pearls" id="pearls"','class="pearls" id="bbRate"',1)
script=script.replace("const pg=document.getElementById('pearls')","const pg=document.getElementById('bbCupPearls')",1)
script=script.replace("const pe=document.getElementById('pearls')","const pe=document.getElementById('bbRate')",1)
# links
body=body.replace(HUB+'#','#')
body=body.replace('href="#start"','href="#boba-bills"')
body=body.replace('href="#poll"','href="#your-voice-poll"')
body=body.replace('href="#join"','href="#get-involved-join"')
for s_ in secs+['tonight','reps','photos','topics','learn','poll','feedback','join','recaps']:
    if s_=='start': continue
    body=body.replace(f'href="#{s_}"',f'href="#boba-bills-{s_}"')
script=script.replace("document.getElementById('join').scrollIntoView()","location.hash='get-involved-join'")
# their script: queries limited to their view
script=script.replace("document.querySelectorAll('section:not(.hero) h2","document.querySelectorAll('#v-boba-bills section:not(.hero) h2")
script=script.replace(", footer .wrap>*'",", #v-boba-bills .nothing'")
script=script.replace("document.querySelectorAll('.sub .nav a')","document.querySelectorAll('#v-boba-bills .sub .nav a')")

section=f'<section class="view" id="v-boba-bills">\n{body}\n</section>\n'
# ---- patch index ----
def rep(a,b,cnt=1):
    global ix
    assert ix.count(a)==cnt,(a[:90],ix.count(a)); ix=ix.replace(a,b)
rep('</style>','</style>\n<style>\n/* Boba & Bills route: its own milk-tea styles, scoped */\n'+scoped+'</style>')
rep('<div id="stubs"></div>',section+'<div id="stubs"></div>')
# home cup pearls id clash
rep('<g fill="#3a2620" id="pearls"></g>','<g fill="#3a2620" id="hpPearls"></g>')
rep("document.getElementById('pearls').innerHTML=pp;","document.getElementById('hpPearls').innerHTML=pp;")
assert "pages.slice(1).filter(p=>!document.getElementById('v-'+p[0]))" in ix
# remove link-out
ix=re.sub(r"const BB='[^']*';document\.querySelectorAll\('a\[href=\"#boba-bills\"\]'\)\.forEach\(a=>\{[^}]*\}\);\n","",ix)
assert "const BB=" not in ix.split('const show')[0][-300:]
rep('`<li><a href="${o.h===\'boba-bills\'?BB:\'#\'+o.h}"${o.h===\'boba-bills\'?\' target="_blank" rel="noopener"\':\'\'}>','`<li><a href="#${o.h}">')
# banner + other links that pointed to the artifact
ix=ix.replace('href="boba-bills.html#poll" target="_blank" rel="noopener"','href="#boba-bills-poll"')
ix=ix.replace('href="boba-bills.html" target="_blank" rel="noopener"','href="#boba-bills"')
# routing: #page, #page-section (QR friendly; full id first, then id inside the page), #page/sub, or a bare section id
m=re.search(r"const show=\(\)=>\{.*?\n window\.scrollTo\(\{top:0,behavior:'auto'\}\);\n",ix,re.S) or re.search(r"const show=\(\)=>\{.*?\n if\(typeof tlTick===",ix,re.S)
start=ix.index("const show=()=>{");end=ix.index("\n",ix.index("const tgt=",start))
new=("const show=()=>{const full=location.hash.slice(1)==='events'?'home-coming-up':location.hash.slice(1);let [h,sub]=full.split('/'),tid=sub?h+'-'+sub:'';"
 "if(!pages.some(p=>p[0]===h)){const pg=pages.map(p=>p[0]).sort((a,b)=>b.length-a.length).find(id=>h.startsWith(id+'-'));"
 "if(pg){tid=document.getElementById(h)?h:h.slice(pg.length+1);h=pg}else{const el=h&&document.getElementById(h);const v=el&&el.closest('.view');if(v){tid=h;h=v.id.slice(2)}else h='home'}}\n"
 " document.querySelectorAll('.view').forEach(v=>v.classList.toggle('on',v.id==='v-'+h));\n"
 " document.querySelectorAll('#navList a').forEach(a=>{if(a.dataset.id===h)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});\n"
 " navEl.classList.remove('open');mb.setAttribute('aria-expanded','false');if(typeof setOff==='function')setOff();\n"
 " const tgt=tid&&document.getElementById(tid);")
new=new.replace(" document.querySelectorAll('.view').forEach("," {const t0=tid&&document.getElementById(tid),vv=t0&&t0.closest('.view');if(vv)h=vv.id.slice(2)}\n document.querySelectorAll('.view').forEach(",1)
ix=ix[:start]+new+ix[end:]
assert "if(tgt)requestAnimationFrame" in ix[start:start+2000]
# main reveal: skip boba view
ix=ix.replace("document.querySelectorAll('.view.on '+rvSel.split(',').join(',.view.on '))","document.querySelectorAll('.view.on:not(#v-boba-bills) '+rvSel.split(',').join(',.view.on:not(#v-boba-bills) '))")
# append boba script as its own block
ix=ix.replace('</body>','<script>\n/* Boba & Bills route script */\n'+script+'</script>\n<script>{const mv=[["poll","your-voice-poll"],["join","get-involved-join"]];let n=0;for(const[a,b]of mv){const x=document.getElementById(a),y=document.getElementById(b);if(x&&y){y.appendChild(x);n++}}if(n&&location.hash.length>1)dispatchEvent(new HashChangeEvent("hashchange"))}{const hd=document.querySelector("header");const setH=()=>document.documentElement.style.setProperty("--hdrH",hd.offsetHeight+"px");setH();new ResizeObserver(setH).observe(hd)}</script>\n</body>',1)
assert ix.count('<!--SHARE-->')==1
ix=ix.replace('<!--SHARE-->',SHARE)
(OUT/'index.html').write_text(ix,encoding='utf-8')
# GitHub Pages shows this for any address that doesn't exist, at any depth, so its links are full addresses
(OUT/'404.html').write_text((SRC/'404.html').read_text(encoding='utf-8').replace('{{SITE}}',SITE),encoding='utf-8')
build_guide(SRC/'discussion-guide.md',OUT/'discussion-guide.html')
print('Built docs/index.html, docs/404.html and docs/discussion-guide.html')
