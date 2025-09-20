import math
from scipy import special

#물의 물성치

#고체
Ks = 0.0053
As = 0.0115
Cs = 0.465

#액체
Kl = 0.00144
Al = 0.00144
Cl = 1.0

rho_dhf = 73.6
rho = 1 	# 1000kg/m^3 = 1g/cm^3
dhf = rho_dhf / rho

#온도
Tm = 0
Ti = 3
Tb = -5

#두께
delta = 3

#에러 한도
err = 0.000001	

def f(lam):	#lambda 값 받아서 식 계산
	Ste = dhf / (Cs*(Tm - Tb))
	res = (Tm-Ti)*Kl/((Tm-Tb)*Ks) * math.sqrt(As/Al) * \
	math.exp(-(As/Al)*(lam**2)) / special.erfc(math.sqrt(As/Al)*lam) + \
	math.exp(-lam**2) / special.erf(lam) - Ste*lam*math.sqrt(math.pi)
	return res

def Secant(lam_1, lam_0):	#초기 람다값 받아서 Secant 방식으로 값 찾아감
	while True:
		res = lam_1 - f(lam_1) * (lam_1 - lam_0)/(f(lam_1) - f(lam_0))
		lam_0 = lam_1
		lam_1 = res
		Ox = (lam_1-lam_0)/lam_1 	#에러율
		if Ox < err: break
	return lam_1


lam_0 = 0.1
lam_1 = 0.11

lam = Secant(lam_1, lam_0)

t = delta**2 / (4*As*lam**2)

print("t = ", t)
