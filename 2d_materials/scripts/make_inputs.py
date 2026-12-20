"""Inputs of the 16 2D materials (G0W0@PBE, RI-RS, k mesh KMESH x KMESH x 1): structures from ase.build with
PBE-like lattice constants a and thicknesses (vertical X-X distance), cell height 20 A."""
import os
from ase.build import graphene, mx2

basis = {"Mo": "q14", "W": "q14", "S": "q6", "Se": "q6", "Te": "q6", "Sn": "q4", "Hf": "q12", "Zr": "q12",
         "Pt": "q18", "B": "q3", "N": "q5", "Si": "q4", "C": "q4"}
materials = {  # name: (builder, formula, kind, a, thickness)
    "MoS2": ("mx2", "MoS2", "2H", 3.18, 3.13), "MoSe2": ("mx2", "MoSe2", "2H", 3.32, 3.34),
    "MoTe2": ("mx2", "MoTe2", "2H", 3.55, 3.61), "WS2": ("mx2", "WS2", "2H", 3.18, 3.14),
    "WSe2": ("mx2", "WSe2", "2H", 3.32, 3.36), "WTe2": ("mx2", "WTe2", "2H", 3.55, 3.63),
    "SnS2": ("mx2", "SnS2", "1T", 3.69, 2.95), "SnSe2": ("mx2", "SnSe2", "1T", 3.86, 3.17),
    "HfS2": ("mx2", "HfS2", "1T", 3.64, 2.92), "HfSe2": ("mx2", "HfSe2", "1T", 3.75, 3.17),
    "ZrS2": ("mx2", "ZrS2", "1T", 3.68, 2.91), "ZrSe2": ("mx2", "ZrSe2", "1T", 3.80, 3.17),
    "PtS2": ("mx2", "PtS2", "1T", 3.57, 2.46), "PtSe2": ("mx2", "PtSe2", "1T", 3.75, 2.62),
    "hBN": ("graphene", "BN", None, 2.51, 0.0), "SiC": ("graphene", "SiC", None, 3.10, 0.0)}
header = open("header.inp").read()
for name, (builder, formula, kind, a, t) in materials.items():
    if builder == "mx2":
        atoms = mx2(formula=formula, kind=kind, a=a, thickness=t, vacuum=(20.0 - t) / 2)
    else:
        atoms = graphene(formula=formula, a=a, vacuum=10.0)
    cell = atoms.get_cell()
    lines = ["  &SUBSYS", "    &CELL", "      PERIODIC XY", "      CANONICALIZE F"]
    lines += [f"      {v} {x:.8f} {y:.8f} {z:.8f}" for v, (x, y, z) in zip("ABC", cell)]
    lines += ["    &END CELL", "    &COORD"]
    lines += [f"      {s} {x:.8f} {y:.8f} {z:.8f}" for s, (x, y, z) in
              zip(atoms.get_chemical_symbols(), atoms.positions)]
    lines += ["    &END COORD"]
    for e in dict.fromkeys(atoms.get_chemical_symbols()):
        lines += [f"    &KIND {e}", f"      BASIS_SET aug-DZVP-MOLOPT-GTH-{basis[e]}-tier-2",
                  f"      POTENTIAL GTH-PBE-{basis[e]}", "    &END KIND"]
    lines += ["  &END SUBSYS", "&END FORCE_EVAL", ""]
    os.makedirs(name, exist_ok=True)
    open(f"{name}/template.inp", "w").write(header + "\n".join(lines))
