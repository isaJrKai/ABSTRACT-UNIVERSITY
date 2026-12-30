import re, json, html, sys, shutil, os
sys.path.insert(0, '/home/claude')
from c1 import C1
from c2 import C2
R = '/mnt/user-data/outputs/study-repo'
strip = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
md = lambda s: re.sub(r'\*\*?|<[^>]+>', '', s)
decks = []
for c in C1 + C2:
    decks.append(dict(g='Thinking Tools', t=strip(c['title']), s=strip(c['tag']), c=[[strip(q), strip(a)] for q, a in c['recall']]))
for f in sorted(os.listdir(R + '/topics')):
    text = open(R + '/topics/' + f, encoding='utf-8').read()
    group = text.split('\n')[0].lstrip('# ')
    for block in re.split(r'^## ', text, flags=re.M)[1:]:
        cards = block.split('### Flashcards')[1].split('###')[0]
        decks.append(dict(g=group, t=block.split('\n')[0], s=md(re.search(r'^> (.*)$', block, re.M).group(1)),
                          c=[[md(x) for x in l[2:].split(' :: ')] for l in cards.strip().split('\n')]))
data = json.dumps(decks, ensure_ascii=False).replace('</', '<\\/')
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Study Deck</title>
<meta name="claude:search" content="A flashcard study app on thinking skills, logic and reasoning. Pick a topic, flip each card and mark whether you knew it. Progress is kept in your browser.">
<style>
:root{color-scheme:light;--bg:#f5f3ee;--card:#fff;--ink:#1d2329;--mut:#69717a;--acc:#1f6f5c;--line:#ddd8cd;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark;--bg:#14181b;--card:#1e2428;--ink:#eceae4;--mut:#9aa3ab;--acc:#62c4a8;--line:#323a40}}
:root[data-theme=dark]{color-scheme:dark;--bg:#14181b;--card:#1e2428;--ink:#eceae4;--mut:#9aa3ab;--acc:#62c4a8;--line:#323a40}
*{box-sizing:border-box}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:34rem;margin:auto;padding:1rem}h1{font-size:1.4rem;margin:.3rem 0}h2{font-size:.8rem;color:var(--acc);text-transform:uppercase;margin:1.2rem 0 .4rem}
button{font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:.7rem .9rem;cursor:pointer}
.row{display:flex;justify-content:space-between;gap:.5rem;width:100%;text-align:left;margin:.35rem 0}small{color:var(--mut)}
#card{width:100%;min-height:15rem;font-size:1.2rem;margin:1rem 0}.two{display:grid;grid-template-columns:1fr 1fr;gap:.5rem}.yes{background:var(--acc);color:var(--bg)}
</style></head><body><main id="m"></main><script>
const D=__DATA__,m=document.getElementById('m');let k={};
try{k=JSON.parse(localStorage.getItem('known'))||{}}catch(e){}
const save=()=>{try{localStorage.setItem('known',JSON.stringify(k))}catch(e){}};
const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text)e.textContent=text;if(cls)e.className=cls;return e};
const btn=(text,fn,cls)=>{const b=el('button',text,cls);b.onclick=fn;return b};
const id=(d,c)=>d.t+'|'+c[0];
function home(){m.replaceChildren(el('h1','Study Deck'),el('small','Tap a topic. Cards you miss come back.'));
 m.append(btn('Mix: 15 cards I have not learned',()=>run(D.flatMap(d=>d.c.map(c=>[d,c])).filter(x=>!k[id(...x)]).sort(()=>Math.random()-.5).slice(0,15)),'row yes'));
 let g='';for(const d of D){if(d.g!==g)m.append(el('h2',g=d.g));const b=btn('',()=>run(d.c.map(c=>[d,c])),'row');
 b.append(el('span',d.t),el('small',d.c.filter(c=>k[id(d,c)]).length+'/'+d.c.length));m.append(b)}scrollTo(0,0)}
function run(q){if(!q.length)return home();const [d,c]=q[0];let shown=false;
 const card=btn(c[0],()=>{shown=!shown;card.textContent=shown?c[1]:c[0]});card.id='card';
 const two=el('div','','two');
 two.append(btn('Again',()=>{delete k[id(d,c)];save();run(q.slice(1).concat([q[0]]))}),btn('I knew it',()=>{k[id(d,c)]=1;save();run(q.slice(1))},'yes'));
 m.replaceChildren(btn('← Topics',home),el('h2',d.t),el('small',d.s),card,two,el('small',q.length+' left. Tap the card to flip it.'));scrollTo(0,0)}
home();
</script></body></html>'''.replace('__DATA__', data)
open(R + '/study-app.html', 'w', encoding='utf-8').write(page)
os.makedirs(R + '/source', exist_ok=True); os.makedirs(R + '/pdf', exist_ok=True)
for f in ['c1.py', 'c2.py', 'build.py']:
    shutil.copy('/home/claude/' + f, R + '/source/' + f)
shutil.copy('/home/claude/app/make.py', R + '/source/make_app.py')
shutil.copy('/mnt/user-data/outputs/Thinking_Tools_Study_Notes.pdf', R + '/pdf/')
open(R + '/README.md', 'w', encoding='utf-8').write('''# Study library

- study-app.html: flashcard app (open in any browser)
- pdf/Thinking_Tools_Study_Notes.pdf: the 16 thinking concepts
- topics/01-logic-and-reasoning.md: 6 topics, finished
- source/: scripts and earlier content

## Still to write
Topics: Empirical evidence, Egocentric predicament, Ontological reductionism, Qualia, Hard problem of consciousness,
Terminal lucidity, Construal level theory, Stoicism vs Epicureanism, Omphalos hypothesis, Chronocentric illusion,
Doomsday argument, Fractal holographic universe, Lorentz factor, Brachistochrone, Collatz conjecture,
Belphegor's prime, Geometric abstraction, Neoplasticism, Tensegrity sculpture.

Books: Nevanlinna, Space, Time and Relativity; Melton (ed.), Encyclopedia of Occultism & Parapsychology;
Royle, The Flying Mathematicians of World War I; Monkhouse & Wilkinson, Maps and Diagrams; Bassett, Anti-Computing;
Isaacs, The Survival of God in the Scientific Age; Ashby, An Introduction to Cybernetics; Processed World (magazine);
Foster, Computer Architecture; Karmanov, Mathematical Programming.
Note: "A Practical Guide to Walking Through Walls" is an artwork by KARBORN, not a book.

Outputs still to make: topics PDF, bookshelf PDF, slides, printable cards.
''')
print(len(decks), sum(len(d['c']) for d in decks))
