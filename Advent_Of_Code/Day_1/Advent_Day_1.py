######################################
# Advent of Code - Day 1: Dusty Shed #
######################################

from collections import Counter
from pathlib import Path

Input = Path("/home/ssantos/Transferências/Advent_Of_Code/Input_Day_1.txt")

# Puzzle Logic

def Resolver_1(ids: list[int]) -> int | None:
    
    Count = Counter(ids).most_common(3)
    (a, _), (b, _), (c, _) = Count
    return a * b * c

def Resolver_2(ids: list[int]) -> int | None:

    Count = Counter(ids).most_common()
    Last_Three = Count[-3:]
    a, b, c = [id_ for id_, _ in Last_Three]
    return a * b * c

# For Loop

ids = []

for line in Input.read_text().splitlines():
    if line.strip():
        ids.append(int(line))

print("Three More Often ->", Resolver_1(ids))
print("Three Least Often ->", Resolver_2(ids))