import numpy as np


def variance(arr: list):
    length = len(arr)
    mean = np.mean(arr)
    s = 0

    for i in range(length):
        s += (arr[i]-mean)**2

    return s/(length-1)

def sd(arr: list):
    return(np.sqrt(variance(arr)))

def z_score(M: float, sd: float, value: float): #z - шкала, которая преобразовывает выборку в данные, где M = 0, D = sd = 1
    return ((value - M)/sd) # здесь считаем это значение для конкретного элемента

def se(sd, n): # - стандартная ошибка среднего
    return float(sd/np.sqrt(n))

def t(x1, x2, m1, m2, sd1, sd2, n1, n2): #критерий t-стьюдента
    se = np.sqrt((sd1**2/n1) + (sd2**2/n2))
    t = ((x1-x2)-(m1-m2))/se
    df = n1 + n2 - 2
    return nr.array([t, df], dtype = float)

def r(x: list, y: list, m1:float, m2:float):#корреляция 
    num = 0
    for i in range(len(x)):
        num += (x[i]-m1)*(y[i]-m2)
    
    s1 = 0 
    s2 = 0
    for i in range(len(x)):
        s1 += (x[i]-m1)**2
        s2 += (y[i]-m2)**2

    den = np.sqrt(s1*s2)
    return float(num/den)

def reg(sdy:float , sdx:float, r:float, my:float, mx:float): #нахождение параметров у регриссионной модели
    b1 = sdy/sdx * r
    b0 = my - b1*mx
    return np.array([b1, b0], dtype=float)



