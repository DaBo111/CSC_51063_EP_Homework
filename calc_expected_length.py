from math import floor, log2


s = 0

for n in range(1, 999999999999999999999999):
    ln = 2 * floor(log2(n)) + 1
    pn = 2 ** (-ln)
    s += ln * pn
    print(f"Estimated codelength: {s}")