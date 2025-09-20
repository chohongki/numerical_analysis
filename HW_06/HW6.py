import numpy as np

n = 100

a = np.zeros((n, n))
b = np.ones(n)
x = np.zeros(n)

# set a
for i in range(n):
	for j in range(n):
		a[i][j] = (1/((i+j+1)**2))

for k in range(n-1):
	# Pivoting
	max_col = k
	big = abs(a[max_col][k])
	for i in range(k+1, n):
		if big < abs(a[i][k]):
			max_col = i
			big = abs(a[i][k])
	if k != max_col :
		for j in range(n):
			a[k][j], a[max_col][j] = a[max_col][j], a[k][j]
		b[k], b[max_col] = b[max_col], b[k]
	
	# Elimination
	for i in range(k+1, n):
		factor = a[i][k]/a[k][k]
		a[i][k] = factor
		for j in range(k+1, n):
			a[i][j] -= a[k][j] * factor
		b[i] -= b[k] * factor

	print(k, end=' ')

# Subtitution
x[n-1] = b[n-1] / a[n-1][n-1]

for i in range(n-1, -1, -1):
	sum = 0
	for j in range(i+1, n):
		sum += a[i][j] * x[j]
	x[i] = (b[i]-sum)/a[i][i]

print(x)