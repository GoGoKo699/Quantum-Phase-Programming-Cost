# Programming phase gates from clock qubits · learning route

Use John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press (2018). Section references follow the [author’s 2018 manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Sections 1.1.3, 2.2 and 2.3 explain how a channel acts on operators and how measurement probabilities arise. Apply the trace norm to one off-diagonal mode, then apply the measurement rule to a finite phase grid. The remaining steps use circular Fourier inversion and convexity.

The first 10 steps develop the background. The remaining 20 connect the proof to the experiment. Each step uses the preceding one unless a different starting point is indicated. Read the [model and theorem](../science/results.md) before the second phase.

## Background and preliminaries

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M01 | What records time? | Track the relative phase of two amplitudes. | §2.1 |
| M02 | What changes across copies? | Group equal-weight strings into one vector. | §2.1 |
| M03 | Why normalize each weight? | Recover the binomial probabilities. | [Theorem](../science/results.md) |
| M04 | How does θ enter a density matrix? | Subtract basis charges. | [Theorem](../science/results.md) |
| M05 | What is a physical slot? | Extend a channel with an untouched reference. | §2.2 |
| M06 | What is a signed run? | Separate branch probability from score. | [Theorem](../science/results.md) |
| M07 | Why keep raw records? | Preserve linearity through conditioning. | §2.3 |
| M08 | Which operator measures an amplitude? | Use a matrix unit and its singular values. | §1.1.3 |
| M09 | Can a channel amplify it? | Dualize trace and operator norms. | §2.2 |
| M10 | What must the program reproduce? | Combine causality with every record. | [Theorem](../science/results.md) |

## Narrative and innovation

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M11 | Which experiment tests the edge? | Wire the slots in parallel. | [Theorem](../science/results.md) |
| M12 | Why test a nonstate? | Extend equality of maps by linearity. | [Theorem](../science/results.md) |
| M13 | What survives Fourier averaging? | Isolate a single shifted diagonal. | [Theorem](../science/results.md) |
| M14 | What gives its norm? | Identify orthogonal rows and columns. | [Theorem](../science/results.md) |
| M15 | When does the mode vanish? | Compare slot count and charge width. | [Theorem](../science/results.md) |
| M16 | How expensive is full width? | Multiply the extreme amplitudes. | [Theorem](../science/results.md) |
| M17 | Where is the crossover? | Standardize the shifted binomial. | [Theorem](../science/results.md) |
| M18 | Why are tails harmless? | Bound missing mass by Cauchy–Schwarz. | [Theorem](../science/results.md) |
| M19 | Can finitely many angles suffice? | Sum roots of unity. | [Proof](../science/offsets.md) |
| M20 | Why exceed N plus M? | Exclude aliased program terms. | [Proof](../science/offsets.md) |
| M21 | How are inverse multipliers encoded? | Reflect on a cycle of size 2M. | [Proof](../science/offsets.md) |
| M22 | What happens at the endpoints? | Identify the shared Nyquist coefficient. | [Proof](../science/offsets.md) |
| M23 | Why reuse one phase? | Preserve the complete adaptive polynomial. | [Proof](../science/offsets.md) |
| M24 | How does log concavity enter? | Order the Toeplitz minor products. | [Proof](../science/offsets.md) |
| M25 | What preserves the minor signs? | Apply Cauchy–Binet to convolution. | [Proof](../science/offsets.md) |
| M26 | Why translate by M? | Center a decreasing convex kernel. | [Proof](../science/offsets.md) |
| M27 | What makes each triangle positive in frequency? | Autocorrelate a block. | [Proof](../science/offsets.md) |
| M28 | Which signs saturate the bound? | Evaluate inversion at M. | [Proof](../science/offsets.md) |
| M29 | How does the two-clock case work? | Sum its four signed weights. | [Proof](../science/offsets.md) |
| M30 | What does optimality buy? | Compare coherent storage, score range and repetitions. | [Proof](../science/offsets.md) |

Compare the [literature](../references/README.md) with the [finite checks](../verification/README.md).

## Exact phase slots after loss

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.2–2.3 alongside the existing milestones. Feed a matrix unit across all slots and compare the surviving highest harmonic to the cost of the signed grid. Why must the same offset apply to the entire experiment?

[Work through the argument](../science/signed-loss.md).

## Applying the final milestone to [the cost of simulating rotor parity](../science/rotor-parity.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) (Cambridge, 2018) for separable states and bipartite entanglement. Bound the off-diagonal witness on a product branch and verify that unsuccessful histories cancel in the signed expansion. Compare your calculation with the [finite check](../verification/check_rotor_parity.py).

## Applying the first harmonic to a single physical gate

Return to M08–M10 and M19–M20 using John Watrous, *The Theory of Quantum Information* (Cambridge, 2018). Use [§§2.2–2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) to write the coherence produced by each possible classical message. Use [§3.3, Proposition 3.44](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) to bound the image of the first shifted diagonal of the clock, including an external reference.

For [one physical output](../science/clock-floor.md), try the smallest complete Fourier grid. Which pair of charges contributes the unwanted frequency? Check why a shared shift cancels that term when channels are averaged, then use the [Bell-pair calculation](../verification/check_clock_floor.py) to see what changes if the user learns the shift.
