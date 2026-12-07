from pathlib import Path
import time


start_time = time.time()

TESTING = 0

f = [item.replace("\n", "") for item in open(Path(__file__).parent / ("test.txt" if (TESTING == 1) else "input.txt"), "r").readlines()]

dt = {}

for line in f:
    if not line in dt:
        dt[line] = f.count(line)

sorted_by_values = dict(sorted(dt.items(), key=lambda item: item[1], reverse=True))
vals = [int(val) for val in list(sorted_by_values.keys())]

result1 = vals[0] * vals[1] * vals[2]
print("result 1:\t", result1)

result2 = vals[-3] * vals[-2] * vals[-1]
print("result 2:\t", result2)

print("--- %.5s seconds ---" % (time.time() - start_time))
# 0.006 seconds