from pathlib import Path
import time


TESTING = 0


def checkSquare(f: list[str], ul: tuple, ur: tuple):
    if f[ul[0]][ul[1]] == f[ul[0]][ul[1]+ur[1]] == f[ul[0]+ur[0]][ul[1]] == f[ul[0]+ur[0]][ul[1]+ur[1]] == "#":
        return 1
    return 0

def checkP1Diagonals(f: list[str], p1: tuple):
    p1Squares = 0
    for i in range(1, 1 + min(len(f) - p1[0] - 1, len(f[0]) - p1[1] - 1)):
        p1Squares += checkSquare(f, p1, tuple((i,i)))
    return p1Squares

def checkP1Rotated(f:list[str], p1: tuple):
    p1Squares = 0
    for y in range(p1[0],len(f)):
        for x in range(p1[1]+1,len(f[p1[0]])):
            if tuple((y,x)) != p1 and f[y][x] == "#":
                diff = tuple(((y-p1[0]),(x-p1[1])))
                if len(f) > y+diff[1] >= 0 and len(f[0]) > x-diff[0] >= 0 and f[y+diff[1]][x-diff[0]] == "#":
                    if len(f) > y+diff[1]-diff[0] >= 0 and len(f[0]) > x-diff[0]-diff[1] >= 0 and f[y+diff[1]-diff[0]][x-diff[0]-diff[1]] == "#":
                        p1Squares += 1
    return p1Squares

startTime = time.time()

f = [item.replace("\n", "") for item in open(Path(__file__).parent / ("test.txt" if (TESTING == 1) else "input.txt"), "r").readlines()]

print("Part 1")
result = 0

for y in range(len(f)):
    for x in range(len(f[y])):
        if f[y][x] == "#":
            result += checkP1Diagonals(f, tuple((y,x)))


print("Result:\t%i" % result)

print("\nPart 2")
result2 = 0

for y in range(len(f)):
    for x in range(len(f[y])):
        if f[y][x] == "#":
            result2 += checkP1Rotated(f, tuple((y,x)))

print("Result:\t%i" % result2)

print("----------- %.3f seconds -----------" % (time.time() - startTime))
# 0.421 seconds