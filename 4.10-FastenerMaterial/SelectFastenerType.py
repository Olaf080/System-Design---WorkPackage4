
import math 

## Fastener -- Material : A286 Alloy 
## Young's Modulus Fastener [Pa]
Eb = 2.01 * 10**11 

## Young's Modulus Backplate [Pa]
Ea = 71.7 * 10**9 
## Thickness Backplate [m]
ta = 0.007
## Young's Modulus Vehicle Wall [Pa]
Ew = 200 * 10**9
## Thickness Vehicle Wall [m]
tw = 0.0017

## Outer / Inner Diamaters [m]
Do = 0
Di = 0.004





## Elongation Values

d1 = 4 * ta / (Ea * math.pi * (Do**2 - Di**2))
d2 = 4 * tw / (Ew * math.pi * (Do**2 - Di**2))

## db = (1 / Eb) * (L / A) 
## Force Ratio

omega = (d1 + d2) / (d1 + d2 + db)

