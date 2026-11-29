from math import floor, log2


s = 0
def pn_logpn(pn):
    return pn * log2(pn)

for n in range(1, 999999999999999999999999):
    l_n = 1 + floor(log2(n))
    l_phi2_n = floor(log2(l_n)) + l_n
    pn = (1/2) ** (l_phi2_n)
    s += pn_logpn(pn)
    print(f"Estimated entropy until {n}: {-1 * s}")