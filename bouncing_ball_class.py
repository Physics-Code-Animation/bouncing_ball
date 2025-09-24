import matplotlib.pyplot as plt

class world():
    def __init__(self):
        self.ground = 0
        self.accelaration_gravity = -9.81

class ball():
    def __init__(self, x_0, g = -9.81, e = 0.9, dt = 0.01):
        self.position = x_0
        self.velocity = 0
        self.accelaration = g
        self.dt = dt

        self.coeff_restitution = e


    
    def move(self):
        self.velocity = self.velocity + self.accelaration*self.dt/2
        self.position = self.position + self.velocity*self.dt
        self.velocity = self.velocity + self.accelaration*self.dt/2

    def bounce(self, ground):
        self.position = ground
        self.velocity = -self.coeff_restitution*self.velocity



class observer():
    def __init__(self):
        self.g = 9.81
        self.time_array = []
        self.pos_array = []
        self.collisions_array = []
        self.vel_array = []

    def post_process_results(self):
        mass = 1
        self.potential_energy = []
        self.kinetic_energy = []
        self.total_energy = []
        for i, t in enumerate(self.time_array):
            PE = mass*self.g*self.pos_array[i]
            KE = 0.5*mass*self.vel_array[i]**2
            TE = PE + KE
            self.potential_energy.append(PE)
            self.kinetic_energy.append(KE)
            self.total_energy.append(TE)


if __name__ == "__main__":
    sim_duration  = 20 #20 seconds
    dt = 0.01
    iterations = int(sim_duration/dt)
    time = 0

    a_ball = ball(10)
    a_world = world()
    an_observer = observer()

    for i in range(iterations):
        a_ball.move()
        if a_ball.position < a_world.ground:
            a_ball.bounce(a_world.ground)
            an_observer.collisions_array.append((i*dt, a_ball.position))

        an_observer.pos_array.append(a_ball.position)
        an_observer.vel_array.append(a_ball.velocity)
        time = time + dt
        an_observer.time_array.append(time)
        

    an_observer.post_process_results()
    
    plt.plot(an_observer.time_array, an_observer.pos_array)
    plt.plot(an_observer.time_array, an_observer.vel_array)
    plt.show()

    plt.plot(an_observer.time_array, an_observer.potential_energy)
    plt.plot(an_observer.time_array, an_observer.kinetic_energy)
    plt.plot(an_observer.time_array, an_observer.total_energy)
    plt.show()