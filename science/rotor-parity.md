# The cost of simulating rotor parity

With r³ visits at 1/(2r²) turns, the logarithm of the exact signed cost grows as r³. A final parity test detects more coherence than the disjoint-loop test.

## What changes when the phase remembers the probes?

For a static unknown phase the same estimated angle and offset can serve all later slots. A rotor is different. Each early controlled shift changes the momentum that a subsequent wait reads. Here the angle is known, the rotor starts at momentum zero and each visit offers identity, a unit shift, a wait or either inverse. A signed term must be a complete physical processor with only classical memory across these visits. Its weight is fixed before the experiment.

A loop of r shifts, r waits and their respective inverses creates a maximally entangled pair when two independent plus qubits control the two types of operation. Repeating disjoint loops forces at least one factor of two in the absolute weight for each loop. But this tests only bipartite entanglement.

Instead, let n = r³ − r² fresh plus qubits each control a single shift. Keep them outside the simulator. Let one last plus qubit control all r² waits. Its X measurement gives the parity sign of the total shift. Multiply that sign by the Hermitian part of the coherence between the all-plus and all-minus strings of early qubits. In a physical classical-memory branch, conditioning on the full classical trajectory leaves a product across early qubits. Each off-diagonal entry has magnitude at most one half. The branch expectation therefore has magnitude at most 2⁻ⁿ.

The actual rotor preserves all pairs of strings of equal weight. The late sign cancels their alternating signs, giving the central binomial coefficient of order 2n divided by 4ⁿ. This decays only as the inverse square root of n. The ratio forces exponential signed cost.

For the upper bound, express a causal Choi operator as a sum of terms with a trace-annihilating last factor. Implement earlier factors as instrument successes. Two normalized processors differing only on all-success histories cancel every failure contribution. This gives an exponential upper bound with fixed weights. The declining witness signal leaves fixed-error simulation open.

## Proof and checks

The [full derivation in Quantum-Rotor-Memory](https://github.com/GoGoKo699/Quantum-Rotor-Memory/blob/0e7166d07659731c661279b523aec6fae9ac61e9/science/rotor-parity.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/tree/03e53a79cac32ddb3cb085494d0824e3636bf024/science) supplies the starting model here.

Run `python3 verification/check_rotor_parity.py` from the repository root to [check the finite example](../verification/check_rotor_parity.py). See the [guided application](../learning/README.md) and [overview](../README.md).
