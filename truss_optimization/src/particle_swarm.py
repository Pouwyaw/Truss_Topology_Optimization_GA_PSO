import numpy as np
from pyswarms.single.global_best import GlobalBestPSO
from src.fem_solver import analyze_truss
from src.config import *

def run_pso(nodes, links):

    def objective(X):
        costs = []

        for diameters in X:
            A = np.pi * diameters**2 / 4

            try:
                U, F = analyze_truss(
                    nodes, links,
                    A,
                    FIXED_DOF,
                    2*FORCE_NODE+1,
                    FORCE_VALUE
                )
            except:
                costs.append(1e12)
                continue

            weight = sum(
                RHO * A[i] * np.linalg.norm(nodes[i]-nodes[j])
                for i, (i, j) in enumerate(links)
            )

            costs.append(weight)

        return np.array(costs)

    dim = len(links)

    optimizer = GlobalBestPSO(
        n_particles=50,
        dimensions=dim,
        options={'c1': 0.9, 'c2': 2.8, 'w': 0.01},
        bounds=(np.ones(dim)*0.01, np.ones(dim)*0.06)
    )

    best_cost, best_pos = optimizer.optimize(objective, iters=200)

    return best_pos