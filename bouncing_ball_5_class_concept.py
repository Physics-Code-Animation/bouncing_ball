import matplotlib.pyplot as plt

class Ground():
    def __init__(self):
          self.ground = 0


class ball():
    def __init__(self,position = 10, velocity = 0, accelaration = -9.81, coeff_restitution = 0.9, dt = 0.01):
        self.accelaration = accelaration
        self.velocity = velocity
        self.position = position
        self.coeff_restitution = coeff_restitution
        self.dt = dt

    def move(self, ground):
        self.velocity = self.velocity + self.accelaration*self.dt/2
        self.position = self.position + self.velocity*self.dt
        self.velocity = self.velocity + self.accelaration*self.dt/2
        if self.position < ground.ground:
            self.position = ground.ground
            self.velocity = -self.velocity*self.coeff_restitution





class data_acquisition():
    def __init__(self):
        self.time_list = []
        self.position_list = []
        self.velocity_list = []

    def update_lists(self,ball,time):
        self.time_list.append(time)
        self.position_list.append(ball.position)
        self.velocity_list.append(ball.velocity)

    
    def make_plots(self):
        plt.plot(self.time_list, self.position_list)
        plt.show()
             
##-------------- Main Script --------------
b = ball()
daq = data_acquisition()
grnd = Ground()

time = 0
for i in range(10000):
    b.move(grnd)
    daq.update_lists(b, time)
    time += b.dt

daq.make_plots()



