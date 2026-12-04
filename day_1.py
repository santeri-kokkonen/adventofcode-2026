lst = []

with open("inputs/day_1.txt", "r", encoding="utf-8") as file:

    for line in file:
        cleaned = line.strip()

        lst.append(cleaned)


def three_most_common(lst) -> list:
    return sorted(set(lst), key=lst.count)[-3:]


print(three_most_common(lst))

t = three_most_common(lst)

result: int = int(t[0]) * int(t[1]) * int(t[2])

print(result)


def three_most_uncommon(lst) -> list:
    return sorted(set(lst), key=lst.count)[:3]


print(three_most_uncommon(lst))

t = three_most_uncommon(lst)

result: int = int(t[0]) * int(t[1]) * int(t[2])

print(result)
