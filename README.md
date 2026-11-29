# Constrained DNA Storage Coding

Homework for **CSC_51063_EP** (École Polytechnique): storing data in DNA when the strands have to satisfy biochemical constraints.

## Problem

A valid strand over {A, C, G, T} must never contain:
- the motifs `ATG`, `TTGCA`, `CCCAT` or `TATAAT`
- a run of 5 identical bases (a homopolymer)

The longest forbidden pattern has length 6, so whether the next base is allowed depends only on the last 6 bases. Valid strands are therefore exactly the paths of an **order-6 Markov chain** whose states are 6-base contexts.

## What the code does

1. **`estimate_DNA_stochastic.py`** generates one long valid strand by rejection sampling (random base, retried until the constraints hold). It counts which base follows each 6-base context and saves the counts as a transition table in `DNA_stochastic.pkl`. It runs until you press Ctrl+C, then prints the GC ratio as a sanity check.
2. **`estimate_DNA_entropy.py`** normalises the table and finds the stationary distribution by power iteration, printing the change every 10 iterations. Press Ctrl+C once it has converged. It then computes the **entropy rate** of the chain: how much information each base can carry under the constraints.
3. **`generate_encoder-decoder.py`** builds one **Huffman code per 6-base context** (see `helper/`). Together these form a prefix-free, state-dependent mapping between bit strings and valid DNA strands. The script checks the round-trip on 1000 random valid strands, prints the average bits per base, and saves `DNA_encoder.pkl` / `DNA_decoder.pkl`.

## Usage

Run every script **from the repository root**: `helper/helper.py` adds `helper/` to the import path relative to the current directory, and the scripts read and write the `.pkl` files there.

```sh
pip install -r requirements.txt

python estimate_DNA_stochastic.py    # Ctrl+C after enough samples -> DNA_stochastic.pkl
python estimate_DNA_entropy.py       # Ctrl+C after convergence    -> prints the entropy rate
python generate_encoder-decoder.py   # builds and tests the codes  -> DNA_encoder.pkl, DNA_decoder.pkl
```

The `.pkl` files in the repo are outputs from my runs. Unpickling can execute code, so only load pickles you generated or trust.

## Results

With the committed `DNA_stochastic.pkl`, power iteration converges within about 30 iterations (L2 change below 1e-15), and the estimated **entropy rate is ≈ 1.964 bits per base**, against 2 bits per base for unconstrained DNA. The constraints therefore cost under 2% of capacity.

The state-dependent Huffman code decodes all 1000 random test strands (100 to 100,000 bases each) back to the original. It averages **≈ 1.972 bits per base**, only 0.008 bits per base (0.4%) above the entropy rate. The full test took about 7.5 minutes on a laptop.

## Files

- `estimate_DNA_stochastic.py`: samples valid strands and estimates the transition table
- `estimate_DNA_entropy.py`: stationary distribution and entropy rate
- `generate_encoder-decoder.py`: builds and tests the state-dependent Huffman codes
- `helper/huffman_stuff.py`: Huffman tree construction and codewords
- `helper/helper.py`: Huffman code for one context's next-base distribution
- `helper/DNA_code_model.py`: code tree, encoder and decoder
- `calc_entropy.py`, `calc_entropy_phi2.py`, `calc_expected_length.py`: side computations from the same homework, partial sums of the entropy and expected length of the distribution p(n) = 2^-ℓ(n) for integer codes with ℓ(n) = 2⌊log₂ n⌋ + 1 (Elias gamma) and ℓ(n) = ℓ₁ + ⌊log₂ ℓ₁⌋ with ℓ₁ = 1 + ⌊log₂ n⌋. They print running totals until stopped with Ctrl+C.
