from math import sin, cos, pi
import matplotlib.pyplot as plt


STEPTIME = 1e-3

angle = pi/4
exit_velocity = 100
velocity = [cos(angle)*exit_velocity, sin(angle)*exit_velocity]
g = [0, -9.8]
position = [0,0]
time = 0

times = []
vertical_positions = []

while position[1] >= 0:
    time += STEPTIME
    velocity[0], velocity[1] = velocity[0] + (g[0] * STEPTIME), velocity[1] + (g[1] * STEPTIME)
    position[0], position[1] = position[0] + velocity[0]*STEPTIME, position[1]+velocity[1]*STEPTIME

    vertical_positions.append(position[1])
    times.append(time)


fig, ax = plt.subplots()
ax.plot(times, vertical_positions)
plt.show()