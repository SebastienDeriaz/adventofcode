import sys
import networkx as nx
import matplotlib.pyplot as plt
from itertools import combinations
import numpy as np

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    g = nx.Graph()

    # fixed_nodes : dict[int, tuple[int, int]] = {}
    # if file == "example.txt":
    #     fixed_nodes = {
    #         1 : (11,20),
    #         2 : (10,22),
    #         3 : (12,20)
    #     }
    # elif file == "input.txt":
    #     fixed_nodes = {
    #         1 : (47,30),
    #         2 : (29,59),
    #         3 : (56,35)
    #     }

    for line in data.split('\n'):
        node, neighbors = line.split('-')
        node = int(node)
        neighbors = [int(n) for n in neighbors.split(',')]


        for n in [node, *neighbors]:
            if n not in g:
                g.add_node(
                    n,
                    pos=(None, None)
                )

        for n in neighbors:
            g.add_edge(node, n)

    # fixed_nodes = [node for node, data in g.nodes(data=True) if data["placed"] == True] 
    # free_nodes = [node for node, data in g.nodes(data=True) if data["placed"] == False]
    
    # for n1, n2 in combinations(fixed_nodes, 2):
    #     print(nx.dijkstra_path(g, n1, n2))

    
    # Define the origin
    corners = [node for node in g.nodes if len(list(g.neighbors(node))) == 2]
    origin = corners[0]
    print(f'Origin : {origin}')
    g.nodes[origin]["pos"] = (0,0)

    # Set the other corners
    corners_paths = [(node, nx.dijkstra_path(g, origin, node)) for node in corners]
    corners_paths.sort(key=lambda node : len(node[1]))

    W = len(corners_paths[1][1])-1
    H = len(corners_paths[2][1])-1
    # (W,0)
    g.nodes[corners_paths[1][0]]["pos"] = (W,0)
    #for i, node in enumerate(corners_paths[1][1][1:]):
    #     g.nodes[node]["pos"] = (i+1, 0)
    # # (0,H)
    g.nodes[corners_paths[2][0]]["pos"] = (0,H)
    # for i, node in enumerate(corners_paths[2][1][1:]):
    #     g.nodes[node]["pos"] = (0,i+1)
    # (W,H)
    g.nodes[corners_paths[3][0]]["pos"] = (W, H)

    corner_pairs = [
        (origin, corners_paths[1][0]),
        (corners_paths[1][0], corners_paths[3][0]),
        (corners_paths[3][0], corners_paths[2][0]),
        (corners_paths[2][0], origin)
    ]

    for c1, c2 in corner_pairs:
        start = g.nodes[c1]["pos"]
        end = g.nodes[c2]["pos"]
        v = np.array((end[0] - start[0], end[1] - start[1]))
        vu = np.sign(v)
        path = nx.dijkstra_path(g, c1, c2)

        for i, node in enumerate(path[1:-1]):
            p = start + i * vu
            g.nodes[node]["pos"] = (int(p[0]), int(p[1]))

    # Loop over all cells to define their positions


    # Set values inbetween
    for node, data in g.nodes(data=True):
        print(f'{node} : {data}')
    
    # Fix corners
    nx.draw(g, with_labels=True)
    plt.show()




if __name__ == '__main__':
    main()