from src.truss_model import load_nodes, generate_links
from src.genetic_algorithm import run_ga
from src.particle_swarm import run_pso
from src.config import *

nodes = load_nodes("data/nodes_coordinates.csv")
all_links = generate_links(nodes)

area = 1e-3

best_links, history = run_ga(nodes, all_links, area)

print("GA optimization done")

best_diameters = run_pso(nodes, best_links)

print("PSO optimization done")