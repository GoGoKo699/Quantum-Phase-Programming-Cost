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

## One physical gate with a limited message

For one later data qubit, let M count classical messages from the clock holder to the processor. Every run produces an output with no signed weights. The best unrestricted worst-case half-diamond error is half of one minus the overlap of the square roots of the binomial law and its one-step shift. **N+2 messages** attain it without a shared seed and **N+1** with one hidden fair bit. Both counts are minimal. For N = 1 and two messages, the bit cuts the error from 1/2 to 1/4.

The equality case forces a regular phase grid at N+1 messages. Two offset grids cancel its extra frequency. [Collective-Phase-Programming](https://github.com/GoGoKo699/Collective-Phase-Programming) uses interpolation and a bound on orthogonal columns to show that matching the leading error 1/(4N) needs exactly the regime M/√N tending to infinity.

[Finite threshold and proof](science/clock-floor.md) · [Finite check](verification/check_clock_floor.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
