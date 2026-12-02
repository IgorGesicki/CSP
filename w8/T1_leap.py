import numpy as np
import matplotlib.pyplot as plt

m = 0.1
M = 500.0
G= 0.01
dt=0.001



def V(r):
    return -G*M*m/np.sqrt(np.dot(r,r))

def F(r):
    return -G*M*m/(np.sqrt(np.dot(r,r)))**3*r
    
def Leap(r,p):
    p_new=p+F(r)*dt
    return np.array([r+p_new/m*dt, p_new])
# return rn+1, p-12, p+12




def main():
    fig, ([(ax1), (ax2)], [(ax3), (ax4)]) = plt.subplots(2, 2)
    rn = np.array([2,0])
    pn = np.array([0,0.1])
    p0=pn-1/2*F(rn)*dt
    rx = rn[0]
    ry = rn[1]
    potential_e=[V(rn)]
    Kinetic_e=[pn.dot(pn)/(2*m)]
    for N in range(0,50000):
        potential_e = np.append(potential_e,V(rn))
        rn, pn = Leap(rn,pn)
        rx = np.append(rx,rn[0])
        ry = np.append(ry,rn[1])

        Kinetic_e = np.append(Kinetic_e,pn.dot(pn)/(2*m))
        
        
    N_vec=np.arange(0,50001,1)
    ax1.scatter(rx,ry,s=5)
    ax2.scatter(N_vec,potential_e,s=5)
    ax3.scatter(N_vec,Kinetic_e,s=5)
    ax4.scatter(N_vec,np.add(Kinetic_e,potential_e))
    plt.show()
    return None

main()