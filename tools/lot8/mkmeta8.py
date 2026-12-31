import json,glob,re,datetime as dt
src=open('/home/claude/repo/tools/lot7/mkmeta.py').read()
C=eval(src[src.index('C={')+2:src.index('\nout=[]')]);U="https://www.bigmindacademy.com"
D={}
for f in sorted(glob.glob('d[0-9]*.py')):
    ns={};exec(open(f).read(),ns);D.update(ns['D'])
T={l.split()[4]:l.split()[3] for l in open('picks8.txt')}
N=json.load(open('num.json'));H=["08:00","12:30","15:30","18:30","21:00"];out=[]
for s,n in sorted(N.items(),key=lambda x:x[1]):
    d=D[s];i=n-112;day=dt.date(2027,1,1)+dt.timedelta(i//5);t=T[s];t="CCNA" if t=="SW" else t
    name,path,camp=C[t]
    if t=="BGP" or s=="acl_deny_implicite" and 0: name,path=("Les fondamentaux réseaux","/course/les-fondamentaux-reseaux")
    hook,tags=d['hook'],d['tags']
    hook2=hook if re.search(r'[.!?]$',hook) else hook
    desc=f"{hook}\n\n🎓 Le cours complet « {name} » : {U}{path}?utm_source=youtube&utm_medium=shorts&utm_campaign={camp}\n📚 Video Academy BigMind : +600 vidéos (réseau, sécurité, datacenter, cloud), 799 €/an : {U}/program/video-academy-1an?utm_source=youtube&utm_medium=shorts&utm_campaign=videoacademy\n▶ Mes cours Udemy : https://www.udemy.com/user/mayimbipharel/\n\n🔔 Abonne-toi : des concepts réseau chaque jour, expliqués par un formateur certifié CCIE.\n\n{tags} #shorts"
    title=f"{d['short']} | Réseau en 60 s #{n} #shorts"
    if len(title)>100: title=f"{d['short']} | Réseau #{n} #shorts"
    if len(title)>100: print("LONG",n,len(title),title)
    out.append(dict(n=n,file=f"{n}_{s}.mp4",date=str(day),time=H[i%5],theme=t,title=title,desc=desc,
      tiktok=f"{hook} Expliqué par un formateur certifié CCIE. {tags} #apprendresurtiktok",
      social=f"{hook} Expliqué en 60 secondes par un formateur certifié CCIE.\n📚 Formations : bigmindacademy.com/courses\n{tags} #bigmind",short=d['short']))
json.dump(out,open('lot8_meta.json','w'),ensure_ascii=False,indent=1);print(len(out),out[0]['date'],out[-1]['date'],out[-1]['time'])
