"""
WP4 step 4.6: in-plane force on every fastener of the back-up plate.
The last column (P_i) is the resultant asked for in step 4.7.

Coordinate system (reader, figure 4.2 and section 4.5):
    x, z : in the plane of the back-up plate
    y    : normal to the spacecraft wall
    M_y  : positive by the right-hand rule about +y, so M_y = z*F_x - x*F_z

Units: N and mm (moments in N mm). Keep the fastener coordinates in mm.
"""

import contextlib
import io
import math
import sys
from pathlib import Path

# Import Spacing from the neighbouring 4.4 folder.
# FastenerPattern prints while it is imported, so the output is muted here.
project_folder = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_folder / "4.4-Fastener Spacing"))
with contextlib.redirect_stdout(io.StringIO()):
    from FastenerPattern import Spacing


# ----------------------------------------------------------------------
# INPUTS, change these when the design changes
# ----------------------------------------------------------------------
# In-plane loads on the back-up plate (same values as FastnerMoment.py,
# renamed to the x-z plane of the reader)
F_X = 329.6          # N, along the hinge axis
F_Z = 1098.7         # N, transverse
M_Y_APPLIED = 439500 # N mm, moment about the plate normal

# Point where F_X and F_Z act, in the fastener coordinate system
X_F = 0.0            # mm
Z_F = 0.0            # mm

# Fastener pattern, same arguments as Spacing() in step 4.4
MATERIAL = 1         # 0 = metal, 1 = composite
D_2 = 2              # mm, fastener hole diameter
CONSERVATIVE = 0
T_1 = 1              # mm, flange thickness
ROWS = 2             # a
COLUMNS = 2          # b


def fastener_cg(x_cords, z_cords, areas):
    """Eq. 4.1: area-weighted c.g. of the fastener pattern."""
    A_total = sum(areas)
    x_cg = sum(A * x for A, x in zip(areas, x_cords)) / A_total
    z_cg = sum(A * z for A, z in zip(areas, z_cords)) / A_total
    return x_cg, z_cg


def fastener_forces(x_cords, z_cords, F_x, F_z, M_y_applied=0.0,
                    x_F=0.0, z_F=0.0, areas=None):
    """
    Step 4.6 and 4.7 for one load case.

    Returns (results, M_cgy, (x_cg, z_cg)). results holds one dict per
    fastener with the direct forces, the moment force and the resultant P.
    """
    n_f = len(x_cords)
    if areas is None:
        areas = [1.0] * n_f          # equal fasteners, the area cancels out

    x_cg, z_cg = fastener_cg(x_cords, z_cords, areas)

    # F_cgx and F_cgz are F_x and F_z moved to the fastener c.g.
    F_cgx = F_x
    F_cgz = F_z

    # Moving the forces to the c.g. adds a moment about y
    M_cgy = M_y_applied + (z_F - z_cg) * F_x - (x_F - x_cg) * F_z

    # Sum of A_i * r_i^2
    sum_Ar2 = sum(A * ((x - x_cg) ** 2 + (z - z_cg) ** 2)
                  for A, x, z in zip(areas, x_cords, z_cords))

    results = []
    for i, (A, x, z) in enumerate(zip(areas, x_cords, z_cords), start=1):
        dx = x - x_cg
        dz = z - z_cg
        r = math.hypot(dx, dz)

        # Eq. 4.2 and 4.3: direct forces, shared equally
        F_in_plane_x = F_cgx / n_f
        F_in_plane_z = F_cgz / n_f

        # Eq. 4.4: moment force, perpendicular to r_i
        if sum_Ar2 > 0:
            F_in_plane_My = M_cgy * A * r / sum_Ar2
            F_My_x = M_cgy * A * dz / sum_Ar2
            F_My_z = -M_cgy * A * dx / sum_Ar2
        else:                        # single fastener, no moment arm
            F_in_plane_My = F_My_x = F_My_z = 0.0

        # Step 4.7: vector sum of the three forces
        P_x = F_in_plane_x + F_My_x
        P_z = F_in_plane_z + F_My_z
        P = math.hypot(P_x, P_z)

        results.append({
            "fastener": i, "x": x, "z": z, "r": r,
            "F_in_plane_x": F_in_plane_x,
            "F_in_plane_z": F_in_plane_z,
            "F_in_plane_My": F_in_plane_My,
            "P_x": P_x, "P_z": P_z, "P": P,
        })

    return results, M_cgy, (x_cg, z_cg)


if __name__ == "__main__":
    x_cords = []
    z_cords = []
    with contextlib.redirect_stdout(io.StringIO()):
        Spacing(MATERIAL, D_2, CONSERVATIVE, x_cords, z_cords,
                T_1, ROWS, COLUMNS)

    areas = [math.pi * D_2 ** 2 / 4] * len(x_cords)

    results, M_cgy, (x_cg, z_cg) = fastener_forces(
        x_cords, z_cords, F_X, F_Z, M_Y_APPLIED, X_F, Z_F, areas)

    print(f"Number of fasteners n_f : {len(results)}")
    print(f"Fastener c.g. (x, z)    : ({x_cg:.2f}, {z_cg:.2f}) mm")
    print(f"F_cgx, F_cgz            : {F_X:.1f} N, {F_Z:.1f} N")
    print(f"F_cg                    : {math.hypot(F_X, F_Z):.1f} N")
    print(f"M_cgy                   : {M_cgy:.1f} N mm")
    print()

    header = (f"{'i':>2} {'x':>8} {'z':>8} {'r':>7} {'F_x/n':>8} "
              f"{'F_z/n':>8} {'F_My':>9} {'P_x':>9} {'P_z':>9} {'P_i':>9}")
    print(header)
    print("-" * len(header))
    for f in results:
        print(f"{f['fastener']:>2} {f['x']:>8.2f} {f['z']:>8.2f} "
              f"{f['r']:>7.2f} {f['F_in_plane_x']:>8.1f} "
              f"{f['F_in_plane_z']:>8.1f} {f['F_in_plane_My']:>9.1f} "
              f"{f['P_x']:>9.1f} {f['P_z']:>9.1f} {f['P']:>9.1f}")

    critical = max(results, key=lambda f: f["P"])
    print()
    print(f"Highest in-plane load: fastener {critical['fastener']} at "
          f"({critical['x']:.2f}, {critical['z']:.2f}) mm, "
          f"P = {critical['P']:.1f} N")

    # Equilibrium check: the fastener forces must add up to the applied load
    sum_x = sum(f["P_x"] for f in results)
    sum_z = sum(f["P_z"] for f in results)
    sum_M = sum((f["z"] - z_cg) * f["P_x"] - (f["x"] - x_cg) * f["P_z"]
                for f in results)
    print(f"Check: sum P_x = {sum_x:.1f} N, sum P_z = {sum_z:.1f} N, "
          f"sum moment = {sum_M:.1f} N mm")
