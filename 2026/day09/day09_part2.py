import sys
import numpy as np
from itertools import product
from day09_part1 import CONNECTIONS, Symbol, print_time, print_matrix, parse

top = (-1,0)
bottom = (1,0)
left = (0,-1)
right = (0,+1)

def available_traces(m : np.ndarray, pos : tuple[int, int]) -> list[Symbol]:
    print()
    print_matrix(m)

    print(pos)
    r, c = pos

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
    
    print(free_positions, forced_positions)
    for symbol, connections in CONNECTIONS.items():
        if len(forced_positions) == 2:
            for c in 
            

def repair_simple(m : np.ndarray) -> np.ndarray:
    for r, c in zip(*np.where(m == Symbol.BROKEN)):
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
                m[r,c] = symbol
                break

    return m


def repair_recursive(original : np.ndarray) -> np.ndarray:

    m = original.copy()
    while True:
        new_m = repair_simple(m)

        if np.array_equal(new_m, m):
            # Apply conditionnal replacements on the first cell
            pos = [x[0] for x in np.where(m == Symbol.BROKEN)]
            new_m = m.copy()
            for trace in available_traces(m, pos):
                # Try 
                new_m[*pos] = trace
                try:
                    recursive_repair_m = repair_recursive(new_m)
                except RuntimeError:
                    ...
                else:
                    new_m = recursive_repair_m
                    break

        m = new_m
        if np.sum(m == Symbol.BROKEN) == 0:
            break

    return m






# def repair(m : np.ndarray) -> np.ndarray:
    
#     ra = np.arange(m.shape[0])
#     ca = np.arange(m.shape[1])
#     while True:
#         # Apply easy transformations

#         m_before = m.copy()

#         for r, c in zip(*np.where(m == Symbol.BROKEN)):
                
#             top = (-1,0)
#             bottom = (1,0)
#             left = (0,-1)
#             right = (0,+1)

#             free_positions = set()
#             forced_positions = set()
#             for neighbor in [top, bottom, left, right]:
#                 rn = r + neighbor[0]
#                 cn = c + neighbor[1]

#                 if not (0 <= rn < m.shape[0]):
#                     continue
#                 if not (0 <= cn < m.shape[1]):
#                     continue
#                 p = m[rn, cn]

#                 for (rc, cc) in CONNECTIONS.get(p, []):
#                     if r + neighbor[0] + rc == r and c + neighbor[1] + cc == c:
#                         if p == Symbol.BROKEN:
#                             free_positions.add((neighbor[0],neighbor[1]))
#                         else:
#                             forced_positions.add((neighbor[0],neighbor[1]))
#                         #print(f'  {neighbor[0]:+d},{neighbor[1]:+d}')

#             for symbol, connections in CONNECTIONS.items():
#                 if symbol == Symbol.BROKEN:
#                     continue
#                 if connections == forced_positions or connections == free_positions | forced_positions:
#                     m[r,c] = symbol
#                     break
            

#         if np.array_equal(m_before, m):
#             break

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    m = parse(data)
    print_matrix(m)
    print()
    repair_recursive(m)
    print_matrix(m)
    print()

    print(print_time(m))

    
if __name__ == '__main__':
    main()