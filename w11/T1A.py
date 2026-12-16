import matplotlib.pyplot as plt
import numpy as np


# One sweep: find unstable sites before updates
def sweep(grid):
    ix, iy = np.where(grid > 3)
    grid[ix, iy] -= 4
    grid[ix+1, iy] += 1
    grid[ix-1, iy] += 1
    grid[ix, iy+1] += 1
    grid[ix, iy-1] += 1
    # Empty the sink border
    grid[0, :] = grid[-1, :] = 0
    grid[:, 0] = grid[:, -1] = 0
    return None

def deposit(grid):
    x, y = np.random.randint(1,L+1,size=2)
    grid[x,y] += 1
    return None
    

L = 31
grid = np.zeros((L+2, L+2), dtype=int)
n_max= 10000
h_vec = []
t_vec = []
t_end = 2.2
n_end = t_end*L**2
h_stat = []

for n in range(0,n_max):
    while np.max(grid) > 3:
        sweep(grid)
    deposit(grid)
    h_vec.append(1/L**2*np.sum(grid))
    t_vec.append(n/L**2)
    if n > n_end:
        h_stat.append(1/L**2*np.sum(grid))
        
        

plt.title(f"Transient end t={t_end}. Stat. mean= {round(np.mean(h_stat),4)}")
plt.axvline(x=t_end, color="red", linestyle="--", linewidth=1.5)
plt.plot(t_vec,h_vec)
plt.show()