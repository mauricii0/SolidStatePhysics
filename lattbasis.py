import numpy as np

def degrees_to_radians(alpha, beta, gamma):
    return np.radians(alpha), np.radians(beta), np.radians(gamma)

def compute_triclinic_vectors(a, b, c, alpha, beta, gamma):
    
    alpha_rad, beta_rad, gamma_rad = degrees_to_radians(alpha, beta, gamma)

    v_x = c * np.cos(beta_rad)
    v_y = c * (np.cos(alpha_rad) - np.cos(beta_rad) * np.cos(gamma_rad)) / np.sin(gamma_rad)
    v_z = np.sqrt(c**2 - v_x**2 - v_y**2)

    return np.array([
        [a, 0, 0],
        [b * np.cos(gamma_rad), b * np.sin(gamma_rad), 0],
        [v_x, v_y, v_z]
    ])

def get_bravais_lattices(a=1.0, b=None, c=None, alpha=90, beta=90, gamma=90):

    b = b if b else a
    c = c if c else a

    lattices = {}


    sqrt3 = np.sqrt(3)
    cos_beta = np.cos(np.radians(beta))
    sin_beta = np.sin(np.radians(beta))

    # Celdas ortogonales
    lattices["cubic_simple"] = np.array([[a, 0, 0], [0, a, 0], [0, 0, a]])
    lattices["cubic_bcc"] = np.array([[ a/2,  a/2, -a/2], [-a/2,  a/2,  a/2], [ a/2, -a/2,  a/2]])
    lattices["cubic_fcc"] = np.array([[0, a/2, a/2], [a/2, 0, a/2], [a/2, a/2, 0]])

    lattices["tetragonal_simple"] = np.array([[a, 0, 0], [0, a, 0], [0, 0, c]])
    lattices["tetragonal_bct"] = np.array([[ a/2,  a/2, c/2], [-a/2,  a/2, c/2], [ a/2, -a/2, c/2]])

    lattices["orthorhombic_simple"] = np.array([[a, 0, 0], [0, b, 0], [0, 0, c]])
    lattices["orthorhombic_base_centered"] = np.array([[a/2, b/2, 0], [-a/2, b/2, 0], [0, 0, c]])
    lattices["orthorhombic_body_centered"] = np.array([[ a/2,  b/2,  c/2], [-a/2,  b/2,  c/2], [ a/2, -b/2,  c/2]])
    lattices["orthorhombic_face_centered"] = np.array([[0, b/2, c/2], [a/2, 0, c/2], [a/2, b/2, 0]])

    # Hexagonal
    lattices["hexagonal"] = np.array([
        [ a * sqrt3/2,  a / 2, 0],
        [-a * sqrt3/2,  a / 2, 0],
        [0, 0, c]])

    # Trigonal 
    alpha_rhombo = np.radians(alpha)
    lattices["rhombohedral"] = np.array([
        [a, 0, 0],
        [a * np.cos(alpha_rhombo), a * np.sin(alpha_rhombo), 0],
        [a * np.cos(alpha_rhombo), a * np.sin(alpha_rhombo) * 0.5, a * np.sqrt(1 - np.cos(alpha_rhombo)**2)]
    ])

    # Monoclínica
    alpha_rad, beta_rad, gamma_rad = degrees_to_radians(alpha, beta, gamma)
    lattices["monoclinic_simple"] = np.array([
        [a, 0, 0],
        [0, b, 0],
        [c * np.cos(beta_rad), 0, c * np.sin(beta_rad)]
    ])
    lattices["monoclinic_base_centered"] = np.array([
        [a/2, -b/2, 0],
        [a/2,  b/2, 0],
        [c * np.cos(beta_rad), 0, c * np.sin(beta_rad)]
    ])

    # Triclínica (general)
    lattices["triclinic"] = compute_triclinic_vectors(a, b, c, alpha, beta, gamma)

    return lattices
