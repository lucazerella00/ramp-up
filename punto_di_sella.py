import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y)
Z = X**2 - Y**2

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(projection="3d")
ax.plot_surface(X, Y, Z, cmap="coolwarm", alpha=0.85)
ax.scatter([0], [0], [0], color="black", s=60, label="punto di sella (0,0,0)")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
ax.set_title("Punto di sella: z = x² − y²")
ax.legend()
DESKTOP = "/mnt/c/Users/VENNARI1/OneDrive - Poste Italiane S.p.A/Desktop"
plt.savefig(f"{DESKTOP}/punto_di_sella.png", dpi=120)
print("Salvato in", DESKTOP)
