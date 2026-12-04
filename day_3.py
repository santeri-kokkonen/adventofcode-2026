import time

grid = []

with open("inputs/day_3.txt", "r", encoding="utf-8") as file:
    for line in file:
        cleaned = line.strip()

        if cleaned:
            grid_row = list(cleaned)
            grid.append(grid_row)

# koordinattii muodossa = (heigt, width)
# coords (0,0) on vasen yläkulma


def get_value(grid, coords: tuple[int, int]) -> str:
    return grid[coords[0]][coords[1]]


def count_squares(grid) -> int:
    count = 0

    # h korkeus, w leveys ja s mahdollisen neliön sivu.
    for h in range(len(grid)):
        for w in range(len(grid[0])):
            if get_value(grid, (h, w)) != "#":
                continue

            max_side_len = min(len(grid)-h, len(grid[0])-w)

            for s in range(1, max_side_len):
                if (
                    # oikea yläkulma
                    get_value(grid, (h, w + s)) == "#"
                    # oikea alakulma
                    and get_value(grid, (h + s, w + s)) == "#"
                    # vasen alakulma
                    and get_value(grid, (h + s, w)) == "#"
                ):
                    count += 1

    return count


def count_squares2(grid) -> int:
    count = 0

    H = len(grid)
    W = len(grid[0])

    # h korkeus, w leveys ja s mahdollisen neliön sivu.
    for h in range(H):
        for w in range(W):
            if get_value(grid, (h, w)) != "#":
                continue

            max_side_height = min(w, H - 2 - h)
            for sh in range(0, max_side_height+1):

                max_side_width = min(W - 1 - w, H - 1 - h - sh)
                for sw in range(1, max_side_width+1):
                    if (
                        # oikean puoleisin kulma
                        get_value(grid, (h + sh, w + sw)) == "#"
                        # vasemman puoleisin kulma
                        and get_value(grid, (h + sw, w - sh)) == "#"
                        # alin kulma
                        and get_value(grid, (h + sh + sw, w + sw - sh)) == "#"
                    ):
                        count += 1

    return count


# kutsut, tulokset ja ajastin.
start = time.perf_counter()
ans1 = count_squares(grid)
end = time.perf_counter()
print(f"Part 1: {ans1} ({(end - start) * 1000:.2f} ms)")

start = time.perf_counter()
ans2 = count_squares2(grid)
end = time.perf_counter()
print(f"Part 2: {ans2} ({(end - start) * 1000:.2f} ms)")
