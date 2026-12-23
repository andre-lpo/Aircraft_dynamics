import numpy as np
import matplotlib.pyplot as plt
import math
import ussa1976

from numerical_integrators import numerical_integration_methods
from governing_equations import flat_earth_eom
from tools.Interpolators import fastInterp1
from tools.Convert import body_to_ned
from vehicle_models.vehicle import get_sphere_vmod, get_bowling_ball_vmod, get_NASA_sphere_vmod,  get_NASA_Atmos03_brick_vmod
# ======================================
# Part 1: Initialization of Simulation
# ======================================

# A. Atmospheric data
atmosphere = ussa1976.compute()

# Get essential gravity and atmospheric data
alt_m = atmosphere["z"].values
rho_kgpm3 = atmosphere["rho"].values

c_mps = atmosphere["cs"].values
g_mps2 = ussa1976.core.compute_gravity(alt_m)

amod = { "alt_m"     : alt_m, \
         "rho_kgpm3" : rho_kgpm3,\
         "c_mps"     : c_mps,\
         "g_mps2"    : g_mps2} # Atmosphere and gravity data

# B. Define vehicle
vmod =  get_NASA_Atmos03_brick_vmod()

#print(f"The analytical terminal velocity is {vmod['Vterm_mps']:.2f} m/s.")


# Set initial conditions (these conditions may be loaded from an aircraft trim routine
# in future versions of the code)

u0_bf_mps  = 1e-10 # avoids divide by zero
v0_bf_mps  = 0
w0_bf_mps  = 0
p0_bf_mps  = 10*math.pi/180
q0_bf_mps  = 20*math.pi/180
r0_bf_mps  = 30*math.pi/180
phi0_rad   = 0*math.pi/180
theta0_rad = 0*math.pi/180
psi0_rad   = 0*math.pi/180
p10_n_m    = 0
p20_n_m    = 0
p30_n_m    = -30000/3.28

# Assign initial conditions to an array

x0 = np.array([
    u0_bf_mps,  # x-axis body-fixed velocity (m/s)
    v0_bf_mps,  # y-axis body-fixed velocity (m/s)
    w0_bf_mps,  # z-axis body-fixed velocity (m/s)
    p0_bf_mps,  # roll rate (rad/s)
    q0_bf_mps,  # pitch rate (rad/s)
    r0_bf_mps,  # yaw rate (rad/s)
    phi0_rad,   # roll angle (rad)
    theta0_rad, # pitch angle (rad)
    psi0_rad,   # yaw angle (rad)
    p10_n_m,    # x-axis position (m)
    p20_n_m,    # y-axis position (m)
    p30_n_m,    # z-axis position (m)
])

# Make the initial condition array a column vector

x0 = x0.transpose(); nx0 = x0.size # Get number of elements in x0

# Set time conditions
t0_s = 0.0
tf_s = 30
h_s = 0.01

# ====================================================================
# Part 2: Numerically approximate solutions to the governing equations
# ====================================================================

# Preallocate the solution array
t_s = np.arange(t0_s, tf_s + h_s, h_s); nt_s = t_s.size
x = np.zeros((nx0, nt_s))

# Assign the initial conition, x0, to solution array, x
x[:, 0] = x0

# Perform forward Euler integration
t_s, x = numerical_integration_methods.rk4(flat_earth_eom.flat_earth_eom, t_s, x, h_s, vmod, amod)

# Data post-processing actions 

# Velocity u, v, w in NED

u_ned_mps, v_ned_mps, w_ned_mps = body_to_ned(x[0,:], x[1,:], x[2,:], x[6,:], x[7,:], x[8,:])

# Airspeed
True_Airspeed_mps = np.zeros((nt_s,1))
for i, element in enumerate(t_s):
    True_Airspeed_mps[i,0] = math.sqrt(x[0,i]**2 + x[1,i]**2 + x[2,i]**2)

# Altitude, speed of sound and air density
Altitude_m = np.zeros((nt_s,1))
Cs_mps = np.zeros((nt_s,1))
Rho_kgpm3 = np.zeros((nt_s,1))

