
def rectangulo(f, a, b, h):
    """
    Aproxima la integral numerica de la funcion f por medio de suma de areas
    de rectangulos de altura f(x) y ancho h
    ------------------------------------------------------------------------
    f: funcion integrando
    a, b: limites de integracion
    h: ancho de los rectangulos (paso del metodo)
    """
    x = np.arange(a,b,h)
    sum = 0
    for x_i in x:
        sum = sum + f(x_i)*h
    return sum

def trapezoide(f, a, b, h):
    """
    Aproxima la integral numerica de la funcion f por medio de suma de areas
    de rectangulos de altura (f(x+h) + f(x))/2 y ancho h
    ------------------------------------------------------------------------
    f: funcion integrando
    a, b: limites de integracion
    h: ancho de los rectangulos (paso del metodo)
    """
    x = np.arange(a, b, h)
    sum = 0
    for i in x:
        sum = sum + (f(x + h) + f(x))*h/2
    return sum

def simpson(f, a, b, h, *args):
    """
    Obtiene la integral numérica de la función f por medio de la regla
    de Simpson
    -----------------
    f: Función integrando
    a, b: Límites de integración
    h: determina el numero de nodos a utilizar
    """
    x = np.arange(a, b, 2*h)
    return (h/3)*np.sum(f(x, *args) + 4*f((x+h), *args) + f(x + 2*h, *args))
