import sys
from collections import Counter

N = 14

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    rolling_buffer = []
    for i, d in enumerate(data):
        rolling_buffer.append(d)
        if len(rolling_buffer) >= N:
            if len(rolling_buffer) > N:
                rolling_buffer = rolling_buffer[1:]

            if len(Counter(rolling_buffer)) == N:
                print(i+1)
                break

if __name__ == '__main__':
    main()