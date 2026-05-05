import numpy as np
from src.config import E, YIELD_STRESS

def analyze_truss(nodes, links, areas, fixed_dof, force_dof, force_value):
    n_nodes = len(nodes)
    dof = 2 * n_nodes

    K = np.zeros((dof, dof))
    F = np.zeros(dof)

    F[force_dof] = force_value

    for idx, (i, j) in enumerate(links):
        xi, yi = nodes[i]
        xj, yj = nodes[j]

        L = np.hypot(xj - xi, yj - yi)
        c = (xj - xi) / L
        s = (yj - yi) / L

        A = areas[idx]

        k = (E * A / L) * np.array([
            [ c*c,  c*s, -c*c, -c*s],
            [ c*s,  s*s, -c*s, -s*s],
            [-c*c, -c*s,  c*c,  c*s],
            [-c*s, -s*s,  c*s,  s*s]
        ])

        idxs = [2*i, 2*i+1, 2*j, 2*j+1]

        for a in range(4):
            for b in range(4):
                K[idxs[a], idxs[b]] += k[a, b]

    free = np.setdiff1d(np.arange(dof), fixed_dof)

    Kff = K[np.ix_(free, free)]
    Uf = np.linalg.solve(Kff, F[free])

    U = np.zeros(dof)
    U[free] = Uf

    forces = []

    for idx, (i, j) in enumerate(links):
        xi, yi = nodes[i]
        xj, yj = nodes[j]

        L = np.hypot(xj - xi, yj - yi)
        c = (xj - xi) / L
        s = (yj - yi) / L

        u = np.array([U[2*i], U[2*i+1], U[2*j], U[2*j+1]])

        N = (E * areas[idx] / L) * np.dot([-c, -s, c, s], u)
        forces.append(N)

    return U, np.array(forces)