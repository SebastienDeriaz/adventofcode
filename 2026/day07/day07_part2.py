import sys
import re

from day07_part1 import Absolute, Relative, Between, Instruction, ABSOLUTE_PATTERN, RELATIVE_PATTERN, BETWEEN_PATTERN

def parse(data : str) -> list[tuple[str, Instruction]]:
    instructions = []
    for line in data.split('\n'):
        if match := re.match(ABSOLUTE_PATTERN, line):
            instructions.append((match.group(1), Absolute(
                int(match.group(2)),
                int(match.group(3))
            )))
        elif match := re.match(RELATIVE_PATTERN, line):
            instructions.append((match.group(1), Relative(
                match.group(4),
                int(match.group(2)),
                int(match.group(3))
            )))
        elif match := re.match(BETWEEN_PATTERN, line):
            instructions.append((match.group(1), Between(
                match.group(2),
                match.group(3)
            )))
        else:
            raise ValueError(f"Invalid line : {line}")

    return instructions

def recursive_locate_smart(location : str, instructions : dict[str, Instruction], used : set[int] = set()) -> tuple[int, int]:
    print(f'Look for {location}...')
    for i, (l, instruction) in enumerate(instructions):
        if i in used:
            if location == 'BCCQ':
                print(f' skip {i} {l}:{instruction}')
            continue

        new_used = used | set([i])
        print(f'Add {i} ({l}:{instruction}) to skip')

        try:
            if l == location:
                print('A')
                #print(f'  Use {l}:{instruction}')
                if isinstance(instruction, Absolute):
                    return instruction.x, instruction.y
                elif isinstance(instruction, Relative):
                    x, y = recursive_locate_smart(instruction.source, instructions, new_used)  
                    return x + instruction.x, y + instruction.y 
                elif isinstance(instruction, Between):
                    ax, ay = recursive_locate_smart(instruction.a, instructions, new_used)
                    bx, by = recursive_locate_smart(instruction.b, instructions, new_used)
                    return (ax + bx) // 2, (ay + by) // 2
            else:
                print('B')
                if isinstance(instruction, Relative) and instruction.source == location:
                    lx, ly = recursive_locate_smart(l, instructions, new_used)
                    print('B1')
                    #print(f'Use reverse location {l}:{instruction}')
                    return lx - instruction.x, ly - instruction.y
                elif isinstance(instruction, Between) and instruction.a == location:
                    lx, ly = recursive_locate_smart(l, instructions, new_used)
                    print('B2')
                    bx, by = recursive_locate_smart(instruction.b, instructions, new_used)
                    vx, vy = lx - bx, ly - by
                    return lx + vx, ly + vy
                elif isinstance(instruction, Between) and instruction.b == location:
                    lx, ly = recursive_locate_smart(l, instructions, new_used)
                    print('B3')
                    ax, ay = recursive_locate_smart(instruction.a, instructions, new_used)
                    vx, vy = lx - ax, ly - ay
                    return lx + vx, ly + vy
        except RuntimeError:
            ...

        
    raise RuntimeError(f"Could not find an instruction for {location}")


def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    instructions = parse(data)

    recursive_locate_smart('X', instructions)

if __name__ == '__main__':
    main()

Maybe do the other way around, calculate EVERYTHING, remove an instruction from the list once it is used