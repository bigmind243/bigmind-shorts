import json
ns={};exec(open('meta7.py').read(),ns);META=ns['META']
P=json.load(open('plan7.json'));N=json.load(open('numbers.json'))
U="https://www.bigmindacademy.com"
C={"ACI":("Maîtrise de Cisco ACI","/course/matrise-de-cisco-aci-librez-le-potentiel-de-votre-data-center","aci"),
"SDWAN":("Cisco SD-WAN","/course/cisco-sdwan-basique","sdwan"),
"OSPF":("OSPF","/course/ospf","ospf"),
"ISE":("Cisco ISE avancé","/course/cisco-ise-avance","ise"),
"BGP":(None,None,"bgp"),
"AWS":("AWS Networking","/course/aws-networking","aws"),
"CCNA":("Cisco IOS Switch","/course/howto-cisco-ios-switch","switching"),
"BASE":("Les fondamentaux réseaux","/course/les-fondamentaux-reseaux","fondamentaux")}
out=[]
for p in P:
    s=p['slug'];short,hook,tags=META[s];n=p['n'];t=p['t']
    if t not in C: t="BASE"
    if p['badge'].endswith("SWITCHING"): t="CCNA"
    name,path,camp=C[t]
    if s.startswith("bgp"): name,path=("Les fondamentaux réseaux","/course/les-fondamentaux-reseaux")
    tl=tags.split()
    desc=f"{hook}\n\n🎓 Le cours complet « {name} » : {U}{path}?utm_source=youtube&utm_medium=shorts&utm_campaign={camp}\n📚 Video Academy BigMind : +600 vidéos (réseau, sécurité, datacenter, cloud), 799 €/an : {U}/program/video-academy-1an?utm_source=youtube&utm_medium=shorts&utm_campaign=videoacademy\n▶ Mes cours Udemy : https://www.udemy.com/user/mayimbipharel/\n\n🔔 Abonne-toi : des concepts réseau chaque jour, expliqués par un formateur certifié CCIE.\n\n{tags} #shorts"
    title=f"{short} | Réseau en 60 s #{n} #shorts"
    if len(title)>100: print("LONG",n,len(title),title)
    out.append(dict(n=n,file=f"{n}_{s}.mp4",date=N[s]['date'],time=N[s]['time'],title=title,desc=desc,
      tiktok=f"{hook} Expliqué par un formateur certifié CCIE. {tags} #apprendresurtiktok",
      social=f"{hook} Expliqué en 60 secondes par un formateur certifié CCIE.\n📚 Formations : bigmindacademy.com/courses\n{tags} #bigmind",short=short))
json.dump(out,open('lot7_meta.json','w'),ensure_ascii=False,indent=1);print(len(out),out[0]['date'],out[-1]['date'],out[-1]['time'])
