import sys
from day05_part1 import parse



def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    stacks, movements = parse(data)


    for movement in movements:
        stacks[movement[2]] += stacks[movement[1]][-movement[0]:] # no inversion here
        stacks[movement[1]] = stacks[movement[1]][:-movement[0]]

    print("".join([stack[-1] for stack in stacks.values()]))


if __name__ == '__main__':
    main()