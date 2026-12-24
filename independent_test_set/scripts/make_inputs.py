# Independent test set for the k-mesh convergence of RI-RS GW, fixed on 23 Dec 2026 before the first run.
# Writes runs/<material>/<code>/k<N>/gw.inp from the templates of Si (bulk) and MoS2 (slab); lattice constants
# are close to experiment or PBE, internal coordinates approximate (only the convergence with the k mesh is tested).
import re, os, math
V = 'templates'  # folder with the inputs si/template.inp and MoS2/template.inp of band_edges_on_dense_path/inputs
T = 'runs'
fcc = lambda a: [(0, a/2, a/2), (a/2, 0, a/2), (a/2, a/2, 0)]
hexa = lambda a, c: [(a, 0, 0), (-a/2, a*math.sqrt(3)/2, 0), (0, 0, c)]
rect = lambda a, b, c: [(a, 0, 0), (0, b, 0), (0, 0, c)]
LGX = [('L', 0, 0, .5), ('GAMMA', 0, 0, 0), ('X', .5, 0, .5)]
HEX = [('GAMMA', 0, 0, 0), ('M', .5, 0, 0), ('K', 1/3, 1/3, 0), ('GAMMA', 0, 0, 0)]
q = dict(C=4, B=3, N=5, Si=4, Ga=13, As=5, Ge=4, Li=3, F=7, Na=9, Cl=7, Al=3, Ti=12, O=6, Mo=14, S=6, Se=6, P=5, In=13, Pb=4)
M = {}
for name, a, e1, e2, x in [('C', 3.567, 'C', 'C', .25), ('BN', 3.615, 'B', 'N', .25), ('SiC3C', 4.36, 'Si', 'C', .25),
                           ('GaAs', 5.653, 'Ga', 'As', .25), ('Ge', 5.658, 'Ge', 'Ge', .25),
                           ('LiF', 4.03, 'Li', 'F', .5), ('NaCl', 5.64, 'Na', 'Cl', .5)]:
    M[name] = (fcc(a), [(e1, 0, 0, 0), (e2, x, x, x)], LGX, {N: (N, N, N) for N in range(4, 9)}, True)
t, d = 1/3, 2/3
M['AlN'] = (hexa(3.112, 4.982), [('Al', t, d, 0), ('Al', d, t, .5), ('N', t, d, .382), ('N', d, t, .882)],
            [('M', .5, 0, 0), ('GAMMA', 0, 0, 0), ('A', 0, 0, .5)], {4: (4, 4, 3), 5: (5, 5, 3), 6: (6, 6, 4), 7: (7, 7, 4), 8: (8, 8, 5)}, True)
u = .305
M['TiO2'] = (rect(4.594, 4.594, 2.959), [('Ti', 0, 0, 0), ('Ti', .5, .5, .5), ('O', u, u, 0), ('O', 1-u, 1-u, 0), ('O', .5+u, .5-u, .5), ('O', .5-u, .5+u, .5)],
             [('M', .5, .5, 0), ('GAMMA', 0, 0, 0), ('Z', 0, 0, .5)], {2: (2, 2, 3), 3: (3, 3, 5), 4: (4, 4, 6), 5: (5, 5, 8), 6: (6, 6, 9)}, True)
M['MoS2_2H'] = (hexa(3.16, 12.30), [('Mo', t, d, .25), ('Mo', d, t, .75), ('S', t, d, .621), ('S', d, t, .121), ('S', d, t, .379), ('S', t, d, .879)],
                HEX, {6: (6, 6, 2), 7: (7, 7, 2), 8: (8, 8, 2), 9: (9, 9, 2), 12: (12, 12, 3)}, True)
