import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
new='const size=n=>{const g=10,f=Math.floor((Math.min(innerWidth,540)-64-(n-1)*g)/n);return f>=30?Math.min(80,f):n<=12?50:34};'
s,k=re.subn(r"const size=n=>[^\n]*",lambda m:new,s,count=1)
s=re.sub(r"test v\d+","test v10",s,count=1)
open(p,"w",encoding="utf-8").write(s)
print("OK" if k else "INTROUVABLE",p)
