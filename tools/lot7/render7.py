import json,re,os,sys,types,subprocess
src=open('gen_short.py').read().replace('\nmain()\n','\n'); g=types.ModuleType('g'); exec(compile(src,'g','exec'),g.__dict__)
r6=types.ModuleType('r6'); exec(compile(open('render_lot6.py').read().split("if __name__=='__main__':")[0],'r6','exec'),r6.__dict__)
EXTRA=[(r"\b(SIA|SII|S-I-A|6QCI|SCI|Cisco-SCI)\b","ACI"),(r"\b[Ll]ifts?\b",lambda m:"leafs" if m[0].endswith('s') else "leaf"),(r"\b[Ll]ivres\b","leafs"),(r"\bl'espoin\b","le spine"),(r"\bapiques?\b",lambda m:"APIC"),(r"\b[ée]pig[ée]s?\b","EPG"),(r"\b[Vv][ée]l[ae]ne?s?\b|\b[Vv]élo\b|\bVLAM\b","VLAN"),(r"\bls-?a-?(\d)\b",r"LSA \1"),(r"\bl'essah\b","LSA"),(r"\b[Bb]ipy de U\b|\bBPD\b","BPDU"),(r"\bspan ?intri(gue|e)\b|\bspanie-tris\b|\bspannerie\b","spanning tree"),(r"\bgetaway\b","gateway"),(r"\bsabnettes?\b|\bsabe nette\b","subnet"),(r"\bforoding\b","forwarding"),(r"\bpor ?faces?\b|\bport-face\b","PortFast"),(r"\broute bridge\b","root bridge"),(r"\broute guard\b","Root Guard"),(r"\broute port\b","root port"),(r"\bnébor\b","neighbor"),(r"\bespiez\b","OSPF"),(r"\bLinkState\b","link-state"),(r"\bIRGRP\b","EIGRP"),(r"\be-?board\b|\bébord\b","neighbor"),(r"\bSDL\b","SDN"),(r"paquets? et l.eau","paquet Hello"),(r"\bsuicides\b","soucis"),(r"\bnéboral\b","voisin"),(r"\bATTENTI\b","ATTEMPT"),(r"\b[Ll]yft\b","leaf"),(r"\bil en voit\b","il envoie"),(r"\bNVIRAM\b","NVRAM"),(r"\bnotre première liste\b","notre première leçon"),(r"\b[Ll]yft\b","leaf"),(r"\bil en voit\b","il envoie"),(r"\bNVIRAM\b","NVRAM"),(r"\bl'LSA\b","le LSA"),(r"\blSA\b","LSA"),(r" ?Sous-titres réalisés[^.]*\.?",""),(r"\bSD ?1\b|\bSD-1\b|\bSD-?ONE\b","SD-WAN"),(r"\b[Vv]-?[Mm]anage\b","vManage"),(r"\b[Vv]-?[Ss]mart\b","vSmart"),(r"\b[Vv]-?[Bb]ond\b","vBond"),(r"\b[Vv]-?[Ee]dge\b","vEdge"),(r"\b(le|du|au) (1|one) traditionnel","\\1 WAN traditionnel"),(r"\b[Vv]-?sats?\b","VSAT"),(r"\b[ée]l[èe]çats?\b","LSA"),(r"\bSamarie est sa\b","Summary LSA")]
r6.G=r6.G+EXTRA
PROMPTS={"ACI":"Cisco ACI : APIC, leaf, spine, EPG, tenant, bridge domain, VRF, L3Out, contrat, fabric, Nexus 9000.",
"SDWAN":"Cisco SD-WAN : vManage, vSmart, vBond, vEdge, OMP, TLOC, BFD, policy, local breakout, overlay, underlay.",
"OSPF":"OSPF : routeur, LSA, zone, area, ABR, ASBR, DR, BDR, Hello, neighbor, stub, NSSA, coût, router ID.",
"ISE":"Cisco ISE : RADIUS, 802.1X, MAB, profiling, Active Directory, certificat, NAD, politique d'authentification.",
"BGP":"BGP : AS, eBGP, iBGP, neighbor, remote-as, préfixe, redistribution, OSPF, route.",
"AWS":"AWS : VPC, subnet, CIDR, route table, Internet Gateway, zone de disponibilité.",
"CCNA":"Cours Cisco CCNA : switch, VLAN, trunk, 802.1Q, spanning tree, BPDU, root bridge, PortFast, LACP, CDP, LLDP, VTP, IOS, SSH.",
"BASE":"Cours réseau : adresse IP, paquet, ICMP, ping, TCP, flags SYN ACK, câble RJ45, fibre, connecteurs, classe A B C."}
def build(p):
    clip=f"clips/{p['slug']}.mp4"; wd=f"work/{p['id']}"; os.makedirs(wd,exist_ok=True); out=f"out/{p['id']}.mp4"
    if os.path.exists(out): return
    jw=f"cw/{p['slug']}.json"
    if not os.path.exists(jw):
        if g._model is None:
            from faster_whisper import WhisperModel; g._model=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
        import numpy as np
        pcm=subprocess.run(["ffmpeg","-loglevel","error","-i",clip,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
        a=np.frombuffer(pcm,np.int16).astype(np.float32)/32768.0
        segs,_=g._model.transcribe(a,language="fr",word_timestamps=True,beam_size=5,initial_prompt=PROMPTS[p['t']])
        json.dump([[w.start,w.end,w.word] for s in segs for w in s.words],open(jw,'w'),ensure_ascii=False)
    if p.get('only_tr'): return
    r6.F={p['n']:[tuple(x) for x in p.get('fix',[])]}
    w,t=r6.fix(json.load(open(jw)),p['n']); open(f"{wd}/text.txt","w").write(t)
    g.build_ass(w,{},f"{wd}/subs.ass"); g.overlay_png(p,f"{wd}/bg.png"); g.endcard_png(f"{wd}/end.png")
    dur=float(g.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",clip]).stdout); E=g.END_DUR
    vh=int(g.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=height","-of","csv=p=0",clip]).stdout.strip().strip(','))
    y=g.VID_Y+(g.VID_H-vh)//2
    g.run(["ffmpeg","-y","-loglevel","error","-loop","1","-framerate","30","-t",str(dur),"-i",f"{wd}/bg.png","-i",clip,"-loop","1","-framerate","30","-t",str(E),"-i",f"{wd}/end.png","-f","lavfi","-t",str(E),"-i","anullsrc=r=48000:cl=stereo",
     "-filter_complex",f"[0:v][1:v]overlay=0:{y}:shortest=1,ass={wd}/subs.ass:fontsdir={g.FONTS},format=yuv420p,setsar=1[m];[2:v]format=yuv420p,setsar=1[e];[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a];[m][a][e][3:a]concat=n=2:v=1:a=1[v][au]",
     "-map","[v]","-map","[au]","-r","30","-c:v","libx264","-preset","veryfast","-crf","21","-c:a","aac","-b:a","160k","-movflags","+faststart",out+'.tmp.mp4']); os.rename(out+'.tmp.mp4',out)
    print('OK',p['id'],round(dur+E,1),flush=True)
if __name__=='__main__':
    P=json.load(open('plan7.json')); only=[int(x) for x in sys.argv[1:]]
    for p in P:
        if only and p['n'] not in only: continue
        if not os.path.exists(f"clips/{p['slug']}.mp4"): continue
        try: build(p)
        except Exception as e: print('ERR',p['id'],e,flush=True)
