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


def pos_to_step(seed : str, p : int) -> int:
    c = len(seed)-1
    return int(round((-b + sqrt(b**2 - 4*a*(c-p))) / (2*a)))

def step_to_source(seed : str, step : int):
    return 

def find_letter_recursive(seed : str, position : int):
    p = position
    n = len(seed)
    while p >= n:
        s = pos_to_step(seed, p)

        step_to_source()

        if p < n:
            p -= 1
            break

    return seed[p]

def main():
    file = sys.argv[1]
    with open(file) as f: 
        data = f.read()

    seed_raw, start_raw, length_raw = data.split('\n')
    
    seed = seed_raw.split(' ')[-1]
    start = int(start_raw.split(' ')[-1]) + 100000000000000
    length = int(length_raw.split(' ')[-1])

    # for i in range(len(seed), 30):
    #     print(f'{i} : {reciprocal(seed, i)}')

    test = "".join([find_letter_recursive(seed, i) for i in range(71)])
    print('abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc')
    print(test)

    print("     " + "".join([str(pos_to_step(seed, i)) for i in range(5,20)]))

    print(pos_to_step(seed, 5))

    # buffer = seed
    # n = 0
    # while len(buffer) < start + length:
    #     buffer += buffer[n:2*n+1][::-1]
    #     n += 1

    # password = buffer[start-1:start-1+length]

    # print(password)


if __name__ == '__main__':
    main()