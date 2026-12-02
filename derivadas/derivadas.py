import numpy as np
import matplotlib.pyplot as plt

def dad(x, f, h = 0.001):
    """
    Esquema de derivada adelantada para funciones "analiticas"
    ----------------------------------------------------------
    x: Intervalo de definición de la función
    f: función a derivar
    h: paso de la derivada
    """
    return (f(x + h) - f(x))/h

def dre(x, f, h = 0.001):
    """
    Esquema de derivada retrasada para funciones "analiticas"
    ----------------------------------------------------------
    x: Intervalo de definición de la función
    f: función a derivar
    h: paso de la derivada
    """
    return (f(x) - f(x-h))/h

def dcent(x, f, h = 0.001):     
    """
    Esquema de derivada centrada para funciones "analiticas"
    ----------------------------------------------------------
    x: Intervalo de definición de la función
    f: función a derivar
    h: paso de la derivada
    """

    return (f(x+h)-f(x-h))/(2*h)


#Esquema para derivada de funciones definidas discretamente

def ddisc(x, f):
    """
    Esquema de derivada para funciones definidas en puntos discretos
    ----------------------------------------------------------------
    x: Arreglo de valores de intervalo de definición de la función
    f: Arreglo de valores de la función

    Notar que aquí utilizamos un esquema centrado para los valores intermedios
    de la derivad, y utilizamos un esquema adelantado y retrasado para los valores
    inicial y final, respectivamente
    """
    N = len(x)
    df = np.zeros(N)
    for i in range(1, N-1):
        df[i] = (f[i+1] - f[i-1])/(x[i+1] - x[i-1])
    df[0] = (f[1] - f[0])/(x[1] - x[0])
    df[N-1] = (f[N-1] - f[N-2])/(x[N-1] - x[N-2])
    return df

def ddiscvec(x, f):
    """
    Esquema de derivada para funciones definidas en puntos discretos
    vectorizado (mas rapido)
    ----------------------------------------------------------------
    x: Arreglo de valores de intervalo de definición de la función
    f: Arreglo de valores de la función

    Notar que aquí utilizamos un esquema centrado para los valores intermedios
    de la derivad, y utilizamos un esquema adelantado y retrasado para los valores
    inicial y final, respectivamente
    """
    df_v = ( f[2:] - f[:-2] )/(x[2:] - x[:-2])
    df0 = ( f[1] - f[0] )/(x[1] - x[0])
    dfN = ( f[-1] - f[-2] )/(x[-1] - x[-2])
    df_v = np.insert(df_v, 0, df0)
    df_v = np.append(df_v, dfN)
    return df_v
