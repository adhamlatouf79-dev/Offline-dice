import os
p="index.html" if os.path.exists("index.html") else os.path.expanduser("~/site/index.html")
s=open(p,encoding="utf-8").read()
if "COMMENT FONCTIONNE" in s:
    print("Déjà appliqué"); raise SystemExit
a=s.find('<div class="info"><h2>HOW DOES OFFLINE')
b=s.find('<div class="foot">')
if a<0 or b<a or "colorListFr" not in s:
    print("ERREUR : repères introuvables"); raise SystemExit
INFO=r'''<div class="info"><h2>COMMENT FONCTIONNE OFFLINE DICE ?</h2>
 <p>Offline Dice propose des lancers de dés numériques personnalisés grâce à un moteur
 de hasard impartial qui donne à chaque couleur exactement les mêmes chances de tomber.
 Il suffit d'appuyer sur « DÉROULER À NOUVEAU ! » quand vous êtes prêt à lancer les dés.</p>
 <p class="c">Personnalisez votre partie en lançant de 1 à 100 dés à la fois.
 Chaque dé à 6 faces présente <span id="nc"></span> couleurs vives :<br><span class="cl"></span></p></div>
<div class="info"><h2>À PROPOS DE NOUS</h2>
 <p>Offline-Dice.com a été créé pour offrir le simulateur de dés numériques ultime, avec des
 dés de couleur personnalisés, une roue interactive et un hasard 100 % équitable.
 Profitez d'une expérience fluide, pensée pour les streamers et les jeux de hasard.</p></div>
<div class="info"><h2>COMMENT FONCTIONNE LE HASARD ?</h2>
 <p>Chaque lancer utilise un générateur de nombres pseudo-aléatoires cryptographiquement
 sécurisé (CSPRNG). Chaque couleur activée a exactement la même probabilité de tomber,
 et les couleurs activées sont toujours indiquées sur cette page.</p></div>

'''
s=s[:a]+INFO+s[b:]
s=s.replace('document.querySelector(".cl").innerHTML=colorList(a);','document.querySelector(".cl").innerHTML=colorListFr(a);',1)
s=s.replace('["","one","two","three","four","five","six"]','["","une","deux","trois","quatre","cinq","six"]',1)
open(p,"w",encoding="utf-8").write(s)
print("OK",p)
