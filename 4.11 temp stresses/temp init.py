import math

Tmin = 106.64
absorb = 0.8 # temp variable
emm = 0.2 # temp variable
S = 14448
sb = 5.67e-8
Aabs = 0.1*0.1 #temp number #directfacing sun
Arad = Aabs + 0.02*0.1#temp number #radiating back out

#temp things
δTmin = abs(Tmin - 298.15)
δTmax = abs(Tmax - 298.15))

Tmax = (absorb * S * Aabs / (sb * emm *Arad))**0.25
print (f"max temperature is {Tmax}K")
print (f"max temperature delta is {δTmax}K")
print (f"min temperature delta is {δTmin}K")

#force things
L = #thickness / length that is to be constracted/expanded
αlug = 
αbolt = 



