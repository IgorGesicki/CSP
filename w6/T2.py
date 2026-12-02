import numpy as np
import matplotlib.pyplot as plt
import random
from numba import njit

r= 1/2
k=1
Jx = J = 1
Jy = 1
L = 400
T = 2
time = 5000


@njit
def neighbours(i):
    return [(i[0] % L,(i[1]+1) % L),((i[0]+1) % L,i[1] % L),((i[0]-1) % L,i[1] % L), (i[0] % L,(i[1]-1) % L)]
@njit
def h(i, jx, jy, lat):
    nei = neighbours(i)
    return jx*(lat[nei[1]]+lat[nei[2]])+jy*(lat[nei[0]]+lat[nei[3]])

@njit
def sweepHB(lat, b, jx, jy):
    for k in range(L*L):
        i = ((np.random.randint(0,high=L)), (np.random.randint(0,high=L)))
        hi = h(i, jx, jy,lat)
        u = random.uniform(0, 1)
        if u < 1/(1+np.exp(-2*b*hi)):
            lat[i]= 1
        else:
            lat[i]= -1
    return None
@njit
def C(lattice, r):
    np.mean(lattice*np.roll(lattice, -r, axis=1))

def main(T):
    r_max=120
    Beta = 1/T
    lattice = 2*np.random.randint(2, size=(L,L))-1   
    for t in range(time+1):
        sweepHB(lattice, Beta, Jx, Jy)
        if t == 10:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            plt.plot(np.arange(0,r_max+1,1),C, label=f'{t}')
        if t == 100:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            plt.plot(np.arange(0,r_max+1,1),C, label=f'{t}')
        if t == 1000:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            plt.plot(np.arange(0,r_max+1,1),C, label=f'{t}')
        if t == 5000:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            plt.plot(np.arange(0,r_max+1,1),C, label=f'{t}')
    plt.legend()
    plt.show()
    return None


    
main(T)