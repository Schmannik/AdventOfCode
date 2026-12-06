from pathlib import Path
import time


TESTING = 0


def checkDiagonals(f: list[str], p1: tuple, p4: tuple):
    if f[p1[0]][p4[1]] == f[p4[0]][p1[1]] == f[p1[0]][p1[1]] == f[p4[0]][p4[1]] == "#":
        return 1
    return 0


def checkP1(f: list[str], p1: tuple):
    p1Squares = 0
    for i in range(1, 1 + min(len(f) - p1[0] - 1, len(f[0]) - p1[1] - 1)):
        p1Squares += checkDiagonals(f, p1, tuple((p1[0]+i, p1[1]+i)))
    return p1Squares


startTime = time.time()

f = [item.replace("\n", "") for item in open(Path(__file__).parent / ("test.txt" if (TESTING == 1) else "input.txt"), "r").readlines()]

print("Part 1")
result = 0

for y in range(len(f)):
    for x in range(len(f[y])):
        if f[y][x] == "#":
            result += checkP1(f, tuple((y,x)))


print("Result:\t%i" % result)

print("----------- %.3f seconds -----------" % (time.time() - startTime))
# 0.001 seconds