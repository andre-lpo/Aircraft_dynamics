import numpy as np

def forward_euler(f, t_s, x, h_s, vmod, amod):
    
    # Performs forward Euler Integration to approximate the solution of a differential equation

    # Input Args:
    #     f: A function representing the right-hand side of the differential equation (dx/dt = f(t,x))
    #     t_s: A vector of points in time at wich numerical solution will be approximated
    #     x:   The numerically approximated solution data to the DE, f
    #     h_s: The step size in seconds
    
    # Returns:
    #     t_s: A vector of points in time at which numerical solution was approximated
    #     x:   The numerically approximated solution data to the DE,f 
    
# Forward Euler Numerical Integration

    for i in range(1, len(t_s)):
        x[:,i] = x[:,i-1] + h_s * f(t_s[i-1], x[:,i-1], vmod, amod) # Forward Euler formula

    return t_s, x


def rk4(f, t, x, h, vmod, amod):

    nt = len(t)

    for i in range(nt - 1):

        k1 = f(t[i], x[:, i], vmod, amod)

        k2 = f(
            t[i] + h/2,
            x[:, i] + h*k1/2,
            vmod,
            amod
        )

        k3 = f(
            t[i] + h/2,
            x[:, i] + h*k2/2,
            vmod,
            amod
        )

        k4 = f(
            t[i] + h,
            x[:, i] + h*k3,
            vmod,
            amod
        )

        x[:, i+1] = x[:, i] + h/6*(k1 + 2*k2 + 2*k3 + k4)

    return t, x