"""Rebuild every HTML route from the approved copy. Python 3 standard library."""
import json, os, html
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parent.parent
DATA=json.loads((ROOT/'handoff/content.json').read_text(encoding='utf-8'))
rows=DATA['rows']
urls=DATA['urls']
home=DATA['home']
about=DATA['about']
route='/'
manifest={}
def esc(s): return html.escape(str(s),quote=True)
def path_for(r):
    if r=='/404.html': return ROOT/'404.html'
    return ROOT/r.strip('/')/'index.html'
def href(r):
    if r.startswith('#') or urlsplit(r).scheme: return esc(r)
    loc,_,anchor=r.partition('#')
    return esc(os.path.relpath(path_for(loc),path_for(route).parent).replace(os.sep,'/')+('#'+anchor if anchor else ''))
def asset(n): return esc(os.path.relpath(ROOT/'assets'/n,path_for(route).parent).replace(os.sep,'/'))
def link(label,to,cls='textlink'):
    return f'<a class="{cls}" href="{href(to)}">{esc(label)}</a>'
def page_link(x): return '/work/'+x['slug']+'/'
def work(i): return page_link(rows[i])
def actions(items): return '<div class="actions">'+''.join(link(a,b) for a,b in items)+'</div>'
def shell(title,desc,body,navdark=False):
    cls='dark' if navdark else ''
    current={'/work/':'All work','/about/':'About','/resume/':'Résumé'}.get(route,'')
    nav=''
    for label,path in [('All work','/work/'),('About','/about/'),('Résumé','/resume/'),('Contact','/about/#contact')]:
        state=' aria-current="page"' if current==label else ''
        nav+=f'<a href="{href(path)}"{state}>{esc(label)}</a>'
    header=f'<header class="{cls}"><div class="wrap nav"><a class="identity" href="{href("/")}"><span>Hasnain Heryani</span><small>Engineering Science, University of Toronto</small></a><nav aria-label="Main" class="navlinks">{nav}</nav></div></header>'
    foot=f'<footer class="dark"><div class="wrap foot">{link("Hasnain Heryani","/","signature")}<nav class="footlinks" aria-label="Footer">{link("All work","/work/","")}{link("GitHub",urls["github"],"")}{link("Résumé","/resume/","")}{link("Get in touch","/about/#contact","")}</nav></div></footer>'
    name=title+' · Hasnain Heryani'
    doc=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{esc(desc)}"><title>{esc(name)}</title><link rel="stylesheet" href="{asset("portfolio.css")}"><script defer src="{asset("portfolio.js")}"></script></head><body><a class="skip" href="#main">Skip to content</a>{header}<main id="main" tabindex="-1">{body}</main>{foot}</body></html>\n'
    file=path_for(route);file.parent.mkdir(parents=True,exist_ok=True);file.write_text(doc,encoding='utf-8')
    manifest[route]={'file':file.relative_to(ROOT).as_posix(),'title':title,'description':desc}
def audio():
    return f'<details class="aud"><summary>Play the motor recording</summary><div><p>Motor 1 running on the test bench. The sample contains motor noise. A fault classification requires comparison with a healthy reference.</p><audio controls preload="none" aria-label="Motor 1 test-bench recording"><source src="{asset("motor-1.m4a")}" type="audio/mp4"></audio>{link("Open the original recording",urls["audio"])}</div></details>'
def photo():
    return f'<figure><img src="{asset("test-drone.jpg")}" width="512" height="384" alt="Overhead view of the Praxis test drone on a wooden bench, with all four propeller guards visible."><figcaption class="captionline"><strong>The test drone</strong><span>Praxis II / D.Vision Aerials</span></figcaption></figure>'
def steps(pairs):
    return '<dl class="steps">'+''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k,v in pairs)+'</dl>'