for i, element in enumerate(t_s):
    Altitude_m[i,0] = -x[11,i]
    Cs_mps[i,0]     = fastInterp1(amod["alt_m"], amod["c_mps"], Altitude_m[i,0])
    Rho_kgpm3[i,0]     = fastInterp1(amod["alt_m"], amod["rho_kgpm3"], Altitude_m[i,0])

# Angle of attack
Alpha_rad = np.zeros((nt_s,1))
for i, element in enumerate(t_s):

    if x[0,i] == 0 and x[2,i] == 0:
        w_over_u = 0
    else:
        w_over_u = x[2,i]/x[0,i]

    Alpha_rad[i,0] = math.atan(w_over_u)

# Angle of side slip
Beta_rad = np.zeros((nt_s, 1))
for i, element in enumerate(t_s):

    if x[1,i] == 0 and True_Airspeed_mps[i,0] == 0:
        v_over_VT = 0
    else:
        v_over_VT = x[1,i]/True_Airspeed_mps[i,0]

    Beta_rad[i,0] = math.asin(v_over_VT)

# Mach number 
Mach = np.zeros((nt_s, 1))
for i, element in enumerate(t_s):
    Mach[i,0] = True_Airspeed_mps[i,0]/Cs_mps[i,0]

print(f"The numerical terminal velocity is {x[0, -1]:.2f} m/s.")

# ===============================
# Part 3: Plot data 
# ===============================

test_case = 3   # Escolha entre 1 e 5
SAVE_SPEED    = True
SAVE_AERO     = True
SAVE_POSITION = True
SAVE_EULER = True


case_names = {
    1: "NASA Case 1",
    2: "NASA Case 2",
    3: "NASA Case 3",
    4: "NASA Case 4",
    5: "NASA Case 5"
}

case_title = case_names[test_case]

######  Plot 1 -  Translational and rotational speed ######

fig, axes = plt.subplots(2, 4, figsize = (10, 6)) # 2 row, 4 columns
fig.set_facecolor('black')

fig.suptitle(f'{case_title} - Translational and Rotational Speed',
             color='white', fontsize=14)

# Axial velocity u^b_CM/n
axes[0, 0].plot(t_s, x[0,:], color = 'yellow')
axes[0, 0].set_xlabel('Time [s]', color = 'white')
axes[0, 0].set_ylabel('u [m/s]', color = 'white')
axes[0, 0].grid(True)
axes[0, 0].set_facecolor('black')
axes[0, 0].tick_params(colors = 'white')

# y-axis velocity v^b_CM/n
axes[0, 1].plot(t_s, x[1,:], color = 'yellow')
axes[0, 1].set_xlabel('Time [s]', color = 'white')
axes[0, 1].set_ylabel('v [m/s]', color = 'white')
axes[0, 1].grid(True)
axes[0, 1].set_facecolor('black')
axes[0, 1].tick_params(colors = 'white')

# z-axis velocity w^b_CM/n
axes[0, 2].plot(t_s, x[2,:], color = 'yellow')
axes[0, 2].set_xlabel('Time [s]', color = 'white')
axes[0, 2].set_ylabel('w [m/s]', color = 'white')
axes[0, 2].grid(True)
axes[0, 2].set_facecolor('black')
axes[0, 2].tick_params(colors = 'white')

# Roll angle, phi
axes[0, 3].plot(t_s, x[6,:], color = 'yellow')
axes[0, 3].set_xlabel('Time [s]', color = 'white')
axes[0, 3].set_ylabel('phi [rad]', color = 'white')
axes[0, 3].grid(True)
axes[0, 3].set_facecolor('black')
axes[0, 3].tick_params(colors = 'white')

# Roll rate, p^b_b/n
axes[1, 0].plot(t_s, x[3,:], color = 'yellow')
axes[1, 0].set_xlabel('Time [s]', color = 'white')
axes[1, 0].set_ylabel('p [rad/s]', color = 'white')
axes[1, 0].grid(True)
axes[1, 0].set_facecolor('black')
axes[1, 0].tick_params(colors = 'white')