z = 10.0
S6 = {N: (N, N, 1) for N in (6, 7, 8, 9, 12, 18)}
def layer(a, atoms): return hexa(a, 20.0), [(e, a/2*s, a/(2*math.sqrt(3))*s, z + h) for e, s, h in atoms], HEX, S6, False
M['GaSe'] = layer(3.82, [('Ga', 0, 1.235), ('Ga', 0, -1.235), ('Se', 1, 2.41), ('Se', 1, -2.41)])
M['InSe'] = layer(4.09, [('In', 0, 1.41), ('In', 0, -1.41), ('Se', 1, 2.69), ('Se', 1, -2.69)])
M['MoSSe'] = layer(3.25, [('Mo', 0, 0), ('S', 1, 1.53), ('Se', 1, -1.70)])
M['graphene'] = layer(2.46, [('C', 0, 0), ('C', 1, 0)])
M['phosphorene'] = (rect(4.60, 3.30, 20.), [('P', .405, 0, z+1.055), ('P', 1.89, 1.65, z+1.055), ('P', 4.195, 0, z-1.055), ('P', 2.70, 1.65, z-1.055)],
                    [('X', .5, 0, 0), ('GAMMA', 0, 0, 0), ('Y', 0, .5, 0)], S6, False)
M['PbO'] = (rect(3.99, 3.99, 20.), [('O', 0, 0, z), ('O', 1.995, 1.995, z), ('Pb', 0, 1.995, z+1.18), ('Pb', 1.995, 0, z-1.18)],
            [('M', .5, .5, 0), ('GAMMA', 0, 0, 0), ('X', .5, 0, 0)], S6, False)
a, b = 3.18, 3.18*math.sqrt(3)
M['MoS2_rect'] = (rect(a, b, 20.), [(e, x + sx, y + sy, z + h) for sx, sy in ((0, 0), (a/2, b/2)) for e, x, y, h in
                  (('Mo', 0, 0, 0), ('S', a/2, b/6, 1.565), ('S', a/2, b/6, -1.565))],
                  [('GAMMA', 0, 0, 0), ('K', 1/3, 0, 0), ('X', .5, 0, 0)], {N: (N, N//2, 1) for N in (6, 8, 10, 12, 18)}, False)
jobs = []
for m, (cell, atoms, path, meshes, bulk) in M.items():
    s = open(V + ('/si' if bulk else '/MoS2') + '/template.inp').read()
    s = re.sub(r'MONKHORST-PACK .*', 'MONKHORST-PACK KMESH', s)
    s = re.sub(r'( *SPECIAL_POINT .*\n)+', ''.join('        SPECIAL_POINT %s %.8f %.8f %.8f\n' % p for p in path), s)
    sub = '    &CELL\n' + ('' if bulk else '      PERIODIC XY\n') + '      CANONICALIZE F\n'
    sub += ''.join('      %s %.8f %.8f %.8f\n' % ((n,) + tuple(v)) for n, v in zip('ABC', cell)) + '    &END CELL\n    &COORD\n'
    sub += ('      SCALED T\n' if bulk else '') + ''.join('      %s %.8f %.8f %.8f\n' % at for at in atoms) + '    &END COORD\n'
    for e in sorted({at[0] for at in atoms}):
        sub += '    &KIND %s\n      BASIS_SET aug-DZVP-MOLOPT-GTH-q%d-tier-2\n      POTENTIAL GTH-PBE-q%d\n    &END KIND\n' % (e, q[e], q[e])
    i = s.index('    &CELL'); j = s.index('  &END SUBSYS')
    s = s[:i] + sub + s[j:]
    # shortest interatomic distance as check of the coordinates
    pos = [[sum(at[k+1]*cell[k][x] for k in range(3)) if bulk else at[x+1] for x in range(3)] for at in atoms]
    dmin = min(math.dist(p, [r[x] + n1*cell[0][x] + n2*cell[1][x] + n3*cell[2][x] for x in range(3)])
               for p in pos for r in pos for n1 in (-1, 0, 1) for n2 in (-1, 0, 1) for n3 in (-1, 0, 1)
               if math.dist(p, [r[x] + n1*cell[0][x] + n2*cell[1][x] + n3*cell[2][x] for x in range(3)]) > 1e-6)
    print(m, len(atoms), 'atoms, shortest distance %.3f' % dmin, 'meshes', list(meshes))
    for N, k in meshes.items():
        for code in ('v7master', 's3'):
            p = '%s/%s/%s/k%d' % (T, m, code, N); os.makedirs(p, exist_ok=True)
            open(p + '/gw.inp', 'w').write(s.replace('KMESH', '%d %d %d' % k)); jobs.append((N, '%s %s %d' % (m, code, N)))
open(T + '/list.txt', 'w').write('\n'.join(j for _, j in sorted(jobs, key=lambda x: x[0])) + '\n')
print(len(jobs), 'runs')
