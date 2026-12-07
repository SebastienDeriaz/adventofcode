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

    fixed_nodes : dict[int, tuple[int, int]] = {}
    if file == "example.txt":
        fixed_nodes = {
            1 : (11,20),
            2 : (10,22),
            3 : (12,20)
        }
    elif file == "input.txt":
        fixed_nodes = {
            1 : (47,30),
            2 : (29,59),
            3 : (56,35)
        }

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
    
    # Define the origin
    corners = [node for node in g.nodes if len(list(g.neighbors(node))) == 2]
    origin = corners[0]
    print(f'Origin : {origin}')
    g.nodes[origin]["pos"] = (0,0)

    # Set the other corners
    corners_paths = [(node, nx.dijkstra_path(g, origin, node)) for node in corners]
    corners_paths.sort(key=lambda node : len(node[1]))

    W = len(corners_paths[1][1])-1

    start = origin
    end = corners_paths[1][0]

    h = 0
    while True:
        start_pos = (0, h)
        end_pos = (W, h)

        g.nodes[start]["pos"] = start_pos
        g.nodes[end]["pos"] = end_pos

        v = np.array((end_pos[0] - start_pos[0], end_pos[1] - start_pos[1]))
        vu = np.sign(v)
        path = nx.dijkstra_path(g, start, end)

        for i, node in enumerate(path[1:-1]):
            p = start_pos + i * vu
            g.nodes[node]["pos"] = (i+1, h)


        try:
            start = [n for n in g.neighbors(start) if g.nodes[n]["pos"][0] is None][0]
            end = [n for n in g.neighbors(end) if g.nodes[n]["pos"][0] is None][0]
        except IndexError:
            break
        
        h += 1

    fn1 = list(fixed_nodes)[0]
    fn2 = list(fixed_nodes)[1]
    fn3 = list(fixed_nodes)[2]

    x1 = g.nodes[fn1]["pos"][0]
    y1 = g.nodes[fn1]["pos"][1]
    x2 = g.nodes[fn2]["pos"][0]
    y2 = g.nodes[fn2]["pos"][1]
    x3 = g.nodes[fn3]["pos"][0]
    y3 = g.nodes[fn3]["pos"][1]

    x1p = fixed_nodes[fn1][0]
    y1p = fixed_nodes[fn1][1]
    x2p = fixed_nodes[fn2][0]
    y2p = fixed_nodes[fn2][1]
    x3p = fixed_nodes[fn3][0]
    y3p = fixed_nodes[fn3][1]

    X = np.block([
        [x1, x2, x3],
        [y1, y2, y3],
        [1, 1, 1]
    ])

    Xp = np.block([
        [x1p, x2p, x3p],
        [y1p, y2p, y3p]
    ])

    Mo = Xp @ np.linalg.inv(X)

    M = Mo[:, :2]
    o = Mo[:, 2]

    for n in g.nodes:
        g.nodes[n]["pos"] = M @ np.array(g.nodes[n]["pos"]) + o

    # # Set values inbetween
    # for node, data in g.nodes(data=True):
    #     print(f'{node} : {data}')
    
    # Fix corners
    # nx.draw(g, pos={node : data["pos"] for node, data in g.nodes(data=True)}, with_labels=True)
    # plt.show()

    print(g.nodes[2026]["pos"])

if __name__ == '__main__':
    main()