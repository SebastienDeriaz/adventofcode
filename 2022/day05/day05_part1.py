import sys


def parse(data : str) -> tuple[dict[int, list[str]], list[tuple[int, int, int]]]:
    stacks = {}
    stacks_raw, movements_raw = data.split('\n\n')

    for raw_stack in list(zip(*stacks_raw.split('\n')[::-1]))[1::4]:
        index = int(raw_stack[0])
        stacks[index] = list(filter(lambda x : x.strip(), raw_stack[1:]))

    movements = []
    for movement in movements_raw.split('\n'):
        _, n, _, _from, _, to = movement.split(' ')

        movements.append((int(n), int(_from), int(to)))

    return stacks, movements



def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    stacks, movements = parse(data)


    for movement in movements:
        stacks[movement[2]] += stacks[movement[1]][-movement[0]:][::-1]
        stacks[movement[1]] = stacks[movement[1]][:-movement[0]]

    print("".join([stack[-1] for stack in stacks.values()]))


if __name__ == '__main__':
    main()