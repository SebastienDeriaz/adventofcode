import sys
import numpy as np
from day03_part1 import to_array
from itertools import permutations
import matplotlib.pyplot as plt


def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()


    #plt.figure()

    arr = to_array(data)

    squares_count = 0

    #print(arr)

    #plt.imshow(arr, alpha=0.5, cmap='RdYlGn')


    for a, b in permutations(zip(*np.where(arr)), 2):
        dr = b[0] - a[0]
        dc = b[1] - a[1]

        if dc <= 0:
            continue
        if dr >= dc:
            continue
        if -dr > dc:
            continue

        #theta = np.arctan2(-dr, dc)

        # if not (-np.pi/4 < theta < np.pi/4):
        #     continue

        c = (a[0] + dc, a[1] - dr)
        if not (0 <= c[0] < arr.shape[0] and 0 <= c[1] < arr.shape[1]):
            continue

        d = (b[0] + dc, b[1] - dr)
        if not (0 <= d[0] < arr.shape[0] and 0 <= d[1] < arr.shape[1]):
            continue

        if arr[c] and arr[d]:
            squares_count += 1
            #print(f"{a[0]},{a[1]} -> {b[0]},{b[1]}")

            points = [a, b, d, c, a]
            rc = list(zip(*points))
            #print(points)
            #plt.plot(*rc[::-1], linewidth=5, alpha=0.2, color='RoyalBlue')

        #print(f"{a[0]},{a[1]} -> {b[0]},{b[1]}")

    print(squares_count)

    plt.show()

    
if __name__ == '__main__':
    main()