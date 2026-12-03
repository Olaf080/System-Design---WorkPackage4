
import math 

## Fastener -- Material : A286 Alloy 
## Young's Modulus Fastener [Pa]
Eb = 2.01 * 10**11 
## Coefficient of Thermal Expansion [1/K]
alphak = 17 * 10 ** -6

## Young's Modulus Backplate [Pa]
Ea = 71.7 * 10**9 
## Thickness Backplate [m]
ta = 0.007
## Young's Modulus Vehicle Wall [Pa]
Ew = 200 * 10**9
## Thickness Vehicle Wall [m]
tw = 0.0017

## Outer / Inner Diamaters [m]
Do = 0.007
Di = 0.004
Anut = 10.5 * 10 ** -6

## Fastener dimensions Extra
## Head Length [m]
lh = 0.004
## Nut Length [m]
ln = 0.0032
## Nut Height [m]
hn = 0.007


## Elongation Values

d1 = 4 * ta / (Ea * math.pi * (Do**2 - Di**2))
d2 = 4 * tw / (Ew * math.pi * (Do**2 - Di**2))

db = (1 / Eb) * (((tw + ta) / (math.pi * (Di/2)**2)) + (lh/(math.pi * ((Do/2)**2)-(Di/2)**2)) + (ln/Anut))

## Force Ratio
## Acceptable Results (0.1 - 0.3)

omega = (d1 + d2) / (d1 + d2 + db) 
print(omega)


