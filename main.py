import math
import matplotlib.pyplot as plt
import numpy as np

# variables
I = 0.01 #moment of inertia
t = 0.00 #current time
dt = 0.01 #delta time in seconds
runtime = 15#seconds
theta = 0.0 #rads
target_theta = math.pi
angular_velocity = 0.0 #rads/sec
angular_acceleration = 0.0
torque = 0
max_torque = .01 #N*m

Kp = .08
Kd = .07

#lists
time_history = []
theta_history = []
omega_history = []

while t <= runtime:
    error = target_theta - theta
    torque = (error * Kp) - (angular_velocity * Kd)
    torque = np.clip(torque, -max_torque, max_torque)
    angular_acceleration = torque/I
    angular_velocity = angular_velocity + (angular_acceleration)*dt
    theta = theta + (angular_velocity)*dt
    time_history.append(t)
    theta_history.append(theta)
    omega_history.append(angular_velocity)
    t = t + dt

plt.plot(time_history, theta_history, label = "Measured theta")
plt.axhline(y=target_theta, color='r', linestyle='--', label='Target theta')
plt.xlabel("Time (s)")

plt.ylabel("Theta (rads)")

plt.title("1D PD Attitude Control")
plt.legend()
plt.grid()
plt.show()