import Gavl.Gavl as gv
from src.fem_solver import analyze_truss
from src.truss_model import is_connected
from src.config import *

def run_ga(nodes, all_links, area):

    history = []

    def fitness(chrom):
        links = [all_links[i] for i in chrom]

        if not is_connected(len(nodes), links):
            return 1e12

        try:
            U, F = analyze_truss(
                nodes, links,
                [area]*len(links),
                FIXED_DOF,
                2*FORCE_NODE+1,
                FORCE_VALUE
            )
        except:
            return 1e12

        weight = sum(
            np.linalg.norm(nodes[i]-nodes[j]) * area * RHO
            for i, j in links
        )

        penalty = abs(U[2*FORCE_NODE+1]) > DISP_LIMIT
        cost = weight + (1e9 * penalty)

        history.append(cost)
        return cost

    ga = gv.Gavl()

    ga.set_hyperparameter('size_population', 50)
    ga.set_hyperparameter('mutation_rate', 0.3)
    ga.set_hyperparameter('elitism_rate', 0.2)
    ga.set_hyperparameter('possible_genes', list(range(len(all_links))))
    ga.set_hyperparameter('fitness', fitness)
    ga.set_hyperparameter('minimize', 1)
    ga.set_hyperparameter('termination_criteria', {'max_num_generation_reached': 80})

    best = ga.optimize()

    best_links = [all_links[i] for i in best.chromosome]

    return best_links, history