import re, os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
if "LANCEZ DES DÉS" in s:
    print("Déjà appliqué"); raise SystemExit
n=0
def rep(a,b):
    global s,n
    if a in s:
        s=s.replace(a,b,1); n+=1
    else:
        print("introuvable :",a[:40])
rep('<html lang="en">','<html lang="fr">')
rep('<h2>ROLL COLORED DICE</h2>','<h2>LANCEZ DES DÉS COLORÉS</h2>')
rep('<option value="d">Color Dice</option><option value="w">Wheel</option>','<option value="d">Dés de couleur</option><option value="w">Roue</option>')
rep('i+" DICE"','i+(i>1?" DÉS":" DÉ")')
rep('ID: <b id="rcode">------</b> - <u>Verify</u>','ID : <b id="rcode">------</b> - <u>Vérifier</u>')
rep('>ROLL AGAIN !<','>DÉROULER À NOUVEAU !<')
rep('>SPIN WHEEL !<','>FAIRE TOURNER LA ROUE !<')
BG='<select id="bg"><option value="Black">Noir</option><option value="Blue">Bleu</option><option value="Green">Vert</option><option value="Yellow">Jaune</option><option value="Red">Rouge</option><option value="Purple">Violet</option><option value="Orange">Orange</option></select>'
s,k=re.subn(r'<select id="bg">.*?</select>',lambda m:BG,s,count=1,flags=re.S); n+=k
N1='<div class="note"><span>📌</span><div>Tous les anciens streamers VIP ont été retirés afin de repartir à zéro. Pour devenir VIP, rejoignez notre <a href="https://discord.gg/d6AAGRGz">serveur Discord</a>.</div></div>'
N2='<div class="note"><span>⚠️</span><div>Méfiez-vous des imposteurs. Offline Dice n\'a qu\'un seul serveur <a href="https://discord.gg/d6AAGRGz">Discord</a> et un seul compte <a href="https://www.tiktok.com/@offline.dice">TikTok</a>. Nous n\'avons pas d\'application, et offline-dice.com est notre seul site web.</div></div>'
s,k=re.subn(r'<div class="note"><span>📌</span><div>.*?</div></div>',lambda m:N1,s,count=1,flags=re.S); n+=k
s,k=re.subn(r'<div class="note"><span>⚠[^<]*</span><div>.*?</div></div>',lambda m:N2,s,count=1,flags=re.S); n+=k
s=re.sub(r"test v\d+","test v17",s,count=1)
open(p,"w",encoding="utf-8").write(s)
print("OK",n,"/10",p)
