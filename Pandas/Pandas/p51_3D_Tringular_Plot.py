# 3d Tringular Plot
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5, 6]
y = [1, 4, 2, 5, 3, 6]
z = [5, 10, 7, 15, 9, 18]

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.plot_trisurf(x, y, z)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title("Triangular Surface Plot")

plt.show()




