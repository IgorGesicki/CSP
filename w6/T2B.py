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

def C(lattice, r):
    np.mean(lattice*np.roll(lattice, -r, axis=1))
 
def main(T):
    R_vals = []
    r_max=120
    Beta = 1/T
    lattice = 2*np.random.randint(2, size=(L,L))-1   
    for t in range(time+1):
        sweepHB(lattice, Beta, Jx, Jy)
        if t == 20:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
        if t == 50:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
        if t == 100:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
        if t == 200:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
        if t == 500:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
        if t == 1000:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
        if t == 2000:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
        if t == 5000:
            C = np.zeros(r_max + 1)
            for r in range(r_max + 1):
                C[r] = np.mean(lattice * np.roll(lattice, -r, axis=1))
            R_vals.append(np.where(C < 0.3)[0][0])
    return R_vals


    
t_vec=[20,50,100,200,500,1000,2000,5000]
ref = []
for i in t_vec:
    ref.append(i**(1/2))

fig = plt.figure()
ax = plt.gca()
plt.scatter(t_vec,main(T))
plt.plot(t_vec,ref)
ax.set_yscale('log')
ax.set_xscale('log')

plt.show()