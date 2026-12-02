import numpy as np
import matplotlib.pyplot as plt
from scipy import polyfit




fractals = {"sierpinski": {"prob": np.array([1/3, 1/3, 1/3]),
"m": np.array([[0.5, 0, 0, 0.5, 0.25, np.sqrt(3.) / 4],
[0.5, 0, 0, 0.5, 0, 0],
[0.5, 0, 0, 0.5, 0.5, 0]])}, "fern": {"prob": np.array([0.02, 0.09, 0.10, 0.79]),
"m": np.array([[0.001, 0.0, 0.0, 0.16, 0.0, 0.0],
[-0.15, 0.28, 0.26, 0.24, 0.0, 0.44],
[0.2, -0.26, 0.23, 0.22, 0.0, 1.6],
[0.85, 0.04, -0.04, 0.85, 0.0, 1.6]])}}

def plot_fractal(x, y):
    fig, ax = plt.subplots()
    ax.set_facecolor("black")
    ax.spines["top"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(axis="both"
    , which="both"
    , length=0)
    plt.scatter(x, y, s=1, marker="o"
    , lw=0, c="green")
    ax.set_xticks([])
    ax.set_yticks([])
    return fig, ax

def Transform(fractal, x, y):
    mat=fractals[fractal]
    index = np.random.choice(len(mat['prob']), p=mat['prob'])
    m = mat['m'][index]
    xn = m[0]*x+m[1]*y+m[4]
    ny = m[2]*x+m[3]*y+m[5]
    return (xn, ny)

def sierpinski(xvec,yvec,x0,y0,N):
    for i in range(N):
        new=Transform('sierpinski',x0,y0)
        x0 = new[0]
        y0 = new[1]
        xvec.append(new[0])
        yvec.append(new[1])
    return None

def fern(xvec,yvec,x0,y0,N):
    for i in range(N):
        new=Transform('fern',x0,y0)
        x0 = new[0]
        y0 = new[1]
        xvec.append(new[0])
        yvec.append(new[1])
        
    return None


def main_s(r):
    N = 10000
    xvec =[]
    yvec = []
    x0 =0
    y0=0
    sierpinski(xvec,yvec,x0,y0,N)
    hist = np.histogram2d(xvec,yvec,bins=(2**r,2**r))[0]
    containing = np.count_nonzero(hist)
    return containing

r_vec = []
log_vec = []

for r in range(1,8):
    r_vec.append(r)
    log_vec.append(np.log(main_s(r)))
    
    
    
plt.scatter(r_vec,log_vec)

(a, b), V = np.polyfit(r_vec, log_vec, deg=1, cov=True)
ua = np.sqrt(V[0][0])
x = np.linspace(0,8,1000)
plt.plot(x, a*x+b)
print(a/np.log(2))


plt.show()