# Pitch rate, q^b_b/n
axes[1, 1].plot(t_s, x[4,:], color = 'yellow')
axes[1, 1].set_xlabel('Time [s]', color = 'white')
axes[1, 1].set_ylabel('q [rad/s]', color = 'white')
axes[1, 1].grid(True)
axes[1, 1].set_facecolor('black')
axes[1, 1].tick_params(colors = 'white')

# Yaw rate, r^b_b/n
axes[1, 2].plot(t_s, x[5,:], color = 'yellow')
axes[1, 2].set_xlabel('Time [s]', color = 'white')
axes[1, 2].set_ylabel('r [rad/s]', color = 'white')
axes[1, 2].grid(True)
axes[1, 2].set_facecolor('black')
axes[1, 2].tick_params(colors = 'white')

# Pitch angle, theta
axes[1, 3].plot(t_s, x[7,:], color = 'yellow')
axes[1, 3].set_xlabel('Time [s]', color = 'white')
axes[1, 3].set_ylabel('theta [rad]', color = 'white')
axes[1, 3].grid(True)
axes[1, 3].set_facecolor('black')
axes[1, 3].tick_params(colors = 'white')

plt.tight_layout()

######  Plot 2 -  alpha, beta and Mach ######

fig_2, axes_2 = plt.subplots(1, 3, figsize = (10, 6)) # 1 row, 3 columns
fig_2.set_facecolor('black')

fig_2.suptitle(f'{case_title} - Relative speed data',
             color='white', fontsize=14)

# Angle of attack (Alpha)
axes_2[0].plot(t_s, Alpha_rad * 180.0 / math.pi, color = 'purple')
axes_2[0].set_xlabel('Time [s]', color = 'white')
axes_2[0].set_ylabel('Angle of Attack [deg]', color = 'white')
axes_2[0].grid(True)
axes_2[0].set_facecolor('black')
axes_2[0].tick_params(colors = 'white')

# Angle of side slip (Alpha)
axes_2[1].plot(t_s, Beta_rad * 180.0 / math.pi, color = 'purple')
axes_2[1].set_xlabel('Time [s]', color = 'white')
axes_2[1].set_ylabel('Angle of Side Slip [deg]', color = 'white')
axes_2[1].grid(True)
axes_2[1].set_facecolor('black')
axes_2[1].tick_params(colors = 'white')

# Mach number
axes_2[2].plot(t_s, Mach, color = 'purple')
axes_2[2].set_xlabel('Time [s]', color = 'white')
axes_2[2].set_ylabel('Mach Number', color = 'white')
axes_2[2].grid(True)
axes_2[2].set_facecolor('black')
axes_2[2].tick_params(colors = 'white')

plt.tight_layout()

######  Plot 3 -  Positional data ######

fig_3, axes_3 = plt.subplots(2, 3, figsize = (10, 6)) # 1 row, 3 columns
fig_3.set_facecolor('black')

fig_3.suptitle(f'{case_title} - Inertial Position and Velocity',
             color='white', fontsize=14)


# Position North [m]
axes_3[0, 0].plot(t_s, x[9,:], color = 'green')
axes_3[0, 0].set_xlabel('Time [s]', color = 'white')
axes_3[0, 0].set_ylabel('North Position [m]', color = 'white')
axes_3[0, 0].grid(True)
axes_3[0, 0].set_facecolor('black')
axes_3[0, 0].tick_params(colors = 'white')

# Position East [m]
axes_3[0, 1].plot(t_s, x[10,:], color = 'green')
axes_3[0, 1].set_xlabel('Time [s]', color = 'white')
axes_3[0, 1].set_ylabel('East Position [m]', color = 'white')
axes_3[0, 1].grid(True)
axes_3[0, 1].set_facecolor('black')
axes_3[0, 1].tick_params(colors = 'white')

