import matplotlib.pyplot as plt

position = 10 # ball is located 10m above the ground
velocity = 0 # ball is at zero velocity at start
accelaration = -9.81 # accelaration due to gravity
time = 0 # time = 0 at start of the simulation
dt = 0.01 # simulation progresses by 0.01 seconds during every iteration

t_array = [] # List to capture time steps
x_array = [] # List to capture positions

simulation_duration = 20 # 20 seconds

for i in range(int(simulation_duration/dt)):
    velocity = velocity + accelaration*dt/2
    position = position + velocity*dt
    velocity = velocity + accelaration*dt/2
    time = time + dt
    if position < 0:
        velocity = -velocity
    t_array.append(time)
    x_array.append(position)

plt.plot(t_array, x_array)
plt.show()