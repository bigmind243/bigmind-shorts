import sys,re,os,json
S=json.load(open('src.json'))
cue=re.compile(r"c'est quoi|ça veut dire|signifie|l'objectif|permet|par exemple|avantage|différence|le problème|pourquoi|en gros|c'est-à-dire|sert à|imagin|admett|rôle|important|jamais|toujours|contrairement|si ",re.I)
bad=re.compile(r"on va voir|bienvenu|je vais aller|je clique|j'ai cliqué|clique|je ramène|dans ces cours|prochain|je tape|ici là|mon interface|submit|slide|je reviens",re.I)
def segs(k):
    L=open(f'tr/{k}.txt').read().split('\n')[1:];o=[]
    for l in L:
        m=re.match(r'(\d+) (.*)',l)
        if m:o.append((int(m[1]),m[2]))
    return o
def cand(k,n):
    s=segs(k);W=[]
    for i in range(len(s)):
        if s[i][0]<8: continue
        j=i
        while j<len(s) and s[j][0]-s[i][0]<58: j+=1
        if j>=len(s): break
        t=' '.join(x[1] for x in s[i:j]);sc=len(cue.findall(t))*2-len(bad.findall(t))*2.5+min(len(t),900)/300
        W.append((sc,s[i][0],s[j][0],t))
    W.sort(reverse=True);P=[]
    for w in W:
        if all(w[2]<=p[1]+5 or w[1]>=p[2]-5 for p in P): P.append(w)
        if len(P)==n: break
    return sorted(P,key=lambda x:x[1])
if __name__=='__main__':
    n=int(sys.argv[1])
    for k in sys.argv[2:]:
        if not os.path.exists(f'tr/{k}.txt'): continue
        print(f"\n## {k} {S[k].split('/')[-1][:-4]}")
        for sc,a,b,t in cand(k,n): print(f"[{a}-{b}] {t[:950]}")
