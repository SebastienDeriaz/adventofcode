import sys

CD_COMMAND = '$ cd'
LS_COMMAND = '$ ls'
DIRECTORY = 'dir'

# 329572 too low

# tree_example = {
#     '/' : {
#         'a' : {
#             'e' : {}
#         },
#         'b.txt' : 14848514,
#         'c.dat' : 8504156,
#         'd' : {}
#     }
# }

def at(tree : dict[str, dict | str], location : list[str]) -> dict:
    f = tree
    for p in location:
        f = f[p]

    return f

def parse(terminal : str) -> dict[str, dict | int]:
    tree : dict[str, dict | str] = {'/' : {}}

    location = []

    current_path = []

    for line in terminal.split('\n'):
        current_location = at(tree, current_path)
        if line.startswith(CD_COMMAND):
            new_path = line.removeprefix(CD_COMMAND).strip()
            if new_path == "..":
                current_path = current_path[:-1]
            else:
                current_path.append(new_path)


        elif line.startswith(LS_COMMAND):
            # Ignore, assume anything without command is ls output
            ...

        elif line.startswith(DIRECTORY):
            directory = line.removeprefix(DIRECTORY).strip()
            if directory not in location:
                current_location[directory] = {}
        else:
            size_raw, filename = line.split(' ')
            current_location[filename] = int(size_raw)

    return tree

def recursive_folder_size(tree : dict[str, dict | str], path = ('/',)) -> dict[str, int]:
    output = {}
    total = 0
    location = at(tree, path)
    for key, value in location.items():
        if isinstance(value, int):
            # This is a file
            total += value
        else:
            # This is a folder
            if key not in output:
                # Not calculated yet
                output.update(recursive_folder_size(tree, path + (key,)))

            total += output[path + (key,)]
    output[path] = total

    return output
            
    

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    tree = parse(data)

    folder_sizes = recursive_folder_size(tree)

    total = sum(size for size in folder_sizes.values() if size <= 100000)

    print(total)

if __name__ == '__main__':
    main()