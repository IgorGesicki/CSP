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

# def deposit(grid):
#     grid[L//2+1,L//2+1] += 1
#     return None
    
def deposit(grid):
    x, y = np.random.randint(1,L+1,size=2)
    grid[x,y] += 1
    return None
    
    
L = 31
grid = np.zeros((L+2, L+2), dtype=int)
n_max= 20000
h_vec = []
t_vec = []
filenames = []

for n in range(0,n_max):
    while np.max(grid) > 3:
        sweep(grid)
    deposit(grid)
    h_vec.append(1/L**2*np.sum(grid))
    t_vec.append(n/L**2)
    plt.clf() # clear the figure
    if n%500 == 0:
        plt.clf() # clear the figure
        fig = plt.gcf() # get the current figure
        plt.imshow(grid[1:-1, 1:-1], interpolation='nearest', cmap='magma', vmin=-0.5, vmax=3.5)
        plt.title(f'Sandpile, grains added {n:06d}')
        plt.savefig(f'img{n:06d}.png')
        filenames.append(f'img{n:06d}.png') # for the animation

    
with imageio.get_writer('movie.gif', mode='I') as writer:
    for filename in filenames:
        image = imageio.imread(filename)
        writer.append_data(image)  