# G0W0 and SCF band edges (eV) on the band path: material code N VBM_SCF CBM_SCF VBM_G0W0 CBM_G0W0
import os
M="MoS2 MoSe2 MoTe2 WS2 WSe2 WTe2 SnS2 SnSe2 HfS2 HfSe2 ZrS2 ZrSe2 PtS2 PtSe2 SiC hBN mgo si".split()
for s in M:
    for t in ('m7','fx'):
        for n in range(4,19):
            f=f'{s}/{t}/k{n}/bandstructure_SCF_and_G0W0'
            if not os.path.exists(f): continue
            v=[];c=[]
            for l in open(f):
                w=l.split()
                if len(w)==8 and w[1]=='(occ)': v.append((float(w[3]),float(w[7])))
                if len(w)==8 and w[1]=='(vir)': c.append((float(w[3]),float(w[7])))
            print(s,t,n,*('%.3f'%x for x in (max(a for a,_ in v),min(a for a,_ in c),max(b for _,b in v),min(b for _,b in c))))
