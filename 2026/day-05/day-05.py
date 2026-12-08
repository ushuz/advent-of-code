import re
import collections

s = "[9] [*9] [/2] [1->9] [oct] [bksp]"

# s = open("input.txt").read()

buttons = s.strip().split()

def calc(combo, init_="0"):
    init = init_
    for press in combo:
        # remember current value
        curr = init
        # append
        if re.match(r"\[\d+\]", press):
            if init == "0": init = ""
            init += press[1:-1]
        # multiply
        if re.match(r"\[\*\d+\]", press):
            init = str(int(init) * int(press[2:-1]))
        # divide rounded down
        if re.match(r"\[/\d+\]", press):
            init = str(int(init) // int(press[2:-1]))
        # replace
        if re.match(r"\[\d+->\d+\]", press):
            a, b = press[1:-1].split("->")
            init = init.replace(a, b)
        # octal conversion
        if press == "[oct]":
            init = oct(int(init))[2:]
        # backspace
        if press == "[bksp]":
            if len(init) > 1: init = init[:-1]
            else: init = "0"
    return init

import itertools

part1 = set()
for combo in itertools.product(buttons, repeat=3):
    part1.add(int(calc(combo)))
print(sum(part1))
