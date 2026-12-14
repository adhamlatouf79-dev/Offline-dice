import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
def sub(pat,new,flags=0):
    global s
    s,n=re.subn(pat,lambda m:new,s,count=1,flags=flags)
    if not n: print("INTROUVABLE:",pat[:50])

sub(r"const die=\(c,s\)=>[^\n]*",
 'const die=(c,s)=>{const p=Math.round(s*.09),w=s-2*p,d=Math.round(s*.18),o=Math.round((w-d)/2);return `<div class="die" style="width:${s}px;height:${s}px;padding:${p}px;border-radius:${Math.round(s*.24)}px"><b style="display:block;position:relative;width:${w}px;height:${w}px;background:${c};border-radius:${Math.round(s*.2)}px"><u style="position:absolute;left:${o}px;top:${o}px;width:${d}px;height:${d}px;border-radius:50%;background:#fff"></u></b></div>`};')
sub(r"const size=n=>[^\n]*","const size=n=>n<=4?80:n<=12?50:34;")

sub(r'\$\("roll"\)\.onclick=\(\)=>\{.*?st\.t\+=n;stats\(\);render\(\)\},1900\)\};',
'''$("roll").onclick=()=>{playRoll();const a=active(),n=+$("n").value,r=[];for(let i=0;i<n;i++)r.push(a[rnd(a.length)]);
 const sz=size(n),draw=f=>$("glr").innerHTML=r.map(c=>die(f?ALL[c]:"#e6e6e6",sz)).join("");
 $("glr").className="shake";draw(false);setTimeout(()=>{$("glr").className="pop";draw(true)},1100);
 if(!bgOK&&!$("gl").querySelector("svg")){const s=$("scn").cloneNode(true);s.removeAttribute("id");$("gl").prepend(s)}
 $("gl").style.display="flex";
 setTimeout(()=>{$("gl").style.display="none";
  $("dice").innerHTML=r.map(c=>die(ALL[c],sz)).join("");
  const row=document.createElement("div");row.className="row";row.innerHTML=r.map(c=>`<i style="background:${ALL[c]}"></i>`).join("");
  $("last").prepend(row);while($("last").children.length>25)$("last").lastChild.remove();
  st.t+=n;stats();render()},1900)};''',re.S)

b='\nlet bgOK=true;{const t=new Image();t.onerror=()=>bgOK=false;t.src="goodluck.jpg"}'
s=s.replace(b,"")
s=s.replace("const $=id=>document.getElementById(id);","const $=id=>document.getElementById(id);"+b,1)

sub(r"#gl\{[^}]*\}","#gl{position:fixed;inset:0;z-index:20;display:none;flex-direction:column;align-items:center;justify-content:center;gap:34px;padding-top:8vh;background:#000 url(goodluck.jpg) center bottom/cover no-repeat}")
sub(r"#gl \.r\{[^}]*\}","#gl .r{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;padding:0 10px}")
if "@keyframes shk" not in s:
    s=s.replace(".ver{","@keyframes shk{from{transform:rotate(-10deg) translateY(-6px)}to{transform:rotate(10deg) translateY(6px)}}\n@keyframes pop{0%{transform:scale(.7)}60%{transform:scale(1.15)}100%{transform:scale(1)}}\n#glr.shake .die{animation:shk .16s ease-in-out infinite alternate}\n#glr.pop .die{animation:pop .3s ease-out}\n.ver{",1)
sub(r'<div class="ttl" style="font-size:\d+px">','<div class="ttl" style="font-size:34px">')
sub(r"test v\d+","test v9")
open(p,"w",encoding="utf-8").write(s)
print("OK",p)
