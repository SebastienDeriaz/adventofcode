import sys
import re
from dataclasses import dataclass

@dataclass
class Instruction:
    ...

@dataclass
class Absolute(Instruction):
    x : int
    y : int

@dataclass
class Relative(Instruction):
    source : str
    x : int
    y : int

@dataclass
class Between(Instruction):
    a : str
    b : str

ABSOLUTE_PATTERN = r"(\w+) is at ([\+\-\d]+),([\+\-\d]+)"
RELATIVE_PATTERN = r"(\w+) is ([\+\-\d]+),([\+\-\d]+) from (\w+)"
BETWEEN_PATTERN = r"(\w+) is between (\w+) and (\w+)"

def parse(data : str) -> dict[str, Instruction]:
    instructions = {}
    for line in data.split('\n'):
        if match := re.match(ABSOLUTE_PATTERN, line):
            instructions[match.group(1)] = Absolute(
                int(match.group(2)),
                int(match.group(3))
            )
        elif match := re.match(RELATIVE_PATTERN, line):
            instructions[match.group(1)] = Relative(
                match.group(4),
                int(match.group(2)),
                int(match.group(3))
            )
        elif match := re.match(BETWEEN_PATTERN, line):
            instructions[match.group(1)] = Between(
                match.group(2),
                match.group(3)
            )
        else:
            raise ValueError(f"Invalid line : {line}")

    return instructions


def recursive_locate(location : str, instructions : dict[str, Instruction]) -> tuple[int, int]:
    instruction = instructions[location]
    if isinstance(instruction, Absolute):
        return instruction.x, instruction.y
    elif isinstance(instruction, Relative):
        x, y = recursive_locate(instruction.source, instructions)
        return x + instruction.x, y + instruction.y
    elif isinstance(instruction, Between):
        ax, ay = recursive_locate(instruction.a, instructions)
        bx, by = recursive_locate(instruction.b, instructions)
        return (ax + bx) // 2, (ay + by) // 2

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    instructions = parse(data)

    print(recursive_locate('SHOVEL', instructions))

if __name__ == '__main__':
    main()