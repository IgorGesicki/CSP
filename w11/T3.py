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

    
L = 101
grid = np.zeros((L+2, L+2), dtype=int)
grid[:,:] += 7
grid[0, :] = grid[-1, :] = 0
grid[:, 0] = grid[:, -1] = 0

filenames = []



aval = np.zeros_like(grid)
aval_sum = 0
n_s = 0
plt.clf() # clear the figure
fig = plt.gcf() # get the current figure
plt.imshow(grid[1:-1, 1:-1], interpolation='nearest', cmap='magma', vmin=-0.5, vmax=10)
plt.title(f'Sandpile, grains added {0:06d}')
plt.savefig(f'img{0:06d}.png')
filenames.append(f'img{0:06d}.png') # for the animation
while np.max(grid) > 3:
    n_s += 1
    sweep(grid)
    if n_s%10 == 0:
            plt.clf() # clear the figure
            fig = plt.gcf() # get the current figure
            plt.imshow(grid[1:-1, 1:-1], interpolation='nearest', cmap='magma', vmin=-0.5, vmax=10)
            plt.title(f'Sandpile, grains added {n_s:06d}')
            plt.savefig(f'img{n_s:06d}.png')
            filenames.append(f'img{n_s:06d}.png') # for the animation

    
plt.clf() # clear the figure
fig = plt.gcf() # get the current figure
plt.imshow(grid[1:-1, 1:-1], interpolation='nearest', cmap='magma', vmin=-0.5, vmax=10)
plt.title(f'Sandpile, grains added {10000000}')
plt.savefig(f'img{10000000}.png')
filenames.append(f'img{10000000}.png')

    
with imageio.get_writer('movie.gif', mode='I') as writer:
    for filename in filenames:
        image = imageio.imread(filename)
        writer.append_data(image)  