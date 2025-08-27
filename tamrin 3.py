# parham peyravi tamrin 3
import numpy as np; import matplotlib.pyplot as plt
x=np.linspace(-5,5,500)
y1=x**3
y2=np.cos(1.2*x)
y3=np.exp(-(x**2))
plt.plot(x,y1,'b',linestyle='--')
plt.fill_between(x, y1, 0, color='blue', alpha=0.3)
plt.title('plot of x^3')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.show()
plt.plot(x,y2,'g',linestyle='--',label='cos(1.2*x)')
plt.plot(x,y3,'r',label='exp(-x^2)')
plt.title('plot of mathematical functions')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.show()