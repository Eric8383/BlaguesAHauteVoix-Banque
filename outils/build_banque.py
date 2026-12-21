import json,hashlib,re,sys,os,unicodedata
src=sys.argv[1]; out=sys.argv[2]; version=sys.argv[3]
THEMES=[("famille","Famille","👨‍👩‍👧",True),("enfants","Enfants","🧸",True),("animaux","Animaux","🐾",True),
("boulot","Boulot","💼",True),("informatique","Informatique","💻",True),("voiture","Voiture & route","🚗",True),
("docteur","Docteur","🩺",True),("ecole","École","🎒",True),("sport","Sport & foot","⚽",True),
("cuisine","Cuisine & resto","🍝",True),("toto","Toto","👦",True),("devinettes","Devinettes","❓",True),
("jeuxdemots","Jeux de mots","🔤",True),("absurde","Absurde","🌀",True),("science","Science & espace","🔭",True),
("regions","Régions & Sud","☀️",True),("vieuxcouple","Vieux couple","💑",True),("monsieurmadame","Monsieur & Madame","🎩",True),
("belges","Blagues belges","🍟",True),("humournoir","Humour noir léger","🖤",False)]
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',s)
seen={}; blagues=[]; dups=[]
for tid,_,_,_ in THEMES:
    p=os.path.join(src,tid+'.txt')
    for line in open(p,encoding='utf-8'):
        line=line.strip()
        if not line: continue
        if '||' in line: q,r=[x.strip() for x in line.split('||',1)]
        else: q,r=line,''
        k=norm(q)[:60]
        if k in seen: dups.append((tid,q,seen[k])); continue
        seen[k]=tid
        jid=hashlib.sha1((tid+'|'+q+'|'+r).encode()).hexdigest()[:10]
        b={"id":jid,"t":tid,"q":q}
        if r: b["r"]=r
        blagues.append(b)
data={"format":1,"version":version,"themes":[{"id":a,"nom":b,"icone":c,"famille":d} for a,b,c,d in THEMES],"blagues":blagues}
json.dump(data,open(out,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
for d in dups: print("DOUBLON",d)
from collections import Counter
c=Counter(b['t'] for b in blagues); print(dict(c)); print("TOTAL",len(blagues))
