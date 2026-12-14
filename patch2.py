import os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    if a not in s: print("INTROUVABLE:",a[:60]); return
    s=s.replace(a,b,1)

rep("justify-content:center;gap:34px;background:#000}","justify-content:center;gap:34px;padding-top:8vh;background:#000 url(goodluck.jpg) center bottom/cover no-repeat}")
rep("#gl .r{display:flex;flex-wrap:wrap;gap:12px","#gl .r{display:flex;flex-wrap:wrap;gap:10px")
rep('<div class="ttl" style="font-size:54px">','<div class="ttl" style="font-size:34px">')
rep("n==1?110:n<=4?70:","n<=4?80:")
rep("d=Math.round(s*.2)","d=Math.round(s*.18)")
rep('"#e3e3e3"','"#e6e6e6"')
rep('if(!$("gl").querySelector("svg")){','if(!bgOK&&!$("gl").querySelector("svg")){')
rep('const $=id=>document.getElementById(id);','const $=id=>document.getElementById(id);\nlet bgOK=true;{const t=new Image();t.onerror=()=>bgOK=false;t.src="goodluck.jpg"}')
rep("test v7","test v8")
open(p,"w",encoding="utf-8").write(s)
print("OK",p)
