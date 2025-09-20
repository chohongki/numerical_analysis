import numpy as np

# dz/dx = h'(T-Ta), dT/dx = z로 하여 풀었습니다.

def T(z):
	return z

def Z(T):
	# 초기값 세팅
	Ta = 20
	h = 0.01
	return h*(T-Ta)

# Runge-Kutta Method
def RK(z0, t0, dx, L):
	for i in np.arange(0, L, dx):
		# k값 계산
		kz1 = Z(t0)
		kt1 = T(z0)
		kz2 = Z(t0+kt1*dx/2)
		kt2 = T(z0+kz1*dx/2)
		kz3 = Z(t0+kt2*dx/2)
		kt3 = T(z0+kz2*dx/2)
		kz4 = Z(t0+kt3*dx)
		kt4 = T(z0+kz3*dx)

		z0 = z0 + (kz1 + 2*(kz2+kz3) + kz4)*dx/6
		t0 = t0 + (kt1 + 2*(kt2+kt3) + kt4)*dx/6

	return t0

# z(0) = a, T(0) = b
a = 12.7	# 임의로 설정한 z(0)
b = 40

# 초기값 세팅
dx = 0.1
L = 10

print('T = ', RK(a, b, dx, L))
