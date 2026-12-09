import sys
import re
from z3 import Solver, Real
from day07_part1 import ABSOLUTE_PATTERN, RELATIVE_PATTERN, BETWEEN_PATTERN

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    solver = Solver()
    v = {}

    for line in data.split('\n'):
        location = line.split(' ', maxsplit=1)[0]
        nx = f"{location}x"
        v.setdefault(nx, Real(nx))
        ny = f"{location}y"
        v.setdefault(ny, Real(ny))

        if match := re.match(ABSOLUTE_PATTERN, line):
            solver.add(
                v[nx] == int(match.group(2)),
                v[ny] == int(match.group(3))
            )
        elif match := re.match(RELATIVE_PATTERN, line):
            source = match.group(4)
            sx = f"{source}x"
            sy = f"{source}y"
            v.setdefault(sx, Real(sx))
            v.setdefault(sy, Real(sy))
            solver.add(
                v[nx] == v[sx] + int(match.group(2)),
                v[ny] == v[sy] + int(match.group(3))
            )
        elif match := re.match(BETWEEN_PATTERN, line):
            a = match.group(2)
            b = match.group(3)
            ax = f"{a}x"
            ay = f"{a}y"
            v.setdefault(ax, Real(ax))
            v.setdefault(ay, Real(ay))
            bx = f"{b}x"
            by = f"{b}y"
            v.setdefault(bx, Real(bx))
            v.setdefault(by, Real(by))
            solver.add(
                v[nx] == (v[ax] + v[bx]) / 2,
                v[ny] == (v[ay] + v[by]) / 2
            )
        else:
            raise ValueError(f"Invalid instruction {line}")
    


    solver.check()
    m = solver.model()

    print(m[v['Xx']], m[v['Xy']])


if __name__ == '__main__':
    main()
