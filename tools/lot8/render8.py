import json,re,os,sys,types,subprocess,glob
src=open('gen_short.py').read().replace('\nmain()\n','\n').replace('SUB_Y = 1465','SUB_Y = 1395').replace('(54, 1660)','(54, 1490)').replace('1718)','1548)').replace('1762)','1592)')
g=types.ModuleType('g');exec(compile(src,'g','exec'),g.__dict__)
s6=open('render_lot6.py').read().split("if __name__=='__main__':")[0]; r6=types.ModuleType('r6'); exec(compile(s6.replace("open('gen_short.py').read()","open('gen_short.py').read()"),'r6','exec'),r6.__dict__)
ex=open('render7.py').read(); EXTRA=eval(ex[ex.index('EXTRA=')+6:ex.index('\nr6.G=')])
NEW=[(r"\b(SCI|SIA|SEI|SAI|ACE)\b","ACI"),(r"Cisco SI\b","Cisco ACI"),(r"contrôles? pl?ane?\b","control plane"),(r"\b[Vv]PC(?= Peer)","vPC"),(r"\bVPC\b(?=.{0,0})","VPC"),(r"\bspine s\b","spines"),(r"admettant qu","admettons qu"),(r"[Aa]dmettons par exemple que","Admettons par exemple que"),(r"\brégroup","regroup"),(r"MAC adresses","adresses MAC"),(r"Peerl?ing\b|PeerLink","peer-link"),(r"Peerlink","peer-link"),(r"\b[Nn]eighborhood\b","voisinage"),(r"\bmanag(er|ement)\b",lambda m:m[0]),(r" [Oo]k ?[?,.]"," "),(r"^Ok ?[?,.] ?",""),(r"\bdes? les\b","les"),(r"la première des? choses?","la première chose"),(r"mais non, (c'est quoi|comment|qu)",r"maintenant, \1"),(r"Mais non,","Maintenant,"),(r"\b[Hh]eure\b","heure")]
r6.G=[(r'\bde adresse','d\'adresse'),(r'[Ss]amarisation','summarization'),(r'([Ss])amaris','summaris'),(r'10\.1\.1-24','10.1.1.0/24'),(r'10\.1\.2\.0-24','10.1.2.0/24'),(r'\b[Ss]how ?(?:MAC adresse|marque? ?adresse|adresse MAC|MAC address) ?table','show mac address-table'),(r'\bmarques adresse\b','adresses MAC'),(r'\bmarque[ -]adresse\b','adresse MAC'),(r'\bles (MAC adresse|adresse MAC)\b','les adresses MAC'),(r'\bvlan\b','VLAN'),(r'\bcpu\b','CPU'),(r'\bip\b','IP'),(r'\bbpdu\b','BPDU'),(r'\bios\b','IOS'),(r'\bospf\b','OSPF'),(r'\bbgp\b','BGP'),(r'\btcp\b','TCP'),(r'\budp\b','UDP'),(r'\bdns\b','DNS'),(r'\bdhcp\b','DHCP'),(r'\bmac\b','MAC'),(r'\bcdp\b','CDP'),(r'\bvtp\b','VTP'),(r'\blsa\b','LSA'),(r'\bpc\b','PC'),(r'\bssh\b','SSH'),(r'\ble suite\b','le switch'),(r'\bhttp\b','HTTP'),(r'\bhttps\b','HTTPS'),(r'\bisl\b','ISL'),(r'\bepg\b','EPG'),(r'\barp\b','ARP'),(r'neighbor ship','neighborship'),(r'\bau SPF\b','OSPF'),(r'zones? des disponibilités','zones de disponibilité'),(r'il ya\b','il y a'),(r'\bà à\b','à'),(r'MAC adresses','adresses MAC')]+[x for x in r6.G if x[0] not in ("KJ",)]+EXTRA+NEW+[(r'\bde (?=adresses? MAC)','d\'')]
THEME={"ACI":"ACI","AWS":"AWS","BGP":"BGP","OSPF":"OSPF","SW":"SWITCHING","SDWAN":"SD-WAN","ISE":"ISE","BASE":"RÉSEAU"}
def load():
    D={}
    for f in sorted(glob.glob('d[0-9]*.py')):
        ns={};exec(open(f).read(),ns);D.update(ns['D'])
    return D
