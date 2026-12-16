import json,re,os,sys,difflib,types
src=open('gen_short.py').read().replace('\nmain()\n','\n'); g=types.ModuleType('g'); exec(compile(src,'g','exec'),g.__dict__)
G=[(r"anycast gateway","anycast gateway"),(r"\bMab\b","MAB"),(r"routers?\b(?! ID)",lambda m:"routeurs" if m[0].endswith('s') else "routeur"),(r"spouffer","spoofer"),(r"contrôles? plan\b","control plane"),(r"management plan\b","management plane"),(r"\ble lift\b","le leaf"),(r"l'autre lift","l'autre leaf"),(r"quel lift","quel leaf"),(r"transporte locator","Transport Locator"),(r"T-LOCK|\bTLOC\b","TLOC"),(r"KJ","4G"),(r"spaning tree|span intree","spanning tree"),(r"switches","switchs"),(r"rédondance","redondance"),(r"MAC adresse","adresse MAC"),(r"\bsa adresse","son adresse"),(r"\b[Ll]a adresse","l'adresse"),(r"LIESSE|LISE","L'ISE"),(r"lotes paquets","Hello packets"),(r"récaputilatif","récapitulatif"),(r"PIRING-LA|Piring là","peering-là"),(r"PIRING|Piring","peering"),(r"réfuser","refuser"),(r"récevoir","recevoir"),(r"régrouper","regrouper")]
F={37:[("sites distant","sites distants"),("Admettant","Admettons"),("Buig","Bouygues"),("changer des","changer d'"),("d' opérateurs","d'opérateurs"),("répondrait à faire","permettrait de faire")],
38:[("comme mon PC1","quand mon PC1"),("je sois un support du","j'ai un support du"),("de ses imprimantes","de ces imprimantes"),("ne peut pas constituer","ne peut pas constituer")],
39:[("s'est dit, bon","se dit, bon"),("de gens que lui","des gens que lui"),("C'est n'est seulement qu'à ce routeur là","C'est seulement à ces routeurs-là"),("c'est n'est qu'à ce deux","ce n'est qu'à ces deux"),("dexinated","designated"),("c'est là, comme","celui-là, comme"),("que tout le monde envoie","que tout le monde envoie")],
40:[("les tenants, c'est quoi","le tenant, c'est quoi"),("c'est que les tenants, c'est juste","c'est que le tenant, c'est juste"),("ces tenants-là n'est","ce tenant-là n'est")],
41:[("admettant","admettons"),("surtout sur l'ont de BGP qui sont montés entre internet","surtout sur les BGP qui sont montés sur internet"),("il y avait","il y a"),("ce routeur là, ok","ces routeurs-là, ok"),("d'épreindre le","de prendre la"),("isurper","usurper"),("connus que de deux","connus que des deux"),("c'est lui-ci, configurez","celui-ci configure"),("sera sécurisé.","sera sécurisée."),("s'il reçoit le paquet","s'il envoie le paquet")],
42:[("que une","qu'une"),("entre qui sort dans","qui entre et qui sort de"),("qu'il soit disponible","qu'ils soient disponibles"),("serveurs là servent des","serveurs-là seront des"),("serront","seront"),("j'ai des six de","j'ai décidé de"),("des ressources de serveurs","des ressources, des serveurs")],
43:[("de ces côtés ici","de ce côté-ci"),("écoutez-moi, chaque par défaut","écoute, moi, par défaut"),("j'ai vu envoyer","je vais envoyer"),("un feature","une valeur"),("que c'est tunnel et down","que ce tunnel est down"),("mille millisecondes","1000 millisecondes")],
44:[("au fait","en fait"),("entrangé","en jeu"),("l'un de port","l'un des ports"),("connectées","connectés"),("redondée","redondante"),("éviter ce bout","éviter cette boucle")],
45:[("pouvons le régrouper","pouvons les regrouper"),("pouvons le regrouper","pouvons les regrouper"),("régroup","regroup"),("même paramètres","mêmes paramètres"),("même politique","mêmes politiques"),("en instant","un instant")],
46:[("tout le chemin, pour lui plutôt","pour lui"),("remarque qu'il y a","regarde"),("permet de calculer","calcule"),("valeur faible","valeur la plus faible"),("ou bien, de déterminer","ou bien détermine")],
47:[("d'entreprises","d'entreprise"),("câble de le","câble et le"),("est où et à","est à"),("Quand j'y suis","Quand je suis"),("m'éconnecter","me connecter"),("m'éramener","me ramener"),("je mets l'interne","en interne")],
48:[("En niveau","Au niveau"),("comment est-ce qu'il est fait","comment c'est fait"),("des routes réflecteurs","des route reflectors"),("entre le routeur. Non","entre les routeurs. Non")],
49:[("route routeur R3","route au routeur R3"),("ne le vois pas","ne l'envoie pas"),("m'en fous","m'en moque")],
50:[("l'un de lien","l'un des liens"),("ce deux liens","ces deux liens"),("Et ce, ça","Et ça"),("le switch connecté entre le deux","les switchs connectés entre eux"),("il n'y a zéro boucle","il y a zéro boucle"),("Donc c'est que EtherChannel va faire","Ce que l'EtherChannel va faire")],
51:[("Les concepts dont","Le concept dont"),("votre serveur s'y trouve","votre serveur se trouve"),("10.10.1","10.0.0.1"),("10.0.1.1","10.0.0.1"),("des gateway","des gateways"),("d'échanger","de changer"),("s'y trouvent","se trouvent"),("ça s'appelle","qui s'appelle")],
52:[("les tables et routes","les tables de routes"),("ces subnets là","ce subnet-là"),("le verre l'élément","vers l'élément"),("c'est IG,","c'est IGW,"),("0 slash 0","0.0.0.0/0"),("si tu vas communiquer","si tu veux communiquer")],
53:[("Mais non,","Maintenant,"),("n'envoie plus des","n'envoie plus de"),("reçois plus des","reçois plus de"),("attendre quatre","attendre 4"),("attend quatre","attend 4")],
54:[("admettant","admettons"),("route A","route"),("certains petits check ou bien certains petits facteurs","certainty factor, ou bien des facteurs de certitude"),("qui permet de","qui permettent de"),("Profine","profiling")],
55:[("au fait de TLOC","en fait du TLOC"),("même paramètre, le même critère","mêmes paramètres, les mêmes critères"),("n'ont pas le mêmes","n'ont pas les mêmes"),("c'est square SD1","dans Cisco SD-WAN"),("Ok, alors","Alors")],
56:[("puisse le mettre le port","puisse mettre le port"),("les coupez avec","le couplez avec"),("envoient le BPDU","envoient des BPDU"),("jamais le BPDU","jamais de BPDU")],
57:[("des l'EPG","de l'EPG"),("serveur des EPG web pourra","serveur de l'EPG web ne pourra"),("de EPG database","de l'EPG database"),("au contrat","aux contrats"),("ce que le 2 EPG puissent s'épargner","ce que les 2 EPG puissent se parler")],
58:[("pour moi je dis non, c'est pas un souci. En fait plutôt, c'est un souci","pour moi, je dis non. En fait, c'est un souci"),("eBGP","iBGP")],
59:[("C'est que je me répucie à retenir","Ce que j'aimerais que tu retiennes"),("ce deux routeurs","ces deux routeurs"),("La première de choses","La première des choses"),("la première de choses","la première des choses"),("le deux routeurs","les deux routeurs"),("c'est GR2","c'est R2"),("identité là","identité-là"),("s'ébaser","se baser"),("cet identifier","cet identifiant"),("router ID","Router ID")],
60:[("n'est parlé que entre","n'est parlé qu'entre"),("parlé entre","parler entre")],
61:[("c'est que les gens font","ce que les gens font"),("monde pass","mot de passe"),("attaque l'équipement","accède à l'équipement")]}
def fix(words,n):
    toks=[];
    for s,e,w in words:
        if w.startswith(' ') or not toks: toks.append([s,e,w.strip()])
        else: toks[-1][2]+=w; toks[-1][1]=e
    toks=[t for t in toks if t[2]]
    txt=' '.join(t[2] for t in toks)
    for a,b in G: txt=re.sub(a,b,txt)
    for a,b in F.get(n,[]):
        if a not in txt: print('  !! absent',n,repr(a))
        txt=txt.replace(a,b)
    txt=re.sub(r',? ok \?(?= ?[A-Z]|$)','.',txt,flags=0); txt=re.sub(r'(?<=[.?!]) Ok \?','',txt); txt=txt.replace("contrôler, L'ISE","contrôler, l'ISE").replace('designated routeur','designated router'); txt=re.sub(r'\s+([?!:;»])',r' \1',txt); txt=re.sub(r'\s+',' ',txt).strip()
    txt=re.sub(r' ([?!:;»])',' \\1',txt); txt=re.sub('« ','« ',txt)
    new=txt.split(' '); old=[t[2] for t in toks]; out=[]
    norm=lambda x:re.sub(r'\W','',x.lower())
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[norm(x) for x in old],[norm(x) for x in new],autojunk=False).get_opcodes():
        if op=='equal': out+=[[toks[i1+k][0],toks[i1+k][1],new[j1+k]] for k in range(i2-i1)]
        elif j2>j1:
            if i2>i1: a,b=toks[i1][0],toks[i2-1][1]
            else: a=out[-1][1] if out else 0; b=toks[i1][0] if i1<len(toks) else a+.3
            if b<=a: b=a+.1*(j2-j1)
            st=(b-a)/(j2-j1); out+=[[a+st*k,a+st*(k+1),new[j1+k]] for k in range(j2-j1)]
    for k in range(1,len(out)): out[k][0]=max(out[k][0],out[k-1][0]+.02)
    return out,txt
