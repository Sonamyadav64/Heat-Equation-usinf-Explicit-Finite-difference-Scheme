import numpy as np
import matplotlib.pyplot as plt

# Parameters
L = 1.0           # Length of the rod
T = 0.1           # Total time
nx = 50           # Number of spatial points
nt = 1000         # Number of time steps
alpha = 0.01      # Thermal diffusivity

dx = L / (nx - 1)
dt = T / nt
x = np.linspace(0, L, nx)

# Stability condition check
if alpha * dt / dx**2 > 0.5:
    raise ValueError("Stability condition not met. Reduce dt or increase dx.")

# Initial condition: u(x,0) = sin(pi*x)
u = np.tan(np.pi * x)

# Boundary conditions: u(0,t) = u(L,t) = 0
u[0] = 0
u[-1] = 0

# Time stepping
for n in range(nt):
    u_new = u.copy()
    for i in range(1, nx - 1):
        u_new[i] = u[i] + alpha * dt / dx**2 * (u[i+1] - 2*u[i] + u[i-1])
    u = u_new.copy()
    
print("Initial u:", np.round(u, 4))
print("Next time step u:", np.round(u_new, 4))

# Plot final result
plt.plot(x, u, label='Temperature at t={:.2f}'.format(T))
plt.xlabel('Position')
plt.ylabel('Temperature')
plt.title('1D Heat Equation (Explicit FDM)')
plt.legend()
plt.grid(True)
plt.show()
