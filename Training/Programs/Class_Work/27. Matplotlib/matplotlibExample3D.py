import numpy as np
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(15, 10))
axis = fig.add_subplot(1,1,1, projection='3d')

x1 = np.random.randint(1,100,size=6)
y1 = np.random.randint(1,100,size=6)
z1 = np.random.randint(1,100,size=6)

x2 = np.random.randint(1,100,size=6)
y2 = np.random.randint(1,100,size=6)
z2 = np.random.randint(1,100,size=6)

axis.scatter(x1,y1,z1, linewidth=10, color="red", marker="^")
axis.scatter(x2,y2,z2, linewidth=10, color="blue", marker="*")
axis.set_xlabel("X label", fontsize=15)
axis.set_ylabel("Y label", fontsize=15)
axis.set_zlabel("Z label", fontsize=15)

plt.title("First 3D Data Visualization", fontsize=22)
plt.legend()
plt.show()