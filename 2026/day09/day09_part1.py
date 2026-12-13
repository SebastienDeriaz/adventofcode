import sys
import numpy as np
from itertools import product
from enum import StrEnum

class Symbol(StrEnum):
    BROKEN = '.'
    BLOCKED = '#'
    VERTICAL = '|'
    HORIZONTAL = '-'
    BOTTOM_RIGHT = 'F'
    BOTTOM_LEFT = '7'
    TOP_RIGHT = 'L'
    TOP_LEFT = 'J'

CONNECTIONS = {
    Symbol.BOTTOM_RIGHT : set([(1,0), (0,1)]),
    Symbol.BOTTOM_LEFT : set([(1,0), (0,-1)]),
    Symbol.TOP_RIGHT : set([(-1,0), (0,1)]),
    Symbol.TOP_LEFT : set([(-1,0), (0,-1)]),
    Symbol.VERTICAL : set([(-1,0), (1,0)]),
    Symbol.HORIZONTAL : set([(0,1), (0,-1)]),
    Symbol.BROKEN : set([(0,1), (0,-1),(1,0),(-1,0)])
}

PRINT_TIME = {
    Symbol.VERTICAL : 2,
    Symbol.HORIZONTAL : 3,
    Symbol.BOTTOM_RIGHT : 5,
    Symbol.BOTTOM_LEFT : 7,
    Symbol.TOP_RIGHT : 11,
    Symbol.TOP_LEFT : 13
}

def parse(data : str) -> np.ndarray:
    return np.array([list(line) for line in data.split('\n')])

def repair(m : np.ndarray) -> np.ndarray:
    
    ra = np.arange(m.shape[0])
    ca = np.arange(m.shape[1])
    while True:
        m_before = m.copy()
        for i, (r,c) in enumerate(product(ra,ca)):
            if m[r,c] != Symbol.BROKEN:
                continue
            #print(f"Position [{r},{c}]")
                
            top = (-1,0)
            bottom = (1,0)
            left = (0,-1)
            right = (0,+1)

            free_positions = set()
            forced_positions = set()
            for neighbor in [top, bottom, left, right]:
                rn = r + neighbor[0]
                cn = c + neighbor[1]

                if not (0 <= rn < m.shape[0]):
                    continue
                if not (0 <= cn < m.shape[1]):
                    continue
                p = m[rn, cn]

                for (rc, cc) in CONNECTIONS.get(p, []):
                    if r + neighbor[0] + rc == r and c + neighbor[1] + cc == c:
                        if p == Symbol.BROKEN:
                            free_positions.add((neighbor[0],neighbor[1]))
                        else:
                            forced_positions.add((neighbor[0],neighbor[1]))
                        #print(f'  {neighbor[0]:+d},{neighbor[1]:+d}')

            for symbol, connections in CONNECTIONS.items():
                if symbol == Symbol.BROKEN:
                    continue
                if connections == forced_positions or connections == free_positions | forced_positions:
                    #print(f' -> {symbol}')
                    m[r,c] = symbol
                    break
            

        if np.array_equal(m_before, m):
            break

def print_time(m : np.ndarray):
    total = 0
    for r in range(m.shape[0]):
        for c in range(m.shape[1]):
            p = m[r, c]
            cell_time = (r + 1) + 1000 * c

            total += PRINT_TIME.get(p, 0) * cell_time
            
    return total

def print_matrix(m : np.ndarray):
    for line in m:
        print("".join(line))

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    m = parse(data)

    repair(m)
    #print_matrix(m)


    print(print_time(m))

    
if __name__ == '__main__':
    main()