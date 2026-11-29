from math import floor, log2


s = 0
def pn_logpn(pn):
    return pn * log2(pn)

for n in range(1, 999999999999999999999999):
    ln = 2 * floor(log2(n)) + 1
    pn = (1/2) ** (ln)
    s += pn_logpn(pn)
    print(f"Estimated entropy until {n}: {-1 * s}")