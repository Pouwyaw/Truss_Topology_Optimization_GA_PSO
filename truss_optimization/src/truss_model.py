import numpy as np
from scipy.spatial import Delaunay

def load_nodes(path):
    import pandas as pd
    df = pd.read_csv(path)
    return df[['x', 'y']].values


def generate_links(nodes):
    tri = Delaunay(nodes)
    edges = set()

    for simplex in tri.simplices:
        for k in range(3):
            i, j = simplex[k], simplex[(k+1) % 3]
            edges.add(tuple(sorted((i, j))))

    return list(edges)


def is_connected(n_nodes, links):
    adj = {i: set() for i in range(n_nodes)}

    for i, j in links:
        adj[i].add(j)
        adj[j].add(i)

    visited = set()
    stack = [0]

    while stack:
        u = stack.pop()
        if u not in visited:
            visited.add(u)
            stack.extend(adj[u] - visited)

    return len(visited) == n_nodes