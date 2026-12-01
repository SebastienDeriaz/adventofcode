import sys
from collections import Counter
import math

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    numbers = [int(x) for x in data.split('\n')]
    counts = list(Counter(numbers).items())
    counts.sort(key=lambda x : x[1], reverse=False)


    result = math.prod([x[0] for x in counts[:3]])

    print(result)

if __name__ == '__main__':
    main()
    