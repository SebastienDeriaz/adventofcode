import sys

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    total = 0
    for text in data.split('\n'):

        letter_map = {}
        smallest_pattern = len(text)
        for m in range(1, len(text)):
            indices = [i % m for i in range(len(text))]

            letter_index_map = {}
            result = True
            for index, letter in zip(indices, text):
                if letter == '?':
                    continue

                if index in letter_index_map and letter_index_map[index] != letter:
                    result = False
                    break
                else:
                    letter_index_map[index] = letter

            if result:
                smallest_pattern = m
                break

        total += smallest_pattern

    print(total)

if __name__ == '__main__':
    main()