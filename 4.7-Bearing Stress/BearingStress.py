
import sys
from pathlib import Path
fastener_forces_dir = Path(__file__).resolve().parent.parent / "4.6-Fastener Forces"
sys.path.append(str(fastener_forces_dir))

from FastenerForces import P

D = 0.25
t = 0.1

BearingStress = P / (D * t)

print(BearingStress)