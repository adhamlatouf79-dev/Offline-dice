import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
if 'id="dd"' in s:
    print("Déjà appliqué"); raise SystemExit
n=0
A=r'''<div class="item" id="item">▲ <img id="itimg" src="basegarama.png" alt="" onerror="this.style.display='none'"></div>'''
B=r'''<div class="itw">'''+A+r'''<div class="dd" id="dd"></div></div>'''
if A in s:
    s=s.replace(A,B,1); n+=1
JS=r'''const NAMES=["Garama","Garama arc-en-ciel","Dragon Cannoli","Skibidi"];
function pick(k){ii=k;$("itimg").style.display="";$("itimg").src=items[k]+".png";$("dd").classList.remove("on");[...$("dd").children].forEach((e,i)=>e.classList.toggle("sel",i==k))}
$("dd").innerHTML=items.map((m,k)=>`<div class="opt${k==ii?" sel":""}" data-k="${k}"><img src="${m}.png" alt="${NAMES[k]}" onerror="this.outerHTML='<span>'+this.alt+'</span>'"></div>`).join("");
$("item").onclick=e=>{e.stopPropagation();$("dd").classList.toggle("on")};
$("dd").onclick=e=>{const o=e.target.closest(".opt");if(o){e.stopPropagation();pick(+o.dataset.k)}};
document.addEventListener("click",()=>$("dd").classList.remove("on"));
'''
s,k=re.subn(r'\$\("item"\)\.onclick=\(\)=>\{[^}]*\};',lambda m:JS,s,count=1); n+=k
CSS=r'''
.itw{position:relative}
.item{cursor:pointer}
.dd{display:none;position:absolute;left:50%;transform:translateX(-50%);top:calc(100% + 6px);z-index:30;width:82px;padding:8px;background:#15151b;border:2px solid #3a3a42;border-radius:16px}
.dd.on{display:block}
.opt{height:66px;margin-bottom:4px;border:2px solid transparent;border-radius:12px;display:flex;align-items:center;justify-content:center;color:#fff;font:600 11px/1.1 Fredoka,sans-serif;text-align:center;cursor:pointer}
.opt:last-child{margin-bottom:0}
.opt.sel{border-color:#555;background:#25252c}
.opt img{max-width:56px;max-height:56px}
'''
s=s.replace("</style></head>",CSS+"</style></head>",1)
open(p,"w",encoding="utf-8").write(s)
print("OK",n,"/2",p)
