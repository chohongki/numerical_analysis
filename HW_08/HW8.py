import numpy as np
import time
import matplotlib.pyplot as plt
import math
from scipy.optimize import curve_fit


n = [10, 50, 100, 300, 500, 1000]
running_time = []
error = []

def LU_Crout(n):
	A = np.zeros((n, n))
	X = np.zeros((n, n))
	I = np.zeros((n, n))

	L = np.zeros((n, n))
	U = np.zeros((n, n))

	Z = np.zeros((n, n))

	# set I
	for i in range(n):
		I[i][i] = 1

	# set A
	for i in range(n):
		for j in range(n):
			A[i][j] = (1/(math.sqrt(i+j+1)))

	start_time = time.time()	# 시간 측정 시작

	# LU Decomposition by Crout
	for k in range(n):
		# L
		for i in range(k, n):
			sum = A[i][k]
			for j in range(k):
				sum -= L[i][j] * U[j][k]
			L[i][k] = sum

		# U
		U[k][k] = 1
		for i in range(k+1, n):
			sum = A[k][i]
			for j in range(k):
				sum -= L[k][j] * U[j][i]
			U[k][i] = sum / L[k][k]

	for k in range(n):
		# calculate Z by L, I (forward subtitution)
		for i in range(n):
			sum = I[i][k]
			for j in range(i):
				sum -= L[i][j] * Z[j][k]
			Z[i][k] = sum / L[i][i]

		# calculate X by U, Z (backward subtitution)
		for i in range(n-1, -1, -1):
			sum = Z[i][k]
			for j in range(i+1, n):
				sum -= U[i][j] * X[j][k]
			X[i][k] = sum / U[i][i]


	# 측정 끝
	running_time.append(time.time()-start_time)

	# 에러 계산
	res = np.zeros((n, n))
	for k in range(n):
		for i in range(n):
			sum = 0
			for j in range(n):
				sum += A[i][j] * X[j][k]
			res[i][k] = sum

	sum = 0
	for i in range(n):
		for j in range(n):
			sum += (res[i][j]-I[i][j])**2

	error.append(math.sqrt(sum))

for num in n:
	LU_Crout(num)
	print('n = %d Finished' %num)


# x^3에 비례하는 임의의 식 설정
def func(x, a, b):
	return a*(x**3) + b


xdata = np.array(n)
ydata = func(xdata, (error[-1]-error[0])/(n[-1]-n[0]), -error[0])	# error의 처음 값과 마지막 값을 통해 기울기 및 시작점 설정

popt, pcov = curve_fit(func, xdata, ydata)

plt.figure(1)
plt.scatter(xdata, ydata, marker='.')	# 기존 error 값들을 그래프에 점으로 표시(단순 데이터)

plt.plot(xdata, func(xdata, *popt), color='r')	# n^3에 비례하는 그래프 빨간 색으로 표시

plt.xscale('log')
plt.yscale('log')

plt.xlabel('n')
plt.ylabel('CPU Time')

plt.title('HW8')

plt.figure(2)
plt.plot(n, error)

plt.xlabel('n')
plt.ylabel('||E||')

plt.title('HW8')
plt.show()
