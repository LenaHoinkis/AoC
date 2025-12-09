from dataclasses import dataclass


@dataclass(slots=True)
class Pos:
    x: int
    y: int


p = Pos(3, 4)


with open("data.txt", "r") as file:
    # parse
    lines = file.readlines()

    def goDown(matrix, current_pos, visited_pos):
        # print(f"pos {current_pos} and matrix: {matrix[current_pos.x][current_pos.y]}")
        # print(f"pos {visited_pos} and matrix: {matrix[current_pos.x][current_pos.y]}")
        # end
        if current_pos.x + 1 == len(matrix):
            return 0, visited_pos
        # already visted
        if current_pos in visited_pos:
            return 0, visited_pos

        visited_pos.append(current_pos)
        if matrix[current_pos.x][current_pos.y] == "^":
            r1, visited_pos = goDown(
                matrix, Pos(current_pos.x, current_pos.y + 1), visited_pos
            )
            r2, visited_pos = goDown(
                matrix, Pos(current_pos.x, current_pos.y - 1), visited_pos
            )
            return r1 + r2 + 1, visited_pos
        else:
            return goDown(matrix, Pos(current_pos.x + 1, current_pos.y), visited_pos)

    result = 0
    start_pos = Pos(0, lines[0].find("S"))
    result, _ = goDown(lines, start_pos, [])
    print(result)
