# Programming phase gates from clock qubits

Can we measure an entire clock before the data arrive and still reproduce an adaptive quantum experiment? **Yes, if the experiment can be repeated and its outcomes given signed weights.** This achieves the best possible total absolute weight even among processors that keep the clock coherent.

The program consists of N identical equatorial qubits with unknown phase θ. Each target gate multiplies the excited amplitude by exp(iθ). A single phase measurement and one random offset supply the same replacement angle for every slot. The optimal cost for M slots is the reciprocal overlap of the square roots of a fair binomial distribution and its M-step shift.

| Slots | Minimum absolute weight |
|---|---|
| One from one clock | 2 |
| M divided by √N tends to a fixed c | Tends to exp(c²/2) |
| M = N | 2ᴺ |
| M greater than N | Impossible |

The weighted average gives exact statistics for an arbitrary input, including an entangled input. Individual runs implement ordinary gates at estimated angles. Large weights can make repetitions expensive.

## [The cost of simulating rotor parity](science/rotor-parity.md)

With r³ visits at 1/(2r²) turns, the logarithm of the exact signed cost grows as r³. A final parity test detects more coherence than the disjoint-loop test. The [joint analysis](science/rotor-parity.md) connects this model with [Quantum-Rotor-Memory](https://github.com/GoGoKo699/Quantum-Rotor-Memory).

## Read and reproduce

[Model and theorem](science/results.md) · [One phase estimate for every slot](science/offsets.md) · [Related work](references/README.md) · [30 milestones](learning/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` from the repository root. The check reconstructs every signed harmonic from actual measurement probabilities through eleven clocks. See [verification](verification/README.md) for requirements.

## Exact phase slots after loss

With N flagged calls of survival 1/2 and ⌊√N⌋ later adaptive slots, the minimum absolute weight tends to √e, even with coherent storage.

The highest harmonic tests signed simulation and the offset grid restores the lower modes. See also [Lossy-Phase-Conversion](https://github.com/GoGoKo699/Lossy-Phase-Conversion). A Dicke weight tag resolves loss counts without giving the receiver erased strings.

[Result and argument](science/signed-loss.md) · [Reproducible checks](verification/check_signed_loss.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
