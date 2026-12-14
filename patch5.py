import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
n=0
for a,b in [('$("glr").className="shake";','$("glr").classList.remove("pop");$("glr").classList.add("shake");'),
            ('$("glr").className="pop";','$("glr").classList.remove("shake");$("glr").classList.add("pop");'),
            ('#gl .r{','#gl .r,#glr{')]:
    if a in s: s=s.replace(a,b,1); n+=1
s=re.sub(r"test v\d+","test v11",s,count=1)
open(p,"w",encoding="utf-8").write(s)
print("OK",n,"/3",p)
