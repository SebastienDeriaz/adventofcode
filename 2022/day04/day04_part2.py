import sys




def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    pairs = [
        [
            [
                int(x) for x in rng.split('-')
            ] for rng in line.split(',')
        ] for line in data.split('\n')
    ]

    total = 0
    for a, b in pairs:
        overlap = a[0] <= b[0] <= a[1] or a[0] <= b[1] <= a[1] or b[0] <= a[0] <= b[1] or b[0] <= a[1] <= b[1]
        if overlap:
            total += 1

    print(total)

if __name__ == '__main__':
    main()