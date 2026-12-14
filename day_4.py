import time

barcodes = []

with open("inputs/day_4.txt", "r", encoding="utf-8") as file:

    for line in file:
        cleaned = line.strip()

        if cleaned:
            barcodes.append(cleaned)


def min_instructions(barcode: str) -> int:
    for period in range(1, len(barcode)+1):
        is_valid = True

        for remainder in range(period):
            unique = set(barcode[remainder::period])
            unique.discard("?")

            if len(unique) > 1:
                is_valid = False
                break

        if is_valid:
            return period


def part1(barcodes) -> int:
    instructions = 0

    for barcode in barcodes:
        instructions += min_instructions(barcode)

    return instructions


def part2(barcodes) -> int:
    one_big_barcode = "".join(barcodes)

    return min_instructions(one_big_barcode)


# kutsut, tulokset ja ajastin.
start = time.perf_counter()
ans1 = part1(barcodes)
end = time.perf_counter()
print(f"Part 1: {ans1} ({(end - start) * 1000:.2f} ms)")

start = time.perf_counter()
ans2 = part2(barcodes)
end = time.perf_counter()
print(f"Part 2: {ans2} ({(end - start) * 1000:.2f} ms)")
