from enum import IntEnum
import sys
import re

# append    : [A] -> x*10 + A
# multiply  : [*A] -> x*A
# divide    : [/A] -> x//A
# replace   : [A->B] -> Replace A with b
# octal     : [oct] -> Replace with octal representation
# backspace : [bksp] -> Remove rightmost digit (or set to 0)

class Button(IntEnum):
    APPEND = 0
    MULTIPLY = 1
    DIVIDE = 2
    REPLACE = 3
    OCTAL = 4
    BACKSPACE = 5

APPEND_PATTERN = r"\[(\d+)\]"
MULTIPLY_PATTERN = r"\[\*(\d+)\]"
DIVIDE_PATTERN = r"\[/(\d+)\]"
REPLACE_PATTERN = r"\[(\d+)->(\d+)\]"
OCTAL_PATTERN = r"\[oct\]"
BACKSPACE_PATTERN = r"\[bksp\]"

def parse_button(text : str) -> tuple[Button, int, int]:
    if match := re.match(APPEND_PATTERN, text):
        return (Button.APPEND, int(match.group(1)), 0)
    elif match := re.match(MULTIPLY_PATTERN, text):
        return (Button.MULTIPLY, int(match.group(1)), 0)
    elif match := re.match(DIVIDE_PATTERN, text):
        return (Button.DIVIDE, int(match.group(1)), 0)
    elif match := re.match(REPLACE_PATTERN, text):
        return (Button.REPLACE, int(match.group(1)), int(match.group(2)))
    elif match := re.match(OCTAL_PATTERN, text):
        return (Button.OCTAL, 0, 0)
    elif match := re.match(BACKSPACE_PATTERN, text):
        return (Button.BACKSPACE, 0, 0)
    else:
        raise ValueError(f"Invalid button : {text}")

def compute(value : int, button : tuple[Button, int, int]) -> int:
    match button[0]:
        case Button.APPEND:
            return value * 10 + button[1]
        case Button.MULTIPLY:
            return value * button[1]
        case Button.DIVIDE:
            return value // button[1]
        case Button.REPLACE:
            return int(str(value).replace(str(button[1]), str(button[2])))
        case Button.OCTAL:
            return int(f"{value:o}")
        case Button.BACKSPACE:
            s = str(value)[:-1]
            if s:
                return int(s)
            else:
                return 0  

def parse_buttons(input : str) -> list[tuple[Button, int, int]]:
    return [parse_button(button) for button in input.split(' ')]


def possible_numbers(buttons : list[tuple[Button, int, int]]):
    numbers = set()
    current_depth = set([0])
    while True:
        #print(numbers)
        new_numbers = set()
        for number in current_depth:
            for button in buttons:
                new_number = compute(number, button)
                if new_number < 10000 and new_number not in numbers:
                    new_numbers.add(new_number)
                    numbers.add(new_number)
            
        current_depth = new_numbers

        if len(new_numbers) == 0:
            break

    return numbers

def main():
    file = sys.argv[1]
    with open(file) as f:
        data = f.read()

    buttons = parse_buttons(data)

    numbers = possible_numbers(buttons)
    print(sum(numbers))


if __name__ == '__main__':
    main()