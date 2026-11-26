import sys
from day07_part1 import parse, recursive_folder_size

TOTAL_SIZE = 70000000
MINIMUM_UNUSED_SPACE = 30000000

def main():
    file = sys.argv[1]

    with open(file) as f:
        data = f.read()

    tree = parse(data)

    folder_sizes = recursive_folder_size(tree)

    used_space = folder_sizes[("/", )]

    space_to_remove = MINIMUM_UNUSED_SPACE  - (TOTAL_SIZE - used_space)


    folder_sizes_sorted = list(folder_sizes.items())
    folder_sizes_sorted.sort(key=lambda x : x[1])

    for _, size in folder_sizes_sorted:
        if size >= space_to_remove:
            print(size)
            break

if __name__ == '__main__':
    main()
