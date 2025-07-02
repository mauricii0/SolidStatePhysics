from lattbasis import get_bravais_lattices 
from lattice import plot_lattice, generate_lattice_points

lattices = get_bravais_lattices()
lattice_name = "cubic_bcc"  
basis = lattices[lattice_name]

print(f"Vectores primitivos de {lattice_name}:\n{basis}")

n = 2
points = generate_lattice_points(basis, n)
plot_lattice(points)
