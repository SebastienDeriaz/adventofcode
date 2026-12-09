import sys
from math import sqrt

a = 1/2
b = 1/2

# abcde
# ^    v   
# abcdea
#      ^
#      |
#      1


def reciprocal(seed : str, p : int):
    c = len(seed)
    return (-b + sqrt(b**2 - 4*a*(c-p))) / (2*a)

def find_letter_recursive(seed : str, position : int):
    if position < len(seed):
        # Return the seed
        

def main():
    file = sys.argv[1]
    with open(file) as f: 
        data = f.read()

    seed_raw, start_raw, length_raw = data.split('\n')
    
    seed = seed_raw.split(' ')[-1]
    start = int(start_raw.split(' ')[-1]) + 100000000000000
    length = int(length_raw.split(' ')[-1])


    for i in range(30):
        print(f'{i} : {reciprocal(i)}')

    # buffer = seed
    # n = 0
    # while len(buffer) < start + length:
    #     buffer += buffer[n:2*n+1][::-1]
    #     n += 1

    # password = buffer[start-1:start-1+length]

    # print(password)


if __name__ == '__main__':
    main()