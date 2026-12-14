import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
new='const MSG=["VOUS ÊTES CUIT...","DÉMARRAGE...","DÉS HORS LIGNE AU TOP !","BONNE CHANCE :)","GÉNIAL !"];'
s,k=re.subn(r"const MSG=\[.*?\];",lambda m:new,s,count=1)
s=s.replace('>GOOD LUCK :)</div>','>BONNE CHANCE :)</div>',1)
s=re.sub(r"test v\d+","test v14",s,count=1)
open(p,"w",encoding="utf-8").write(s)
print("OK" if k else "ERREUR : lance patch7.py d'abord",p)
