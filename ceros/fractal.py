import matplotlib.pyplot as plt 
import numpy as np
#Ejemplo practico de busqueda de ceros :3

def Newton(f,h,x0,eps=1e-4): 
    n=0
    while np.abs(f(x0)/h(x0))> eps and np.abs(f(x0))>eps and n<30: 
        x0 = x0 - f(x0)/h(x0)  
        n= n+1
    return x0

#El fractal de Newton resulta de aplicar el método de Newton(-Raphson) a un polinomio (o función) cualquiera


l = lambda x: x**4 - 1
dl = lambda x: 4*x**3


re, im = np.mgrid[-10:10:500j, -10:10:500j] #ahi el j dice que tenga 10 elementos
#Notar que el j define la "resolución" del fractal, para compus mas lentos es
#mejor un j<100 

x0 = re + 1j*im

# plt.scatter(x0.real, x0.imag)
# plt.show()

x = x0.copy()
for i, RE in enumerate(re): #le da un indice a cada uno de los elementos (indice, valor)
    for j,IM in enumerate(im):
        x[i,j] = Newton(l,dl, x0=x0[i,j], eps=1e-4)


plt.scatter(x0.real, x0.imag)
plt.pcolor(x0.real, x0.imag, np.angle(x) )
#plt.scatter(x.real, x.imag, color='red')
plt.colorbar()
plt.show()
