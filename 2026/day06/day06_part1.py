import sys
import networkx as nx
import matplotlib.pyplot as plt

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    g = nx.Graph()

    for line in data.split('\n'):
        node, neighbors = line.split('-')
        node = int(node)
        neighbors = [int(n) for n in neighbors.split(',')]

        g.add_node(node)
        for n in neighbors:
            g.add_edge(node, n)

    # Is it cheating ? noooooooo >.<
    print(nx.center(g)[0])

if __name__ == '__main__':
    main()