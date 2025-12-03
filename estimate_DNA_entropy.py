import pickle
import sys
import numpy as np

if __name__ == "__main__":
    symbols = ["A", "C", "G", "T"]
    mc_stochastics = pickle.load(open("DNA_stochastic.pkl", "rb"))
    # normalize by row
    for key in mc_stochastics:
        total = sum(mc_stochastics[key].values())
        for sym in mc_stochastics[key]:
            mc_stochastics[key][sym] /= total

    # All possible symbols ^ 6:
    pi = {} # states -> probability
    # initialize with zeros
    for i in range(4**6):
        s = ""
        n = i
        for _ in range(6):
            s = symbols[n % 4] + s
            n //= 4
        pi[s] = 0.0

    num_reachable_states = len(mc_stochastics)
    for s in mc_stochastics:
        pi[s] = 1.0 / num_reachable_states

    # Iterator to find stationary distribution
    try:
        i = 0
        while True:
            i += 1
            next_pi = {k: 0.0 for k in pi}
            for s in next_pi:
                for next_sym in mc_stochastics.get(s, ""):
                    if next_sym == "":
                        continue
                    next_state = s[1:] + next_sym
                    next_pi[next_state] = next_pi.get(next_state, 0.0) + pi[s] * mc_stochastics[s][next_sym]
            if i % 10 == 0:
                #Track changes compared to last iteration (Use L2 norm)
                diff = 0.0
                for s in pi:
                    diff += (next_pi.get(s, 0.0) - pi[s])**2
                diff = np.sqrt(diff)
                print(f"Iteration {i}, diff = {diff}", end="\r", flush=True)
            pi = next_pi

    except KeyboardInterrupt:
        # If I am doing this correctly, sum(pi) should be 1.0
        total_prob = sum(pi.values())
        print()
        print(f"Total probability: {total_prob}")

        # Now compute entropy rate
        entropy_rate = 0.0
        for s in pi:
            if s not in mc_stochastics:
                continue
            for next_sym in mc_stochastics[s]:
                p = mc_stochastics[s][next_sym]
                entropy_rate += pi[s] * p * np.log2(1.0 / p)
        print(f"Estimated entropy rate (bits per symbol): {entropy_rate}")

