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
temp = 0.1
#temperatura termostatu = temp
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


def total_forces_pressure(particles,T):
    A = L*L
    Fr_sum = 0
    forces = np.zeros((particle_number, 2))
    for i in range(particle_number):
        for j in range(i+1, particle_number):
            r_ij = particles[i].r - particles[j].r
            r_ij = image(r_ij)

            F_ij = F(r_ij)

            forces[i] += F_ij
            forces[j] -= F_ij
            
            Fr_sum+= np.dot(r_ij,F_ij)
            
    p = N*kB*T/A+1/(2*A)*Fr_sum
        
    return p


# tutaj F to wektor total forces

        
def Leap_complete(r,v,F,eta):
    p_new=v*m*(2*eta-1)+[eta*F[0]*dt,eta*F[1]*dt]
    return np.array([r+p_new/m*dt, p_new])        
    
def Leap_half(r,v,F):
    p_new=v*m+[F[0]*dt/2,F[1]*dt/2]
    return np.array([r+p_new/m*dt, p_new])

def inst_temp(v):
    return 1/(2*N*kB)*np.sum(m*v**2)

def eta(T_ext,T_inst):
    return np.sqrt(T_ext/T_inst)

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
    T_vec = []
    P_vec = []
    time = np.arange(0,100000,1)*dt
    for i in range(0,100000):
        if i%1000==0:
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

        
        v_eta = np.zeros((N, 2))
        for j, p in enumerate(particles):
            rn, pn = Leap_half(p.r, p.v, Forces[j])
            v_eta[j] = pn / m

        T_inst = inst_temp(v_eta)
        et = eta(temp, T_inst)

        v_mid = et * v_eta
        T_plot = inst_temp(v_mid)
        p_plot = total_forces_pressure(particles, T_plot)

        T_vec.append(T_plot)
        P_vec.append(p_plot)

        for j, p in enumerate(particles):
            rn, pn = Leap_complete(p.r, p.v, Forces[j], et)
            p.r = rn % L
            p.v = pn / m
        
            
    

    fig, axes = plt.subplots(2, 1, figsize=(8, 8), sharex=True, constrained_layout=True)
    axes[0].plot(time, T_vec, label="Temp")
    axes[1].plot(time,P_vec,label="pressure")
    # axes[0].set_ylim(0, 3)
    axes[0].ticklabel_format(axis="y", useOffset=False)
    axes[0].set_ylabel("Temp")
    axes[1].set_ylabel("Pressure")
    fig.savefig("plots.png", dpi=150)

    with imageio.get_writer('movie.gif', mode='I') as writer:
        for filename in filenames:
            image = imageio.imread(filename)
            writer.append_data(image)    

    return None

initialise()
main()
        
    


