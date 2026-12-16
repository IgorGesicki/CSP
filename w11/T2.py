import matplotlib.pyplot as plt
import numpy as np
import imageio.v2 as imageio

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

def sweep_aval(grid,aval):
    ix, iy = np.where(grid > 3)
    grid[ix, iy] -= 4
    grid[ix+1, iy] += 1
    grid[ix-1, iy] += 1
    grid[ix, iy+1] += 1
    grid[ix, iy-1] += 1
    aval[ix, iy] = 1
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
n_init = 5000
n_max= 120000-n_init
h_vec = []
t_vec = []
s_vec = []
filenames = []


for n in range(0,n_init):
    while np.max(grid) > 3:
        sweep(grid)
    deposit(grid)
    h_vec.append(1/L**2*np.sum(grid))
    t_vec.append(n/L**2)


for n in range(0,n_max):
    aval = np.zeros_like(grid)
    aval_sum = 0
    while np.max(grid) > 3:
        sweep_aval(grid,aval)
    deposit(grid)
    h_vec.append(1/L**2*np.sum(grid))
    t_vec.append(n/L**2)
    s_vec.append(np.sum(aval))
    # plt.clf() # clear the figure
    # if n%500 == 0:
    #     plt.clf() # clear the figure
    #     fig = plt.gcf() # get the current figure
    #     plt.imshow(grid[1:-1, 1:-1], interpolation='nearest', cmap='magma', vmin=-0.5, vmax=3.5)
    #     plt.title(f'Sandpile, grains added {n:06d}')
    #     plt.savefig(f'img{n:06d}.png')
    #     filenames.append(f'img{n:06d}.png') # for the animation

# stats: list of positive integer avalanche areas
N = np.bincount(s_vec)
S = np.arange(len(N))
mask = (S > 0) & (N > 0)
plt.loglog(S[mask], N[mask], '.')
x = np.linspace(1,1000)
y = 8000/x
plt.plot(x,y)
plt.show()
    
# with imageio.get_writer('movie.gif', mode='I') as writer:
#     for filename in filenames:
#         image = imageio.imread(filename)
#         writer.append_data(image)  