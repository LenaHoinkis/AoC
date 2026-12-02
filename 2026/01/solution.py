from collections import Counter
from math import prod

with open("example.txt", "r") as file:
    # parse
    lines = file.readlines()
    numbers = [int(line) for line in lines]


    # iterate and save the amount in dict
    scores: dict[int, int] = {}
    for n in numbers:
        scores[n] = scores.get(n, 0) + 1

    # part1
    # sort by amount reverse
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    print(prod(v for v, _ in sorted_scores[:3]))

    # part2
    # sort by amount
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=False)
    print(prod(v for v, _ in sorted_scores[:3]))