S=json.load(open('src.json'));PK={l.split()[4]:l.split() for l in open('picks8.txt')}
def words(s,d):
    tw=json.load(open(f'tw/{s}.json'));W=tw['w'];segs=[];out=[];off=0
    for a,b in d['segs']:
        i=min((k for k,w in enumerate(W)),key=lambda k:abs(W[k][0]-a)+(0 if (k==0 or re.search(r'[.?!,]$',W[k-1][2])) else .6))
        j=max(k for k,w in enumerate(W) if w[1]<=b+.9 )
        c=[k for k in range(i,j+1) if abs(W[k][1]-b)<2.2 and re.search(r'[.?!]$',W[k][2])]
        if c: j=min(c,key=lambda k:abs(W[k][1]-b))
        else:
            pp=[k for k in range(max(i,j-4),j+1) if re.search(r'[.?!]$',W[k][2])]
            if pp: j=pp[-1]
        while j>i and re.sub(r'\W','',W[j][2].lower()) in ('ok','hockey','donc','et','maintenant','voilà','parce','que','alors','ensuite'): j-=1
        st=max(0,W[i][0]-.12,(W[i-1][1]+.02) if i else 0); en=W[j][1]+.35
        if j+1<len(W): en=min(en,max(W[j][1]+.08,W[j+1][0]-.03))
        segs.append((st,en)); out+=[[w[0]-st+off,w[1]-st+off,w[2]] for w in W[i:j+1]]; off+=en-st
    return segs,out
def text(s,d):
    segs,W=words(s,d); r6.F={s:[tuple(x) for x in d['fix']]}; W=[[a,b,(re.sub(r'\bVPC\b','vPC',c) if PK[s][3]=='ACI' else c)] for a,b,c in W]
    w,t=r6.fix(W,s); return segs,w,t
def build(s,d,n):
    out=f'out/{n}_{s}.mp4'
    if os.path.exists(out): return
    segs,w,t=text(s,d); k,a,b,th,_=PK[s]; a0=max(0,int(a)-6); wd=f'work/{s}'; os.makedirs(wd,exist_ok=True)
    clip=f'clips/{s}.mp4'; base=a0
    if not os.path.exists(clip): clip='/mnt/user-data/uploads/BIGMIND/'+S[k][2:]; base=0
    parts=[]
    for i,(x,y) in enumerate(segs):
        p=f'{wd}/p{i}.mp4'; g.run(['ffmpeg','-y','-loglevel','error','-ss',f'{x-base:.3f}','-i',clip,'-t',f'{y-x:.3f}','-vf','scale=1080:-2,fps=30','-af',f'aresample=48000,afade=t=in:d=0.04,afade=t=out:st={max(0,y-x-.08):.3f}:d=0.08','-c:v','libx264','-preset','ultrafast','-crf','16','-c:a','pcm_s16le','-f','mov',p]);parts.append(p)
    if len(parts)>1:
        open(f'{wd}/l.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts)); g.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{wd}/l.txt','-c','copy',f'{wd}/c.mov']); c=f'{wd}/c.mov'
    else: c=parts[0]
    open(f'{wd}/text.txt','w').write(t); g.build_ass(w,{},f'{wd}/subs.ass')
    L=d['title'].split('|'); spec=dict(badge=f'ÉP. {n} · {THEME[th]}',title=[[x,1 if i==len(L)-1 else 0] for i,x in enumerate(L)])
    g.overlay_png(spec,f'{wd}/bg.png'); 
    if not os.path.exists('end.png'): g.endcard_png('end.png')
    dur=float(g.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',c]).stdout);E=g.END_DUR
    vh=int(g.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=height','-of','csv=p=0',c]).stdout.strip().strip(',')); y=g.VID_Y+(g.VID_H-vh)//2
    g.run(['ffmpeg','-y','-loglevel','error','-loop','1','-framerate','30','-t',str(dur),'-i',f'{wd}/bg.png','-i',c,'-loop','1','-framerate','30','-t',str(E),'-i','end.png','-f','lavfi','-t',str(E),'-i','anullsrc=r=48000:cl=stereo','-filter_complex',f"[0:v][1:v]overlay=0:{y}:shortest=1,ass={wd}/subs.ass:fontsdir={g.FONTS},format=yuv420p,setsar=1[m];[2:v]format=yuv420p,setsar=1[e];[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a];[m][a][e][3:a]concat=n=2:v=1:a=1[v][au]",'-map','[v]','-map','[au]','-r','30','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k','-movflags','+faststart',out+'.tmp.mp4']); os.rename(out+'.tmp.mp4',out)
    for p in glob.glob(f'{wd}/p*.mp4')+glob.glob(f'{wd}/c.mov'): os.remove(p)
    print('OK',n,s,round(dur+E,1),flush=True)
if __name__=='__main__':
    D=load()
    if sys.argv[1]=='text':
        for s in sys.argv[2:] or D:
            sg,w,t=text(s,D[s]); print(f"# {s} {sum(y-x for x,y in sg):.0f}s {len(t.split())}m\n{t}\n")
    else:
        N=json.load(open('num.json'))
        for s,n in sorted(N.items(),key=lambda x:x[1]):
            if s in D and os.path.exists(f'tw/{s}.json') and (len(sys.argv)<3 or s in sys.argv[2:]):
                try: build(s,D[s],n)
                except BaseException as e: print('ERR',n,s,repr(e)[:200],flush=True)
