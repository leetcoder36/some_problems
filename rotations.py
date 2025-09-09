import matplotlib.pyplot as plt
import matplotlib.animation as animation
import torch
from math import cos, sin, pi



angle = pi/120
rotation_matrix = torch.column_stack([torch.Tensor([cos(angle), -sin(angle)]), torch.Tensor([sin(angle), cos(angle)])])
points = torch.column_stack([torch.Tensor([1,0]), torch.Tensor([2,0])])


fig, ax = plt.subplots()
scat = ax.scatter(x=points[0], y=points[1])
ax.set_xlim(left=-5, right=5)
ax.set_ylim(bottom=-5, top=5)


def update(frame):
    global points

    if frame % 100 <= 50:
        translation = torch.Tensor([[-0.01, 0],[-0.01, 0]]).t()
    else:
        translation = torch.Tensor([[0.01, 0], [0.01, 0]]).t()

    points = torch.matmul(rotation_matrix, points) + translation
    print(points)
    scat.set_offsets(points.t())

    


ani = animation.FuncAnimation(fig=fig, func=update, interval=0)
plt.show()
