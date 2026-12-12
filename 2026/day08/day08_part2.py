import sys
from math import sqrt, floor
import time

def source_pos(x : int, n : int) -> int:
    k = floor(sqrt(2*(x-n)+1/4)+1/2)
    h = 1/2*k**2 + 3/2*k - 2
    return int(round(-x+n + h))

def find_password_from_pos(pos : int, seed : str) -> str:
    p = pos
    n = len(seed)
    while p >= len(seed):
        p = source_pos(p, n)

    return seed[p]

def main():
    file = sys.argv[1]
    with open(file) as f: 
        data = f.read()

    seed_raw, start_raw, length_raw = data.split('\n')
    
    seed = seed_raw.split(' ')[-1]
    start = int(start_raw.split(' ')[-1]) + 100000000000000
    length = int(length_raw.split(' ')[-1])


    password = "".join([find_password_from_pos(p, seed) for p in range(start-1, start+length-1)])

    print(password)

if __name__ == '__main__':
    main()