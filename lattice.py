import numpy as np
import matplotlib.pyplot as plt
from typing import Optional

def define_bravais_lattice(
    a1: Optional[np.ndarray] = None, 
    a2: Optional[np.ndarray] = None, 
    a3: Optional[np.ndarray] = None
) -> np.ndarray:

    if a1 is None or a2 is None or a3 is None:
        a = 1.0
        a1 = np.array([a, 0, 0])
        a2 = np.array([0, a, 0])
        a3 = np.array([0, 0, a])
    return np.array([a1, a2, a3])


def generate_lattice_points(basis: np.ndarray, n: int) -> set[tuple[float, float, float]]:

    coeffs = np.arange(-n, n + 1)
    mesh = np.array(np.meshgrid(coeffs, coeffs, coeffs)).T.reshape(-1, 3)
    #print("Malla de coeficientes generada:", mesh)
    points = mesh @ basis  
    return {tuple(point) for point in points}


def plot_lattice(points: set[tuple[float, float, float]]) -> None:

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')
    xs, ys, zs = zip(*points)
    ax.scatter(xs, ys, zs, c='b', marker='o', s=20)

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Red de Bravais')
    ax.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    from Basis import get_bravais_lattices  

    lattice_name = "cubic_fcc"  
    lattices = get_bravais_lattices(a=1.0, b=1.0, c=1.0)  
    
    basis = lattices[lattice_name]
    print(f"Vectores primitivos de {lattice_name}:")
    print(basis)

    n = 2  
    lattice_points = generate_lattice_points(basis, n)
    plot_lattice(lattice_points)