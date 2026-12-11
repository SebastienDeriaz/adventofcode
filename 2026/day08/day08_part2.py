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

def f(pos : int) -> int:
    return round(sqrt(2*pos+1))

def transform(pos : int, n : int) -> int:
    #return \operatorname{mod}\left(-2x+\left\{\operatorname{mod}\left(\operatorname{round}\left(\sqrt{2x+1}\right),2\right)=1:2\operatorname{round}\left(\sqrt{2x+1}\right)-1,\operatorname{round}\left(\sqrt{2x+1}\right)-1\right\},2\operatorname{round}\left(\sqrt{2x+1}\right)\right)-\operatorname{round}\left(\sqrt{2x+1}\right)+x+n

    f1 = f(pos)
    a = 2*f1-1 if f1 % 2 == 1 else f1-1

    return (-2*pos + a) % (2 * f1) - f1 + pos + n

def transform_reciprocal(pos : int, n : int) -> int:
    return transform(pos + n, n) - n

def main():
    file = sys.argv[1]
    with open(file) as f: 
        data = f.read()

    seed_raw, start_raw, length_raw = data.split('\n')
    
    seed = seed_raw.split(' ')[-1]
    start = int(start_raw.split(' ')[-1]) + 100000000000000
    length = int(length_raw.split(' ')[-1])

    n = len(seed)
    for i in range(10):
        print(f'{i} : {transform_reciprocal(i, n)}')    



    # for i in range(30):
    #     print(f'{i} : {reciprocal(i)}')

    # buffer = seed
    # n = 0
    # while len(buffer) < start + length:
    #     buffer += buffer[n:2*n+1][::-1]
    #     n += 1

    # password = buffer[start-1:start-1+length]

    # print(password)


if __name__ == '__main__':
    main()