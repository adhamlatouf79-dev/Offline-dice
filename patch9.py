import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
msgs='const MSG=["VOUS ÊTES CUIT...","DÉMARRAGE...","DÉS HORS LIGNE AU TOP !","BONNE CHANCE :)","GÉNIAL !"];'
n=0
s,k=re.subn(r'<div class="ttl"[^>]*>[^<]*</div>','<div class="ttl" id="glt" style="font-size:34px">BONNE CHANCE :)</div>',s,count=1); n+=k
if "const MSG=" in s:
    s=re.sub(r"const MSG=\[.*?\];",lambda m:msgs,s,count=1); n+=1
else:
    s=s.replace('$("roll").onclick=()=>{',msgs+'$("roll").onclick=()=>{',1); n+=1
if '$("glt").textContent' not in s:
    s=s.replace('$("gl").style.display="flex";','$("glt").textContent=MSG[rnd(MSG.length)];$("gl").style.display="flex";',1); n+=1
s=re.sub(r"test v\d+","test v15",s,count=1)
open(p,"w",encoding="utf-8").write(s)
print("OK",n,"/3",p)
