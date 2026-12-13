import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import imageio.v2 as imageio
import numpy as np
from itertools import pairwise

N = particle_number = 16
n = 4
L = 8
d = 2
box_size = 8.0
eps = 1.0
sigma = 1.0
radius = sigma / 2
dt = 0.0001
temp = 2.5
kB = 1
m = 1

particles = []
filenames = []   

class Particle:
    """Class describing a single gas particle
    """
    def __init__(self, radius, pos, vel):
        self.radius = radius
        self.r = pos # position
        self.v = vel # velocity
     
def V(r):
    return 4*eps*((sigma/np.linalg.norm(r))^12-(sigma/np.linalg.norm(r))^6)
  
def image(r):
    for k in range(0,2):
        if r[k] > box_size / 2:
            r[k] -= box_size
        elif r[k] < -box_size / 2:
            r[k] += box_size
    return r
     
  
def F(r):
    r_norm = np.linalg.norm(r)
    if r_norm > 2.5*sigma:
        return np.zeros(2)
    else:
        return 48 * eps / sigma**2 * ((sigma/r_norm)**14 - 0.5 * (sigma/r_norm)**8) * r   
     
def total_forces(particles):
    forces = np.zeros((particle_number, 2))
    for i in range(particle_number):
        for j in range(i+1, particle_number):
            r_ij = particles[i].r - particles[j].r
            r_ij = image(r_ij)

            F_ij = F(r_ij)

            forces[i] += F_ij
            forces[j] -= F_ij
    return forces



        
def Leap(r1,v,F_c):
    p_new=v*m+[F_c[0]*dt,F_c[1]*dt]
    return np.array([r1+p_new/m*dt, p_new])        
    
def initialise():
    for i in range(0,n):
        for j in range(0,n):
            particles.append(Particle(radius,np.array([(i+1/2)*d,(j+1/2)*d]),np.array([np.random.uniform(-1/2,1/2),np.random.uniform(-1/2,1/2)])))
    
    
    v_cm = np.mean([p.v for p in particles], axis=0)
    for particle in particles:
        particle.v = particle.v - v_cm
    
    
    sum_vsqmean = 0
    for particle in particles:
        sum_vsqmean += np.dot(particle.v,particle.v)
    v_sqmean = 1/N*sum_vsqmean
    s = np.sqrt((kB*temp)/(1/2*m*v_sqmean))
    for particle in particles:
        particle.v = particle.v*s
    
    return None
    

def main():
    for i in range(0,10000):  
        if i%100==0:
            plt.clf() # clear the figure
            fig = plt.gcf() # get the current figure
            for p in particles: # loop over particles
                a = plt.gca()
                # circle at the particle position
                cir = Circle((p.r[0], p.r[1]), radius=p.radius)
                a.add_patch(cir) # add the circle to the figure
                plt.plot() # draw
            plt.xlim((0, box_size)) # region to be drawn
            plt.ylim((0, box_size))
            fig.set_size_inches((6, 6)) # size of the figure
            plt.title(f'Lennard-Jones gas simulation, step {i:06d}')
            plt.savefig(f'img{i:06d}.png')
            filenames.append(f'img{i:06d}.png') # for the animation
              
        Forces = total_forces(particles)
        
        for j, p in enumerate(particles):
            rn, pn = Leap(p.r,p.v,Forces[j])
            p.r = rn
            p.v = pn/m
            p.r = p.r % L 

        
            
    with imageio.get_writer('movie.gif', mode='I') as writer:
        for filename in filenames:
            image = imageio.imread(filename)
            writer.append_data(image)    
        
    return None

initialise()
main()
        
    