s=f'<div class="dark"><div class="wrap hero"><div><h1>Can you hear<br><em>a motor fault?</em></h1><p class="lead">{esc(home["intro"])}</p>{audio()}{actions([("Read the case study",work(0)),("Project poster",urls["poster"])])}</div>{photo()}</div><div class="wrap split underhero"><section><h2>How we chose the test</h2><p>{esc(home["choice"])}</p></section><section><h2>What I built</h2><p>{esc(home["built"])}</p>{link("View my app commits",urls["commits"])}</section></div></div>'
s+=f'<section class="pale band"><div class="wrap"><h2>Spacecraft rendezvous</h2><p class="lead measure">{esc(home["orbit"])}</p>{steps(home["stages"])}{actions([("Read the study",work(1)),("Read the draft report",urls["report"]),("Explore the code",urls["orbit"])])}</div></section>'
s+=f'<section class="dark band"><div class="wrap"><h2 class="modest">On my workbench</h2><h3 class="display benchtitle">A robotic hand that follows mine</h3><p class="measure">{esc(home["bench"])}</p>{actions([("See the hand controller",work(2)),("Browse all work","/work/")])}</div></section>'
shell('Engineering portfolio',home['intro'],s,True)
route='/work/'
def row_item(x):
    return f'<a class="item" href="{href(page_link(x))}"><strong>{esc(x["title"])}</strong><span class="arr" aria-hidden="true">↗</span><span class="index-line">{esc(x["indexLine"])}</span></a>'
def small_list(items):
    return '<ul class="flatlist">'+''.join('<li><strong>'+esc(k)+'</strong><br>'+esc(v)+'</li>' for k,v in items)+'</ul>'
s='<div class="wrap"><div class="head"><h1>Work &amp; experience</h1></div><nav class="jumps" aria-label="Jump to a section">'+''.join(link(v,'#'+k,'') for k,v in zip(DATA['groups'],DATA['categories']))+'</nav><div class="directory">'
for i,category in enumerate(DATA['categories']):
    s+=f'<section id="{DATA["groups"][i]}"><h2>{esc(category)}</h2>'+''.join(row_item(x) for x in rows if x['group']==i)+'</section>'
s+='<section><h2>Education &amp; awards</h2>'+small_list(DATA['education']+DATA['awards'])+'</section></div></div><section class="pale educ"><div class="wrap"><h2>Skills &amp; tools</h2>'+steps(DATA['skills'])+actions([('Earlier engineering portfolio',urls['early']),('View résumé','/resume/')])+'</div></section>'
shell('Work & experience','Engineering, research, hackathons, professional experience, leadership and earlier work.',s)
def table():
    out='<figure class="rubric"><table><caption>One-hour results from the 1 km along-track case</caption><thead><tr><th scope="col">Burn plan</th><th scope="col">Separation</th><th scope="col">Relative speed</th></tr></thead><tbody>'
    for a,b,c in [('No burns','2,568.4 m','2.011 m/s'),('Position-heavy','0.188 m','11.829 m/s'),('Overall-winning weights','16.0 m','0.037 m/s'),('Same plan, tighter tolerances','74.6 m','0.039 m/s')]:
        out+=f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>'
    return out+'</tbody></table><figcaption>Success required both separation within 1,000 m and relative speed within 1 m/s.</figcaption></figure>'
def sheet(x):
    title,*lines=x['aside']
    return '<aside class="evidence"><h2>'+esc(title)+'</h2><ul>'+''.join('<li>'+esc(v)+'</li>' for v in lines)+'</ul></aside>'
def art(x,i):
    if i==0: return photo()
    if i==1: return '<aside class="evidence"><h2>Across seven starting states</h2><p class="big torque">2 / 7</p><p>The best weights met both position and speed criteria in two runs.</p></aside>'
    if i in (3,4):
        img,alt,caption={3:('roller-concept.jpg','Side view of a wrist cuff, arm platform and supporting roller.','Recommended roller-support concept · Praxis I team design'),4:('bridge-built.jpg','The built blue box-girder model resting on the floor.','The completed CIV102 team bridge')}[i]
        return f'<figure class="imagefigure"><img src="{asset(img)}" alt="{alt}"><figcaption>{caption}</figcaption></figure>'
    return sheet(x)
