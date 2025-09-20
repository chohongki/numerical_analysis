import numpy as np
import time
import matplotlib.pyplot as plt
import math

n = [10, 50, 100, 300, 500, 1000]
running_time = []
error = []

def Gauss_Elimination(n):
	a = np.zeros((n, n))
	b = np.ones(n)
	x = np.zeros(n)

	start_time = time.time()	# 시간 측정 시작

	# set a
	for i in range(n):
		for j in range(n):
			a[i][j] = (1/((i+j+1)**2))

	for k in range(n-1):
		# Elimination
		for i in range(k+1, n):
			factor = a[i][k]/a[k][k]
			a[i][k] = factor
			for j in range(k+1, n):
				a[i][j] -= a[k][j] * factor
			b[i] -= b[k] * factor

	# Subtitution
	x[n-1] = b[n-1] / a[n-1][n-1]

	for i in range(n-1, -1, -1):
		sum = 0
		for j in range(i+1, n):
			sum += a[i][j] * x[j]
		x[i] = (b[i]-sum)/a[i][i]

	running_time.append(time.time()-start_time)	# 시간 측정 끝

	# reset a, b
	for i in range(n):
		for j in range(n):
			a[i][j] = (1/((i+j+1)**2))
	b = np.ones(n)

	# 에러 계산
	res = []

	for i in range(n):
		sum = 0
		for j in range(n):
			sum += a[i][j] * x[j]
		res.append(sum - b[i])

	sum = 0
	for i in res:
		sum += i**2
	error.append(math.sqrt(sum))


for num in n:
	Gauss_Elimination(num)
	print('n = %d Finished' %num)

plt.figure(1)
plt.plot(n, running_time)
plt.plot(n, list(map(lambda x: x**3, n)),'--')

plt.xscale('log')
plt.yscale('log')

plt.xlabel('n')
plt.ylabel('CPU Time')

plt.legend(['CPU Time','n³'])

plt.title('HW7')

plt.figure(2)
plt.plot(n, error)

plt.xlabel('n')
plt.ylabel('||Ax - b||')

plt.title('HW7')
plt.show()
