from dataclasses import dataclass


@dataclass(slots=True)
class Pos:
    x: int
    y: int
    beams: int = 0

    def same_xy(self, other: "Pos") -> bool:
        return self.x == other.x and self.y == other.y


with open("data.txt", "r") as file:
    # parse
    lines = file.readlines()

    # part 1
    def goDown(matrix, current_pos, visited_pos):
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

    start_pos = Pos(0, lines[0].find("S"))
    result, _ = goDown(lines, start_pos, [])
    print(result)

    def memo(matrix, current_pos, visited_pos):
        # already visted
        match = next((p for p in visited_pos if p.same_xy(current_pos)), None)
        if match is not None:
            return match.beams, visited_pos

        if current_pos.x + 1 == len(matrix):
            return 1, visited_pos

        if matrix[current_pos.x][current_pos.y] == "^":
            r1, visited_pos = memo(
                matrix, Pos(current_pos.x, current_pos.y + 1), visited_pos
            )
            r2, visited_pos = memo(
                matrix, Pos(current_pos.x, current_pos.y - 1), visited_pos
            )
            total = r1 + r2
            current_pos.beams = total
            visited_pos.append(current_pos)
            return total, visited_pos
        else:
            return memo(matrix, Pos(current_pos.x + 1, current_pos.y), visited_pos)

    start_pos = Pos(0, lines[0].find("S"))
    result, _ = memo(lines, start_pos, [])
    print(result)
