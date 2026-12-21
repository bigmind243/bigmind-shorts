import json,datetime
exec(open('picks.py').read())
grp={"OSPF":"OSPF","ACI":"ACI","SDWAN":"SD-WAN","ISE":"ISE","BGP":"BGP","AWS":"AWS"}
G={}
for p in PICKS:
    g=p[3]
    g={"SWITCHING":"SW","CCNA":"SW","FONDAMENTAUX":"BASE","RÉSEAU":"BASE"}.get(g,g)
    G.setdefault(g,[]).append(p[-1])
print({k:len(v) for k,v in G.items()})
order=[];last=None
while any(G.values()):
    # pick group with most remaining, not equal to last
    cands=sorted([g for g in G if G[g] and g!=last],key=lambda g:-len(G[g]))
    if not cands: cands=[last]
    g=cands[0]; order.append((G[g].pop(0),g)); last=g
times=["08:00","12:30","15:30","18:30","21:00"]
d0=datetime.date(2026,12,22);out={}
for i,(s,g) in enumerate(order):
    out[s]={"n":62+i,"date":str(d0+datetime.timedelta(days=i//5)),"time":times[i%5],"grp":g}
json.dump(out,open('numbers.json','w'),indent=0,ensure_ascii=False)
print(" ".join(f"{v['n']}:{s}" for s,v in out.items()))
def sw(a,b):
    for k in ("n","date","time"): out[a][k],out[b][k]=out[b][k],out[a][k]
sw("sdn","sdwan_besoin"); sw("ospf_lsa2","ospf_lsa5"); sw("ospf_lsa5","ospf_lsa3")
json.dump(out,open('numbers.json','w'),indent=0,ensure_ascii=False)
print(sorted((v['n'],s) for s,v in out.items() if s in("sdn","sdwan_besoin","ospf_lsa1","ospf_lsa2","ospf_lsa3","ospf_lsa5")))
