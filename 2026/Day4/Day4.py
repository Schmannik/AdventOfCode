from pathlib import Path
import time


start_time = time.time()

TESTING = 1

f = [item.replace("\n", "") for item in open(Path(__file__).parent / ("test.txt" if (TESTING == 1) else "input.txt"), "r").readlines()]

print("------- Part 1 -------")
result = 0

barcode_len = 10
for line in f:
    min_seq = 1
    for i in range(len(line)):
        current_sequence = line[:i+1]
        print(current_sequence)
        for k in range(len(line) % len(current_sequence) + 1):
            for char in range(k*(i+1), min((k+1)*(i+1),len(line))):
                print(char)


    pass



print("result:\t", result)

print("--- %.5s seconds ---" % (time.time() - start_time))
# 0.006 seconds