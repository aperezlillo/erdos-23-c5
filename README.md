# Erdős #23 · Bipartization after a one-vertex extension of a pentagon-colourable graph

**aperezlillo · 27 December 2026 · Partial result for review**

[Read the argument](PROOF.md) · [Problem and prior submissions](https://erdosproblemaday.com/problem/23) · [Community status](https://github.com/teorth/erdosproblems/blob/9c09064096492e8d02dd03cc5cb7240816b99094/data/problems.yaml)

Erdős asks whether deleting at most m² edges always makes a triangle-free graph on 5m vertices bipartite. Here we require that some single vertex deletion leaves a graph admitting a homomorphism to the five-cycle. For this class we propose the following exact maximum of the minimum number of edge deletions, for every integer m ≥ 1.

| Order | Maximum in the class |
| --- | ---: |
| 5m, 5m + 1 | m² |
| 5m + 2 | m² + 1 if m ≥ 2, otherwise 1 |
| 5m + 3, 5m + 4 | m² + m |

The contribution proposed here is the **upper bound for the class**, across all residues. [Juan Beltran](https://erdosproblemaday.com/submission/jbpjxs) supplied the lower construction for 5m+2. The remaining examples use pentagon blow-ups. The unrestricted conjecture does not follow. For example, the restricted maxima at 14 and 19 are 6 and 12, below the unrestricted values 7 and 13 reported in Beltran's discussion of [A389646](https://oeis.org/A389646).

## Reproduce from this directory

Python 3.10+ and the standard library suffice for the main proof. All programs run offline and generate their own data. Run in a shell with diff.

```sh
set -e
python3 -I verify.py > actual.txt
diff -u results.txt actual.txt
python3 -m unittest -v
```

For the additional checks use a C++17 compiler. The first replays the upper bound by direct edge counts and a different partition. The second solves all weighted templates through order 26 exactly. Output columns in exact.txt are order, vectors, orbits and maximum.

```sh
set -e
c++ -O3 -std=c++17 replay.cpp -o replay
./replay > replay.actual
diff -u replay.txt replay.actual
c++ -O3 -std=c++17 exact.cpp -o exact
./exact > exact.actual
diff -u exact.txt exact.actual
```

## Context and disclosure

The [Ferudun preprint](https://arxiv.org/abs/2606.28041) was withdrawn. A [separate unrefereed candidate](https://github.com/khanukov/erdos23) addresses the unrestricted inequality. Neither is used. Even the full bound N²/25 would not by itself give the sharp integer maxima here, for example 24²/25 permits 23 while the proposed restricted maximum is 20. No priority claim is made.

OpenAI Codex (GPT-6 family, exact build unavailable) developed the argument and wrote and ran the programs in ChatGPT. A separate Codex reviewer received the draft without the author's verdict, audited it and wrote exact.cpp. Another agent searched for related work. The account holder directed the project. No independent human mathematical verification, peer review or Lean formalization is claimed.

Two further comparisons. [Erdős, Győri and Simonovits, as quoted in Theorem 3 of Balogh, Clemen and Lidický](https://arxiv.org/pdf/2103.14179) obtain domination by a pentagon blow-up under the hypothesis of at least N²/5 edges. Our vertex-deletion hypothesis allows sparser graphs. [Kapre, 15 December 2026](https://github.com/sarveshkapre/discoveries/blob/b067e4e49ab963ab3adc8597b0b9f63a414bfe2d/solves/triangle-free-cut-obstructions/paper.tex) studies the general problem through order 21 and cuts of Mycielski cycles. Our calculation allows arbitrary class multiplicities for the pentagon and its shadows, with a single apex.
