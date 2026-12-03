from collections import Counter
from math import prod

with open("data.txt", "r") as file:
    # parse
    program = file.readline().strip()
    PATTERN = "roygbv"

    # part1
    # repeating pattern roygbv
    # of the next item is not the char
    # pop(0) and append it lst.append(lst.pop(0))
    # count +1
    # else pop from program lst.pop(0)

    # better is to work with distances directly somehow
    # 6 1 2 3 4 5 thats always the distance from starting point at the beginning r-0
    # find index of 1 -> 
    # if i = 0 then 6
    # else
    # shift list for 1
    # distance +1 (index)
    # repeat for all chars

    # part1
    def walk(program):
        position = PATTERN
        result = 0
        for c in program:
            distance = position.index(c)
            if (distance == 0):
                result += 6
            else:
                result += distance
                position = position[distance:] + position[:distance]
        return result

    print(walk(program))

    # part2
    # calculation is ((duplicate letters-1) * 6) + function of part1
    # but do not forget the first r (start)
    # for c in letter count all and at it to result
    # do part one without duplicates

    program = "r" + program #add start
    result = 0
    for char in PATTERN:
        c = program.count(char)
        result += (c - 1) * 6 if c > 0 else 0

    unique_chars = "".join(dict.fromkeys(program))

    #make sure we walk always the biggest distance for the remaining
    reference = PATTERN[::-1]
    sorted_unique_chars = "".join(sorted(unique_chars, key=lambda c: reference.index(c)))

    print(result+walk(sorted_unique_chars.replace("r",""))) # we always start with r so no more walks here

    # I hate this solution. cheers
