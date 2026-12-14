import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
n=0
for a,b in [('@keyframes shk{from{transform:rotate(-10deg) translateY(-6px)}to{transform:rotate(10deg) translateY(6px)}}',
             '@keyframes shk{from{transform:rotate(-2deg) translate(-1.5px,1px)}to{transform:rotate(2deg) translate(1.5px,-1px)}}'),
            ('animation:shk .16s ease-in-out infinite alternate','animation:shk .06s linear infinite alternate')]:
    if a in s: s=s.replace(a,b,1); n+=1
s=re.sub(r"test v\d+","test v12",s,count=1)
open(p,"w",encoding="utf-8").write(s)
print("OK",n,"/2",p)
