import math
import numpy as np

# input값 받기
input = 1.1

x = [0, 0.2, 0.5, 1.7, 2.9, 4, 5.2]
n = len(x)
fx = []

# fx값 세팅
for i in x:
	fx.append(float('%.6f' %(1/(1 + i**2))))

matrix = np.zeros((n, n))
sigma = np.zeros(n)
res = np.zeros(n)

# sigma 행렬 구하는 과정
for i in range(1, n-1):

	matrix[i][i-1] = x[i] - x[i-1]
	matrix[i][i] = 2*(x[i+1] - x[i-1])
	matrix[i][i+1] = x[i+1] - x[i]

	res[i] = 6 * ((fx[i+1] - fx[i])/(x[i+1] - x[i]) - (fx[i] - fx[i-1])/(x[i] - x[i-1]))

matrix[1][0] = 0
matrix[n-2][n-1] = 0

# Thomas Method
P = np.zeros(n)
Q = np.zeros(n)

P[1] = -matrix[1][2]/matrix[1][1]
Q[1] = res[1]/matrix[1][1]
for i in range(2, n-1):
	P[i] = -(matrix[i][i+1] / (matrix[i][i] + matrix[i][i-1]*P[i-1]))
	Q[i] = -((res[i] - matrix[i][i-1] * Q[i-1]) / (matrix[i][i] + matrix[i][i-1]*P[i-1]))  

for i in range(n-2, 1, -1):
	sigma[i] = P[i] * sigma[i+1] + Q[i]

# input값에 따른 i값 구하기
idx = 0
for i in range(n):
	if input < x[i]:
		idx = i
		break

# 결과값
hi = x[idx]-x[idx-1]
f_result = (sigma[idx-1]/6*hi) * (x[idx] - input)**3 + (sigma[idx-1]/6*(hi)) * (input - x[idx-1])**3 \
			+ (fx[idx-1]/hi - sigma[idx-1]*hi/6) * (x[idx] - input) + (fx[idx]/hi - sigma[idx]*hi/6) * (input-x[idx-1])

print("f(%f) = "%input, f_result)