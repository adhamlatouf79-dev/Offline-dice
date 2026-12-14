import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
if "addHist" in s:
    print("Déjà appliqué",p); raise SystemExit
i=s.find('<div class="stat">')
j=s.find('<div class="info"><h2>HOW DOES')
if i<0 or j<0:
    print("ERREUR : repères introuvables",p); raise SystemExit

CSS=r'''
body{padding-bottom:150px}
.bx{margin:0 -6px}
.stat{max-width:none;margin:16px 0 0;border:2px solid #34343c;border-radius:16px;background:#0a0a0f;padding:12px}
.col{gap:2px}.col button{font:700 15px/1.25 Fredoka,sans-serif;padding:2px 4px}
.item{width:60px;height:42px;border-width:2px;border-radius:12px;font-size:11px}.item img{max-width:34px;max-height:34px}
.mid{gap:6px}
#val{font:400 34px 'Lilita One',sans-serif;text-shadow:1px 1px 0 #333}
#reset{border:2px solid #777;border-radius:20px;padding:3px 14px;font:700 11px Fredoka,sans-serif;letter-spacing:1px}
.pills{max-width:none;margin:14px 0 0;padding:0;gap:8px}
.pill{display:flex;align-items:center;gap:8px;text-align:left;font:600 12.5px/1.2 Fredoka,sans-serif;padding:10px;border:2px solid #34343c;border-radius:16px;background:#0a0a0f}
.pill em{font-style:normal;font-size:20px}.pill span{flex:1}
.pill b{font:700 15px Fredoka,sans-serif;color:#ffd400}
.pill i{flex:none;width:18px;height:18px;margin:0}
.goal{max-width:none;margin:14px 0 0;border:2px solid #0b7a86;border-radius:16px;padding:12px;background:#0a1d2b}
.goal .t{font:700 13px Fredoka,sans-serif;align-items:center;gap:6px}
.goal .t em{font:700 14px Fredoka,sans-serif;color:#00d4ff}
.bar{height:9px;margin:9px 0}
.goal small{font:italic 400 10px/1.3 Fredoka,sans-serif;gap:8px;align-items:center}
.goal small i{flex:1;font-style:italic;color:#8fa3b0}
.goal small span{flex:1;font:600 11px/1.3 Fredoka,sans-serif;color:#fff;font-style:normal}
.goal small b{font:700 11px Fredoka,sans-serif;color:#ffd400}
#poss{font:600 17px/1.3 Fredoka,sans-serif;margin:22px 4px 8px}
#poss span{font-family:Fredoka,sans-serif;font-weight:700}
.bx .hd{max-width:none;margin:20px 0 10px;font:700 14px Fredoka,sans-serif;letter-spacing:2px}
#last{max-width:none;margin:0;border:2px solid #34343c;border-radius:16px;padding:8px;gap:6px;background:#0a0a0f}
.hr{display:flex;align-items:center;gap:8px;padding:7px 8px;border:2px solid #2b2b33;border-radius:14px;background:#0c0c11}
.hr:first-child{border-color:#e8c200;background:#2a2200}
.hn{flex:none;min-width:42px;text-align:center;padding:4px 5px;border:2px solid #1d5f84;border-radius:9px;background:#0b2233;color:#18b4ff;font:700 13px Fredoka,sans-serif}
.hd2{display:flex;flex-wrap:wrap;gap:5px;flex:1}
.hl{display:none}
.hr:first-child .hl{display:block;flex:0 0 34%;color:#ffd400;font:700 11px/1.25 Fredoka,sans-serif;text-transform:uppercase}
.hr:nth-child(n+4){opacity:.55}.hr:nth-child(n+8){opacity:.4}
.foot{gap:7px 8px;padding:9px 8px 10px}
.foot a,.foot span{padding:9px 16px;font:400 13px/16px 'Lilita One',Impact,sans-serif;letter-spacing:1.5px}
.foot .vip,.foot .lang{padding:6px 14px}
'''

BLOCK=r'''<div class="bx">
<div class="stat"><div class="col neg"><button>-1</button><button>-0,25</button><button>-5</button><button>-10</button></div>
 <div class="mid"><div class="item" id="item">▲ <img id="itimg" src="basegarama.png" alt="" onerror="this.style.display='none'"></div><div id="val">+0</div><button id="reset">↺ RÉINITIALISER</button></div>
 <div class="col pos"><button>+1</button><button>+0,25</button><button>+5</button><button>+10</button></div></div>
<div class="pills"><div class="pill"><em>🎲</em><span>Rouleaux du jour :</span><b id="today">15</b></div><div class="pill"><i></i><span>Utilisateurs en ligne :</span><b>388</b></div></div>
<div class="goal"><div class="t"><span>🌍 Objectif mondial : 500 000 dés lancés</span><em id="pct">100%</em></div><div class="bar"><div id="fill" style="width:100%"></div></div>
 <small><i>Mise à jour toutes les 30 secondes | Réinitialisation sous 24 heures</i><span>Nombre total de tirages mondiaux : <b id="tot">500 000</b> / 500 000</span></small></div>
<div id="poss"></div>
<div class="hd">25 DERNIERS ROULEAUX</div><div id="last"></div>
</div>
</div>
<div class="ver" style="text-align:center;margin:-4px 0 12px">test v16</div>

'''

HELPERS=r'''const FR={Red:"rouge",Orange:"orange",Yellow:"jaune",Green:"vert",Blue:"bleu",Purple:"violet"};
function colorListFr(a){const w=a.map(c=>`<span style="color:${ALL[c]}">${FR[c]}</span>`);return w.length<2?w.join("")+" .":w.slice(0,-1).join(" , ")+" et "+w[w.length-1]+" ."}
function addHist(r){const row=document.createElement("div");row.className="hr";row.innerHTML='<span class="hn"></span><div class="hd2">'+r.map(c=>die(ALL[c],24)).join("")+'</div><span class="hl">Dernier rouleau</span>';$("last").prepend(row);while($("last").children.length>25)$("last").lastChild.remove();[...$("last").children].forEach((e,i)=>{e.querySelector(".hn").textContent="#"+(i+1)})}
'''

pre=re.sub(r"</div>\s*$","",s[:i])
s=pre+BLOCK+s[j:]
s=s.replace("</style></head>",CSS+"</style></head>",1)
s=s.replace('v+=parseFloat(b.textContent)','v+=parseFloat(b.textContent.replace(",","."))',1)
s=s.replace('const fmt=x=>(x<0?"":"+")+(+x.toFixed(2));','const fmt=x=>(x<0?"":"+")+String(+x.toFixed(2)).replace(".",",");',1)
s=re.sub(r"function stats\(\)\{[^}]*\}",lambda m:'function stats(){$("today").textContent=15+st.t;localStorage.setItem("od_st",JSON.stringify(st))}',s,count=1)
s=s.replace('"Possible colors are: "+colorList(a)','"Les couleurs possibles sont : "+colorListFr(a)',1)
s,k=re.subn(r'const row=document\.createElement\("div"\);row\.className="row";.*?\$\("last"\)\.lastChild\.remove\(\);',lambda m:'addHist(r);',s,count=1,flags=re.S)
s=s.replace('function colorList(a){',HELPERS+'function colorList(a){',1)
s=s.replace('>VIP Login<','>Connexion VIP<',1).replace('🌐 English ▲','🌐 Anglais ▲',1).replace('>Our TikTok<','>Notre TikTok<',1).replace('>Our Discord<','>Notre Discord<',1)
open(p,"w",encoding="utf-8").write(s)
print("OK" if k else "ATTENTION historique non remplacé",p)
