import math
import matplotlib.pyplot as plt
import numpy as np

# variables
I = np.array([0.01,0.02,0.03]) #moment of inertia

t = 0.00 #current time
dt = 0.01 #delta time in seconds
runtime = 15 #seconds

theta = 0.0 #rads
target_theta = math.pi

omega_x = .05
omega_y = 5.0
omega_z = 0
omega = np.array([omega_x,omega_y,omega_z]) #rads/sec

alpha_x = 0
alpha_y = 0
alpha_z = 0
alpha = np.array([alpha_x,alpha_y,alpha_z])

torque = np.array([0.0,0.0,0.0])
max_torque = .01 #N*m

Kp = .08
Kd = .07

# lists
time_history = []
theta_history = []
omega_history = []


while t <= runtime:
    # error = target_theta - theta

    # torque = (error * Kp) - (omega * Kd)
    # torque = np.clip(torque, -max_torque, max_torque)

    alpha = (torque - np.cross(omega, (I*omega)))/I

    omega = omega + (alpha)*dt
    theta = theta + (omega)*dt

    time_history.append(t)
    theta_history.append(theta)
    omega_history.append(omega)
    t = t + dt

omega_history = np.array(omega_history)
plt.plot(time_history, omega_history[:, 0], label="omega_x")
plt.plot(time_history, omega_history[:, 1], label="omega_y")
plt.plot(time_history, omega_history[:, 2], label="omega_z")
# plt.axhline(y=target_theta, color='r', linestyle='--', label='Target theta')
plt.xlabel("Time (s)")

plt.ylabel("Angular Velocity (rad/s)")

plt.title("Torque Free Tumble (Tennis Racket Theorem)")
plt.legend()
plt.grid()
plt.show()