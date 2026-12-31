import json,sys,re
for s in sys.argv[1:]:
    d=json.load(open(f'tw/{s}.json'));w=d['w'];out=[];cur=[];
    for i,x in enumerate(w):
        cur.append(x[2]);
        gap=(w[i+1][0]-x[1]) if i+1<len(w) else 9
        if re.search(r'[.?!]$',x[2]) or gap>0.9 or len(cur)>28: out.append((w[i-len(cur)+1][0],''.join(cur).strip()));cur=[]
    print(f"\n# {s} {d['k']} [{d['a']}-{d['b']}]"); print(' '.join(f"<{t:.0f}>{x}" for t,x in out))
