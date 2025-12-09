from functools import reduce
import operator

ops = {
    "+": operator.add,
    "*": operator.mul,
}


with open("data.txt", "r") as file:
    # parse
    lines = file.readlines()
    matrix = [line.strip().split() for line in lines]

    # part1
    problems = [list(col) for col in zip(*matrix)]
    result = 0
    for p in problems:
        numbers = numbers = [int(x) for x in p[:-1]]
        total = reduce(ops[p[-1]], numbers)
        result += total
    print(result)

    # part2
    blocks_index = [i for i, ch in enumerate(lines[-1]) if ch in {"+", "*"}]
    blocks_index.append(len(lines[-1]))  # [0, 4, 8, 12, 16]

    # iterate through all blocks (0 to len(blocks_index)-1
    # iterate through chars of each block (i[x] to i[x+1]-1)
    # for each line at index of char
    # save char in a matrix blocks[rowchars[]]

    # 2. prepare matrix for each block
    num_blocks = len(blocks_index) - 1
    blocks = [[] for _ in range(num_blocks)]

    # 3. iterate block by block
    for block_i in range(num_blocks):
        start = blocks_index[block_i]
        end = blocks_index[block_i + 1] - 1

        # 4. iterate through characters inside the block
        for char_pos in range(start, end):
            # 5. collect characters vertically from each line
            col = []
            for row in lines[:-1]:
                col.append(row[char_pos])

            # 6. store column in the correct block
            blocks[block_i].append(col)

    # calculate
    # ignore left to right - doesnt matter for * and +
    result = 0
    for i, block in enumerate(blocks):
        numbers = [
            int("".join([x for x in num if x != " "])) for num in block
        ]  # convert to int
        ops_index = lines[-1][blocks_index[i]]
        total = reduce(ops[ops_index], numbers)
        result += total
    print(result)

    #    for p in problems:
    #   numbers = [list(x)[::-1] for x in p[:-1]]
    #   print(numbers)
    #   zipped_list = list(zip_longest(*numbers))
    #   print(zipped_list)
    #   print([int("".join([x for x in num if x is not None])) for num in zipped_list])
