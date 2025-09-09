import torch
import matplotlib.pyplot as plt


X = 0
Y = 1


class VerletParticle():

    acceleration: torch.Tensor = torch.Tensor([0, -9.8])

    def __init__(self, position: torch.Tensor):
        self.position = position
        self.old_position = position 


    def update(self, dt):
        temp_position = self.position

        self.position = (self.position*2) - self.old_position + (self.acceleration * dt**2)

        self.old_position = temp_position

    def constrain(self):
        velocity = self.position - self.old_position


        if self.position[X] < 0 or self.position[X] > 400:
            if self.position[X] < 0:
                self.position[X] = 0
            elif self.position[X] > 400:
                self.position[X] = 400
            self.old_position[X] = self.position[X] + velocity[X]

        elif self.position[Y] < 0 or self.position[Y] > 400:
            if self.position[Y] < 0:
                self.position[Y] = 0
            elif self.position[Y] > 400:
                self.position[Y] = 400
            self.old_position[Y] = self.position[Y] + velocity[Y]


class Simulation():

    STEPTIME = 1e-3

    def __init__(self, particle: VerletParticle):
        self.particle = particle
        self.position_record = []
        self.time_record = []
        self.current_time = 0

    def step(self):
        

        self.particle.update(self.STEPTIME)
        self.particle.constrain()

        self.current_time += self.STEPTIME
        self.time_record.append(self.current_time)
        self.position_record.append(self.particle.position[Y])

        print(self.particle.position)


p = VerletParticle(torch.Tensor([5, 10]))

s = Simulation(p)

for _ in range(10000):
    s.step()

fig, ax = plt.subplots()

ax.plot(s.time_record, s.position_record)
plt.show()