def ass(words,path):
    # reuse build_ass without its merge rules
    g.build_ass(words,{},path)
if __name__=='__main__':
    P=json.load(open('plan.json')); only=[int(x) for x in sys.argv[2:]]
    for p in P:
        if only and p['n'] not in only: continue
        w,t=fix(json.load(open(f"clips/{p['id']}.json")),p['n'])
        if sys.argv[1]=='text': print(p['n'],t,'\n'); continue
        out=f"out/{p['id']}.mp4"; os.makedirs('out',exist_ok=True)
        if os.path.exists(out) and not only: continue
        wd=f"work/{p['id']}"; os.makedirs(wd,exist_ok=True); clip=f"clips/{p['id']}.mp4"
        ass(w,f"{wd}/subs.ass"); g.overlay_png(p,f"{wd}/bg.png"); g.endcard_png(f"{wd}/end.png")
        dur=float(g.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",clip]).stdout); E=g.END_DUR
        vh=int(g.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=height","-of","csv=p=0",clip]).stdout.strip().strip(','))
        y=g.VID_Y+(g.VID_H-vh)//2
        g.run(["ffmpeg","-y","-loglevel","error","-loop","1","-framerate","30","-t",str(dur),"-i",f"{wd}/bg.png","-i",clip,"-loop","1","-framerate","30","-t",str(E),"-i",f"{wd}/end.png","-f","lavfi","-t",str(E),"-i","anullsrc=r=48000:cl=stereo",
         "-filter_complex",f"[0:v][1:v]overlay=0:{y}:shortest=1,ass={wd}/subs.ass:fontsdir={g.FONTS},format=yuv420p,setsar=1[m];[2:v]format=yuv420p,setsar=1[e];[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a];[m][a][e][3:a]concat=n=2:v=1:a=1[v][au]",
         "-map","[v]","-map","[au]","-r","30","-c:v","libx264","-preset","veryfast","-crf","21","-c:a","aac","-b:a","160k","-movflags","+faststart",out+'.tmp.mp4']); os.rename(out+'.tmp.mp4',out)
        print('OK',p['id'],round(dur+E,1),flush=True)
