# Which code converges faster: reference = mean of both codes at the two largest N; mean |deviation| over
# N=6..13 (2D) / N=4..6 (bulk); tie within 2 meV. Usage: python3 count_closer_to_converged.py results.txt
import sys
d={}
for l in open(sys.argv[1]):
    f=l.split()
    if f and not f[0].startswith('#') and f[1] in('m7','p7'): d.setdefault(f[0],{}).setdefault(f[1],{})[int(f[2])]=[float(x) for x in f[3:]]
names=['vbm','cbm','gap','hf_vbm','hf_cbm']
for qi,q in enumerate(names):
    res={'p7':[],'m7':[],'tie':[]}
    for m,c in d.items():
        if 'm7' not in c or 'p7' not in c: continue
        Ns=sorted(set(c['m7'])&set(c['p7'])); big=Ns[-2:]
        ref=sum(c[x][n][qi] for x in('m7','p7') for n in big)/4
        rng=[n for n in Ns if (4<=n<=6 if m in('si','mgo') else 6<=n<=13)]
        e={x:sum(abs(c[x][n][qi]-ref) for n in rng)/len(rng) for x in('m7','p7')}
        k='tie' if abs(e['m7']-e['p7'])<0.002 else ('p7' if e['p7']<e['m7'] else 'm7')
        res[k].append(f"{m}({1000*e['m7']:.0f}/{1000*e['p7']:.0f})")
    print(q,'PR closer',len(res['p7']),'master closer',len(res['m7']),'tie',len(res['tie']))
    for k in res: print('   ',k,' '.join(res[k]))
