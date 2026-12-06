import sys
from itertools import product
import re

# append    : [A] -> x*10 + A
# multiply  : [*A] -> x*A
# divide    : [/A] -> x//A
# replace   : [A->B] -> Replace A with b
# octal     : [oct] -> Replace with octal representation
# backspace : [bksp] -> Remove rightmost digit (or set to 0)

APPEND_PATTERN = r"\[(\d+)\]"
MULTIPLY_PATTERN = r"\[\*(\d+)\]"
DIVIDE_PATTERN = r"\[/(\d+)\]"
REPLACE_PATTERN = r"\[(\d+)->(\d+)\]"
OCTAL_PATTERN = r"\[oct\]"
BACKSPACE_PATTERN = r"\[bksp\]"

class Microwave:
    def __init__(self, initial_value : int = 0) -> None:
        self._value = initial_value

    def append(self, value : int):
        self._value = self._value * 10 + value

    def multiply(self, value : int):
        self._value *= value

    def divide(self, value : int):
        self._value = self._value // value

    def replace(self, old : int, new : int):
        s_old = str(self._value)
        s_new = s_old.replace(str(old), str(new))
        self._value = int(s_new)

    def octal(self):
        self._value = int(f"{self._value:o}")

    def backspace(self):
        s = str(self._value)[:-1]
        if s:
            self._value = int(s)
        else:
            self._value = 0

    def auto(self, button : str):
        if match := re.match(APPEND_PATTERN, button):
            self.append(int(match.group(1)))
        elif match := re.match(MULTIPLY_PATTERN, button):
            self.multiply(int(match.group(1)))
        elif match := re.match(DIVIDE_PATTERN, button):
            self.divide(int(match.group(1)))
        elif match := re.match(REPLACE_PATTERN, button):
            self.replace(
                int(match.group(1)),
                int(match.group(2))
            )
        elif match := re.match(OCTAL_PATTERN, button):
            self.octal()
        elif match := re.match(BACKSPACE_PATTERN, button):
            self.backspace()
        else:
            raise ValueError(f"Invalid button : {button}")

    @property
    def value(self) -> int:
        return self._value

N = 3

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()


    buttons = list(data.split(' '))

    numbers = set()
    for button_set in product(buttons, repeat=N):
        microwave = Microwave()
        for button in button_set:
            microwave.auto(button)

        value = microwave.value
        #print(f'{value:5} : {button_set}')
        numbers.add(value)

    print(sum(numbers))



if __name__ == '__main__':
    main()