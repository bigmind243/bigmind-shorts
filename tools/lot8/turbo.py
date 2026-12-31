import subprocess,numpy as np,json,os,time,sys
from faster_whisper import WhisperModel
m=WhisperModel('/home/claude/m/turbo',device='cpu',compute_type='int8',cpu_threads=2)
P={"ACI":"Cisco ACI : APIC, leaf, spine, EPG, tenant, bridge domain, VRF, L3Out, contrat, fabric, vPC, application profile.","SDWAN":"Cisco SD-WAN : vManage, vSmart, vBond, OMP, TLOC, BFD, policy, overlay, underlay, MPLS.","OSPF":"OSPF : routeur, LSA, area, ABR, ASBR, DR, BDR, Hello, neighbor, loopback, coût, router ID, EIGRP, route-map.","ISE":"Cisco ISE : RADIUS, 802.1X, MAB, profiling, Active Directory, certificat, authentification, autorisation.","BGP":"BGP : AS, eBGP, iBGP, TTL, loopback, table de routage, préfixe.","AWS":"AWS : VPC, subnet, région, availability zone, data center.","SW":"Cisco CCNA : switch, VLAN, trunk, 802.1Q, spanning tree, BPDU, EtherChannel, LACP, CDP, VTP, IOS, SSH, adresse MAC.","BASE":"Cours réseau : adresse IP, adresse MAC, switch, routeur, TCP, UDP, DNS, DHCP, HTTP, modèle OSI, trame Ethernet."}
os.makedirs('tw',exist_ok=True)
for l in open(sys.argv[1]):
    k,a,b,t,s=l.split();o=f'tw/{s}.json'
    if os.path.exists(o): continue
    a0=max(0,int(a)-6);d=int(b)+10-a0;t0=time.time()
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(a0),'-t',str(d),'-i',f'a/{k}.m4a','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    sg,_=m.transcribe(x,language='fr',beam_size=2,word_timestamps=True,initial_prompt=P[t],condition_on_previous_text=False)
    w=[[round(a0+y.start,2),round(a0+y.end,2),y.word] for q in sg for y in q.words]
    json.dump(dict(k=k,a=int(a),b=int(b),t=t,s=s,w=w),open(o,'w'),ensure_ascii=False);print(s,round(time.time()-t0),flush=True)
