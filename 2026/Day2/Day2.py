from pathlib import Path
import time

startTime = time.time()
TESTING = 0

f = ["r" + item.replace("\n", "") for item in open(Path(__file__).parent / ("test.txt" if (TESTING == 1) else "input.txt"), "r").readlines()]

print("Part 1")
pattern = "roygbvroygbv"
row = 0

for line in f:
    result = 0
    row += 1
    for i in range(1, len(line)):
        result += pattern[pattern.index(line[i-1])+1:].index(line[i]) + 1
    print("Row %i:\t%i" % (row, result))


print("\nPart 2")
sortOrder = "rvbgyo"
row = 0

for line in f:
    sortedline = "".join(sorted(line, key=sortOrder.index))
    result = 0
    row += 1
    for i in range(1, len(sortedline)):
        result += pattern[pattern.index(sortedline[i-1])+1:].index(sortedline[i]) + 1
    print("Row %i:\t%i" % (row, result))

print("----------- %.3f seconds -----------" % (time.time() - startTime))
# 0.001 seconds