for i,x in enumerate(rows):
    route=page_link(x)
    dark=i in (0,2,5,14,15)
    fg='dark' if dark else ('pale' if x['group'] in (0,1) else '')
    cat=x['group']
    s=f'<div class="{fg}"><div class="wrap"><a class="bread" href="{href("/work/#"+DATA["groups"][cat])}">← {esc(DATA["categories"][cat])}</a><div class="feature"><div><p class="kicker">{esc(x["meta"])}</p><h1>{esc(x["title"])}</h1><p class="lead">{esc(x["summary"])}</p></div>{art(x,i)}</div></div></div>'
    s+=f'<div class="wrap reading"><aside class="role"><h2>My contribution</h2><p>{esc(x["role"])}</p></aside><div class="article">'
    for j,(h,p) in enumerate(x['sections']):
        extra=''
        if i==0 and j==1: extra=audio()
        if i==1 and j==2: extra=table()
        if i==3 and j==1: extra='<p>In our comparisons, both the roller and dummy-marker concepts reduced smudging. The roller kept writing speed closer to the unsupported baseline, which helped us choose it.</p>'
        if i==4 and j==0: extra='<p>We put diaphragms closer together near the supports, where shear demand was higher. The final box-like section also used a double-layer top deck and an internal spine through the high-moment region.</p>'
        s+=f'<section><h2>{esc(h)}</h2><p>{esc(p)}</p>{extra}</section>'
    s+='</div></div><div class="wrap">'
    if x['links']: s+='<nav class="linkbox" aria-label="Project materials">'+''.join(link(l,urls[k]) for l,k in x['links'])+'</nav>'
    nxt=rows[(i+1)%len(rows)]
    s+='<nav class="backnext" aria-label="More work">'+link('← All work','/work/#'+DATA['groups'][cat])+link(nxt['title']+' →',page_link(nxt))+'</nav></div>'
    shell(x['title'],x['summary'],s,dark)
route='/about/'
s=f'<section class="dark band"><div class="wrap aboutgrid"><div><h1>{esc(about["title"])}</h1><p class="lead smallsection">{esc(about["intro"])}</p></div><div><p class="kicker">University of Toronto</p><h2 class="modest">Engineering Science</h2>{actions([("Explore my work","/work/"),("View résumé","/resume/")])}</div></div></section>'
s+=f'<div class="wrap split band"><section><h2 class="modest">{esc(about["raceTitle"])}</h2><p class="smallsection">{esc(about["race"])}</p>{link("My work with U of T Formula Racing",work(11))}</section><section><h2 class="modest">{esc(about["peopleTitle"])}</h2><p class="smallsection">{esc(about["people"])}</p>{actions([("Build Battle",work(14)),("The Shattered Fellowship",work(15))])}</section></div>'
s+=f'<section id="contact" class="contact pale band"><div class="wrap"><h2>Get in touch</h2><p class="measure lead">{esc(about["contact"])}</p>{link("hasnainheryani@gmail.com",urls["email"])}{actions([("LinkedIn",urls["linkedin"]),("GitHub",urls["github"])])}</div></section>'
shell('About & contact',about['intro'],s,True)
route='/resume/'
s=f'<div class="wrap rez last"><div class="head"><p class="kicker">Résumé</p><h1>Muhammad Hasnain Heryani</h1><p class="lead">Engineering Science · University of Toronto</p><p>{link("hasnainheryani@gmail.com",urls["email"])} · {link("GitHub",urls["github"])} · {link("LinkedIn",urls["linkedin"])}</p><div class="actions"><button class="print" type="button">Print or save as PDF</button>{link("Browse all work","/work/")}</div></div>'
s=s.replace('<button class="print"',f'<a class="button" href="{asset("Hasnain-Heryani-Resume.pdf")}" download>Download résumé PDF</a><button class="print"')
s+='<section><h2>Education</h2>'+small_list(DATA['education'])+'</section>'
for title,inds in [('Technical projects',[0,1,5,2]),('Experience',[10,11,12,13]),('Leadership',[14,15,16,17])]:
    s+='<section><h2>'+title+'</h2>'
    for i in inds:
        x=rows[i];s+='<article><h3>'+link(x['title'],work(i),'')+'</h3><div class="meta">'+esc(x['meta'])+'</div><p>'+esc(x['role'])+'</p></article>'
    s+='</section>'
s+='<section><h2>Recognition</h2>'+small_list(DATA['awards'])+'</section><section><h2>Skills</h2>'+small_list(DATA['skills'])+'</section></div>'
shell('Résumé','Education, selected projects, experience, leadership, recognition and technical skills.',s)
route='/404.html'
shell('Page not found','Continue to the work index or the homepage.',f'<section class="dark err"><div class="wrap"><p class="kicker">404</p><h1>Page not found.</h1><p class="lead smallsection">This link doesn’t lead to a portfolio page.</p>{actions([("Browse all work","/work/"),("Go to homepage","/")])}</div></section>',True)
(ROOT/'handoff/routes.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')

