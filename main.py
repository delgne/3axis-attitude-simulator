import matplotlib.pyplot as plt

# variables
I = 0.01 #moment of inertia
t = 0.00 #current time
dt = 0.01 #delta time in seconds
runtime = 10 #seconds
theta = 0.0 #rads
angular_velocity = 0.0 #rads/sec
angular_acceleration = 0.0
torque = .005 #Newton meters

#lists
time_history = []
theta_history = []
omega_history = []

while t <= runtime:
    if t < 5:
        torque = .005
    else: 
        torque = 0

    angular_acceleration = torque/I
    angular_velocity = angular_velocity + (angular_acceleration)*dt
    theta = theta + (angular_velocity)*dt
    time_history.append(t)
    theta_history.append(theta)
    omega_history.append(angular_velocity)
    t = t + dt

plt.plot(time_history, theta_history)
plt.xlabel("Time (s)")

plt.ylabel("Theta (rads)")

plt.title("Time vs Theta after applied torque")
plt.grid(True)
plt.show()