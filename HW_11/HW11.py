import numpy as np
import matplotlib.pyplot as plt

def f_x(x, y):
	return 2*x-3*y

def f_y(x, y):
	return y-2*x

def Euler(a, b, dt):
	# 초기값 리스트에 대입
	x = [a]
	y = [b]

	for i in np.arange(0, 2, dt):
		# x_i, y_i값 설정
		x0 = x[-1]
		y0 = y[-1]

		x.append(x0 + f_x(x0, y0)*dt)
		y.append(y0 + f_y(x0, y0)*dt)

	return x, y

def Heun(a, b, dt):
	# 초기값 리스트에 대입
	x = [a]
	y = [b]

	for i in np.arange(0, 2, dt):
		# x_i, y_i값 설정
		x0 = x[-1]
		y0 = y[-1]

		x_pre = x0 + f_x(x0, y0)*dt
		y_pre = y0 + f_y(x0, y0)*dt
		x.append(x0 + ((f_x(x0, y0)+f_x(x_pre, y_pre))/2)*dt)
		y.append(y0 + ((f_y(x0, y0)+f_y(x_pre, y_pre))/2)*dt)

	return x, y

# Runge-Kutta Method
def RK(a, b, dt):
	# 초기값 리스트에 대입
	x = [a]
	y = [b]

	for i in np.arange(0, 2, dt):
		# x_i, y_i값 설정
		x0 = x[-1]
		y0 = y[-1]

		# k값 계산
		kx1 = f_x(x0, y0)
		ky1 = f_y(x0, y0)
		kx2 = f_x(x0+kx1*dt/2, y0+ky1*dt/2)
		ky2 = f_y(x0+kx1*dt/2, y0+ky1*dt/2)
		kx3 = f_x(x0+kx2*dt/2, y0+ky2*dt/2)
		ky3 = f_y(x0+kx2*dt/2, y0+ky2*dt/2)
		kx4 = f_x(x0+kx3*dt, y0+ky3*dt)
		ky4 = f_y(x0+kx3*dt, y0+ky3*dt)

		x.append(x0 + (kx1 + 2*(kx2+kx3) + kx4)*dt/6)
		y.append(y0 + (ky1 + 2*(ky2+ky3) + ky4)*dt/6)

	return x, y

# 정확한 그래프
def Correct(dt):
	x = []
	y = []

	for i in np.arange(0, 2+dt, dt):
		
		x.append(5*np.exp(-i) + 3*np.exp(4*i))
		y.append(5*np.exp(-i) - 2*np.exp(4*i))

	return x, y

# x(0) = a, y(0) = b
a = 8
b = 3

dt = 0.1

# 각각 메소드에 따른 결과값 저장
Euler_x, Euler_y = Euler(a, b, dt)
Heun_x, Heun_y = Heun(a, b, dt)
RK_x, RK_y = RK(a, b, dt)
Cor_x, Cor_y = Correct(dt)


#그래프 출력
t = np.arange(0, 2+dt, dt)



# x-t 그래프
plt.figure(1)
plt.title('HW11_x-t graph')
plt.plot(t, Cor_x, 'k')		# 정확한 그래프는 검은색
plt.plot(t, Euler_x, 'r')	# Euler Method는 빨간색
plt.plot(t, Heun_x, 'g')	# Heun's Method는 초록색
plt.plot(t, RK_x, 'b')		# Runge-Kutta Method는 파란색
plt.legend(['Correct','Euler', 'Heun', 'Runge-Kutta'])
plt.xlabel('t')
plt.ylabel('x')

# y-t 그래프
plt.figure(2)
plt.title('HW11_y-t graph')
plt.plot(t, Cor_y, 'k')
plt.plot(t, Euler_y, 'r')
plt.plot(t, Heun_y, 'g')
plt.plot(t, RK_y, 'b')
plt.legend(['Correct','Euler', 'Heun', 'Runge-Kutta'])
plt.xlabel('t')
plt.ylabel('y')
plt.show()