import sys
import numpy as np

def to_array(input_text : str):
    arr = np.array([list(x) for x in input_text.split('\n')])
    arr = (arr == '#').astype(int)
    return arr


def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    arr = to_array(data)


    squares_count = 0

    for r, c in zip(*np.where(arr)):
        start = (r,c)

        line = arr[r, c+1:]

        for hm in np.where(line)[0]:
            hm += c + 1
            size = hm - c + 1

            if r + size - 1 >= arr.shape[0]:
                continue

            if arr[r+size-1, c] and arr[r+size-1, c+size-1]:
                squares_count += 1

    print(squares_count)

    
if __name__ == '__main__':
    main()