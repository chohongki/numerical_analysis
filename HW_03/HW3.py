'''
n=1, 2, 3 ---쭉쭉 가서  오차율 ε = 0.1, 0.01 일때 n 구하기
'''

import math
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-3.14, 3.15, 0.01)
lenx = len(x)

epsil = [0.1, 0.01, 0.001, 0.0001, 0.00001, 0.000001]
iternum = []
yepsil = []

cnt = 0
n = 1
before_res = 0

while cnt < len(epsil):
	res = 0

	for i in x:
		fx = 0
		# f_n - f_(n-1) 을 하면 최종적으로 (1-(-1)**n)*(math.sin(n*x)/n) * 2/pi가 남음
		# 또한 m이 짝수일때는 (1-(-1)**m)*(math.sin(m*x)가 항상 0이 나오게 된다
		# 따라서 n이 짝수일 때 f_n - f_(n-1) = 0이 나오므로 n이 짝수일 때는 생략한다
		# 2/pi * (1-(-1)**m) = 4*pi 는 서로 약분되여 없어진다
		for j in range(1, n+1, 2):
			fx += math.sin(j*i)/j
		res += abs((math.sin(n*i)/n) / fx)
	res /= len(x)

	

	if res <= epsil[cnt]:
		iternum.append(n-2)
		yepsil.append(before_res)
		cnt += 1

	before_res = res

	print(n, ' : ', res)
	if cnt==0:
		n += 2
	else :
		n += 10**cnt

print(iternum)
print(yepsil)

plt.plot(iternum, yepsil, 'o')


plt.xscale('log')
plt.yscale('log')

plt.xlabel('n')
plt.ylabel('ε')

plt.title('HW2')
plt.show()