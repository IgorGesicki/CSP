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
time = 2000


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

 
def main(T):
    Beta = 1/T
    lattice = 2*np.random.randint(2, size=(L,L))-1   
    for t in range(time+1):
        sweepHB(lattice, Beta, Jx, Jy)
        if t == 100:
            plt.imshow(lattice, interpolation='nearest', cmap='magma')
            plt.savefig(f"Task_1_{t}.png", format='png')
        if t == 500:
                    plt.imshow(lattice, interpolation='nearest', cmap='magma')
                    plt.savefig(f"Task_1_{t}.png", format='png')
        if t == 1000:
                    plt.imshow(lattice, interpolation='nearest', cmap='magma')
                    plt.savefig(f"Task_1_{t}.png", format='png')
        if t == 2000:
                    plt.imshow(lattice, interpolation='nearest', cmap='magma')
                    plt.savefig(f"Task_1_{t}.png", format='png')
    return None
        
main(T)