# Altitude [m]
axes_3[0, 2].plot(t_s, -x[11,:], color = 'green')
axes_3[0, 2].set_xlabel('Time [s]', color = 'white')
axes_3[0, 2].set_ylabel('Altitude [m]', color = 'white')
axes_3[0, 2].grid(True)
axes_3[0, 2].set_facecolor('black')
axes_3[0, 2].tick_params(colors = 'white')

#  u velocity NED
axes_3[1, 0].plot(t_s, u_ned_mps,  color = 'green')
axes_3[1, 0].set_xlabel('Time [s]', color = 'white')
axes_3[1, 0].set_ylabel('u Velocity NED [ft/s]', color = 'white')
axes_3[1, 0].grid(True)
axes_3[1, 0].set_facecolor('black')
axes_3[1, 0].tick_params(colors = 'white')

#  v velocity NED
axes_3[1, 1].plot(t_s, v_ned_mps, color = 'green')
axes_3[1, 1].set_xlabel('Time [s]', color = 'white')
axes_3[1, 1].set_ylabel('v Velocity NED [ft/s]', color = 'white')
axes_3[1, 1].grid(True)
axes_3[1, 1].set_facecolor('black')
axes_3[1, 1].tick_params(colors = 'white')

#  w velocity NED
axes_3[1, 2].plot(t_s, w_ned_mps, color = 'green')
axes_3[1, 2].set_xlabel('Time [s]', color = 'white')
axes_3[1, 2].set_ylabel('w Velocity NED [ft/s]', color = 'white')
axes_3[1, 2].grid(True)
axes_3[1, 2].set_facecolor('black')
axes_3[1, 2].tick_params(colors = 'white')

plt.tight_layout()


######  Plot 4 -  Euler Angles ######

fig_4, axes_4 = plt.subplots(1, 3, figsize = (10, 6)) # 1 row, 3 columns
fig_4.set_facecolor('black')

fig_4.suptitle(f'{case_title} - Euler Angles (Attitude)',
             color='white', fontsize=14)

# Roll angle
axes_4[0].plot(t_s, (np.rad2deg(x[6,:])+180) % 360 - 180, color = 'purple')
axes_4[0].set_xlabel('Time [s]', color = 'white')
axes_4[0].set_ylabel('Roll Angle [deg]', color = 'white')
axes_4[0].grid(True)
axes_4[0].set_facecolor('black')
axes_4[0].tick_params(colors = 'white')

# Pitch angle
axes_4[1].plot(t_s, (np.rad2deg(x[7,:])+180) % 360 - 180, color = 'purple')
axes_4[1].set_xlabel('Time [s]', color = 'white')
axes_4[1].set_ylabel('Pitch Angle [deg]', color = 'white')
axes_4[1].grid(True)
axes_4[1].set_facecolor('black')
axes_4[1].tick_params(colors = 'white')

# Yaw angle
axes_4[2].plot(t_s, (np.rad2deg(x[8,:])+180) % 360 - 180, color = 'purple')
axes_4[2].set_xlabel('Time [s]', color = 'white')
axes_4[2].set_ylabel('Yaw Angle [deg]', color = 'white')
axes_4[2].grid(True)
axes_4[2].set_facecolor('black')
axes_4[2].tick_params(colors = 'white')

plt.tight_layout()
plt.show()

# Saving plots


if SAVE_SPEED:
    fig.savefig(
        f'saved_figures/{case_title}_Speed.png',
        dpi=300,
        bbox_inches='tight'
    )

if SAVE_AERO:
    fig_2.savefig(
        f'saved_figures/{case_title}_Aero.png',
        dpi=300,
        bbox_inches='tight'
    )

if SAVE_POSITION:
    fig_3.savefig(
        f'saved_figures/{case_title}_Position.png',
        dpi=300,
        bbox_inches='tight'
    )

if SAVE_EULER:
    fig_4.savefig(
        f'saved_figures/{case_title}_Euler.png',
        dpi=300,
        bbox_inches='tight'
    )