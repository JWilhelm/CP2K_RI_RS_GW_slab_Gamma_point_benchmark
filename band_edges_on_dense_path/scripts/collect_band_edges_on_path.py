# Band edges on the dense band-structure path (the same k points for every mesh): material code N,
# G0W0@PBE VBM CBM gap, HF@PBE VBM CBM (eV). Usage: python3 collect_v2.py <v2 folder>
import sys,re,glob,os
def edges(f):
    ks={};k=None
    for l in open(f):
        if 'kpoint:' in l: k=int(l.split()[1]); ks[k]=[]
        elif re.match(r'\s+\d+ \((occ|vir)\)',l):
            p=l.split(); ks[k].append((p[1]=='(occ)',float(p[3]),float(p[5]),float(p[6]),float(p[7])))
    occ=[b for k in ks for b in ks[k] if b[0]]; vir=[b for k in ks for b in ks[k] if not b[0]]
    gv=max(b[4] for b in occ); gc=min(b[4] for b in vir)
    hv=max(b[1]+b[2]-b[3] for b in occ); hc=min(b[1]+b[2]-b[3] for b in vir)
    return gv,gc,gc-gv,hv,hc
rows=[]
for f in glob.glob(sys.argv[1]+'/*/*/k*/bandstructure_SCF_and_G0W0'):
    m,c,k=f.split('/')[-4:-1]
    try: rows.append((m,c,int(k[1:]))+edges(f))
    except Exception as e: print('#FAILED',f,e,file=sys.stderr)
print("# material code N  G0W0@PBE VBM CBM gap  HF@PBE VBM CBM (eV), band edges on the dense Γ-M-K-Γ path (2D) / L-Γ-X path (3D);")
print("# code m7 = current CP2K master (with #7185), p7 = this pull request")
for r in sorted(rows): print(f"{r[0]:7s} {r[1]} {r[2]:3d}"+''.join(f" {x:9.4f}" for x in r[3:]))
