# Constrained DNA Storage Coding

Homework for the information theory course **CSC_51063_EP** (École Polytechnique / Institut Polytechnique de Paris). It has two parts:

1. **Encoding integers:** self-delimiting binary codes for positive integers, their entropy and expected length.
2. **DNA storage:** writing bits into DNA strands that have to satisfy biochemical constraints, using an order-6 Markov model and state-dependent Huffman codes.

Most of the code is for Part II.

## Part I: encoding integers

Let B₂(a) be the binary expansion of a without its leading 1, and ℓ(a) = ⌊log₂ a⌋ + 1 its bit length.

- **φ₁(a) = 0^(ℓ(a)−1) ‖ 1 ‖ B₂(a)** (Elias gamma) is uniquely decodable, since the leading zeros announce how many bits follow, and its length is 2⌊log₂ a⌋ + 1. If the bits come from a fair coin, integer n is produced with probability 2^−(2⌊log₂ n⌋+1). That distribution has **entropy 3 bits** and **expected code length 3 bits**.
- **φ₂(a) = φ₁(ℓ(a)) ‖ B₂(a)** (Elias-delta style) encodes the length with φ₁ instead of in unary. Its induced distribution has **infinite entropy**.
- **φₙ(a) = φₙ₋₁(ℓ(a)) ‖ B₂(a)** iterates the construction. Each extra level makes small integers exponentially more likely relative to large ones.

The `calc_*.py` scripts print running partial sums that check these series numerically.

## Part II: DNA storage

### Problem

A valid strand over {A, C, G, T} must never contain:
- the motifs `ATG`, `TTGCA`, `CCCAT` or `TATAAT`
- a run of 5 identical bases (a homopolymer)

The longest forbidden pattern has length 6, so whether the next base is allowed depends only on the last 6 bases. Valid strands are therefore exactly the paths of an **order-6 Markov chain** whose states are 6-base contexts. The question is how few bases per bit, φ∞, an encoding f: {0,1}* → valid DNA can achieve. The inverse of the chain's entropy rate gives the target.

### Method

1. **Estimate the chain** (`estimate_DNA_stochastic.py`). Grow one long valid strand by rejection sampling: draw a uniform base and redraw until the constraints hold. Count which base follows each 6-base context and normalise the counts into a 4⁶ × 4 transition matrix. The GC ratio is printed at the end as a check that C and G make up about half the bases.
2. **Entropy rate** (`estimate_DNA_entropy.py`). Find the stationary distribution π by power iteration (π ← πM), then compute H = −Σ π(x) p(y|x) log₂ p(y|x).
3. **Encoder/decoder** (`generate_encoder-decoder.py`, `helper/`):
   - The chain is extended with states shorter than 6 bases, with uniform transitions, so a strand's first bases can be coded too.
   - Each state gets its own **Huffman code** over its allowed next bases. The labelled chain (the *DNAModel*) is a prefix-free, state-dependent map between bit strings and valid DNA.
   - The script round-trip tests the code on 1000 random valid strands and saves the encoder and decoder.

### Results

| | Bits per base | Bases per bit (φ∞) |
|---|---|---|
| Entropy rate of the estimated chain | ≈ 1.9640 | ≈ 0.509 |
| State-dependent Huffman code, average over 1000 strands of 100–100,000 bases | ≈ 1.9718 | ≈ 0.507 |
| Fixed 2-bit code (A=00, T=01, C=10, G=11), ignoring the constraints | 2 | 0.5 |

- Power iteration converges within about 30 iterations, with an L2 change below 1e-15.
- Every test strand decoded back to the original. The full test takes about 7.5 minutes on a laptop.

The report also sketches an error-correcting step: map a noisy strand to the most likely valid strand under the Markov chain. That step is not implemented here.

## Usage

Run every script **from the repository root**. `helper/helper.py` adds `helper/` to the import path relative to the current directory, and the scripts read and write the `.pkl` files there.

```sh
pip install -r requirements.txt

python estimate_DNA_stochastic.py    # Ctrl+C after enough samples -> DNA_stochastic.pkl
python estimate_DNA_entropy.py       # Ctrl+C after convergence    -> prints the entropy rate
python generate_encoder-decoder.py   # builds and tests the codes  -> DNA_encoder.pkl, DNA_decoder.pkl
```

The `.pkl` files in the repo are outputs from my runs. Unpickling can execute code, so only load pickles you generated or trust.

## Files

- `estimate_DNA_stochastic.py`: samples valid strands and estimates the transition matrix
- `estimate_DNA_entropy.py`: stationary distribution and entropy rate
- `generate_encoder-decoder.py`: builds and tests the state-dependent Huffman codes
- `helper/huffman_stuff.py`: Huffman tree construction and codewords
- `helper/helper.py`: Huffman code for one context's next-base distribution
- `helper/DNA_code_model.py`: code tree (DNAModel), encoder and decoder
- `calc_entropy.py`, `calc_expected_length.py`: partial sums of the entropy and expected length for φ₁
- `calc_entropy_phi2.py`: partial sums of the entropy for φ₂ (they keep growing)

The `calc_*.py` scripts print running totals until you stop them with Ctrl+C.
