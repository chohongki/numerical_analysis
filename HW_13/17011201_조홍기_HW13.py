import numpy as np

n = 20
error = 0.00000001
A = np.zeros((n, n))

# set a
for i in range(n):
	for j in range(n):
		A[i][j] = (1/((i+j+1)**2))


# guess V
V = [1 for i in range(n)]
AV = np.zeros(n)

# AV_0 값 세팅
for i in range(n):
	sum = 0
	for j in range(n):
		sum += A[i][j] * V[j]
	AV[i] = sum

cnt = 0
p = AV[0]	# p1
while cnt < 100 :	# stopping condition
	
	for i in range(n):
		for j in range(n):
			V[j] = AV[j] / p
		sum = 0
		for j in range(n):
			sum += A[i][j] * V[j]
		AV[i] = sum

	p = AV[0]

	# stopping condition
	epsil = 0
	for i in range(n):
		epsil += AV[i] - p * V[i]

	if abs(epsil) < error :
		break
	cnt += 1

lam = p	# pn

print('|λ|_max = ', abs(lam))