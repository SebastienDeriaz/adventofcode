import sys


def main():
    file = sys.argv[1]
    with open(file) as f: 
        data = f.read()

    seed_raw, start_raw, length_raw = data.split('\n')
    
    seed = seed_raw.split(' ')[-1]
    start = int(start_raw.split(' ')[-1])
    length = int(length_raw.split(' ')[-1])

    buffer = seed
    n = 0
    while len(buffer) < start + length:
        buffer += buffer[n:2*n+1][::-1]
        n += 1

    password = buffer[start-1:start-1+length]

    print(password)


if __name__ == '__main__':
    main()