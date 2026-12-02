import sys


WAYPOINTS = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}

def main():
    file = sys.argv[1]
    with open(file) as f:
        program = f.read()

    n = len(WAYPOINTS)

    program_list = list(program)
    program_list.sort(key=lambda x : (WAYPOINTS[x]-1) % n, reverse=True)

    program = "".join(program_list)

    current = WAYPOINTS['r']

    total = 0
    for p in program:
        i = WAYPOINTS[p]

        d = (i - current) % n
        if d == 0:
            d = n
        total += d
        current = i


    print(total)


if __name__ == '__main__':
    main()


    