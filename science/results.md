# The price of a missing harmonic

Let the input program be the pure state

```math
|\psi_\theta\rangle=\sum_{k=0}^N \sqrt{p_k}\,e^{ik\theta}|k\rangle .
```

The basis and probabilities are known. Assume contiguous support with positive endpoints and log concavity, meaning $`p_k^2\ge p_{k-1}p_{k+1}`$. For N identical clock qubits $`(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2`$, grouping strings of equal weight gives the normalized Dicke basis and $`p_k=2^{-N}\binom Nk`$. The ratio of successive probabilities decreases.

An experimenter requests M ordered uses of $`\mathrm{diag}(1,e^{i\theta})`$. They may interleave arbitrary instruments, store outputs and keep external references. A physical processor gets one program, no further access to θ, and must supply a causal channel at each slot. The processor may retain unrestricted memory. A signed simulation uses fixed real coefficients multiplying complete physical processors. It must reproduce every joint record and unnormalized output state for all θ. Conditional probabilities can then be obtained as ratios where defined. Coefficients sum to one by normalization.

## Exact theorem

For $`M\ge1`$ the least sum of absolute coefficients is

```math
\Gamma_M=B_M^{-1},\qquad
B_j=\sum_{k=0}^{N-j}\sqrt{p_k p_{k+j}}.
```

An empty overlap means impossibility. A protocol using just classical memory after measuring the program attains every finite value.

## A lower bound for all processors

Connect the slots to separate wires for parallel use. A physical choice now defines a channel on the program and data together. Exactness on states extends by linearity to the data matrix unit $`|1^M\rangle\langle0^M|`$. The ideal output is this unit times $`e^{iM\theta}`$. Extract the Mth Fourier coefficient by averaging against the conjugate phase. Its trace norm is one.

In the program density matrix the corresponding coefficient is

```math
S_M=\sum_k\sqrt{p_kp_{k+M}}\,|k+M\rangle\langle k|.
```

Its nonzero rows and columns do not repeat, so its trace norm is $`B_M`$. Tensoring with the data matrix unit preserves that norm. Even on a non-Hermitian matrix, a channel contracts trace norm. Its adjoint is a compression of the input observable tensored with identity and hence contracts operator norm. Use trace duality. The triangle inequality now gives $`1\le\Gamma_M B_M`$. This lower bound needs no log concavity.

With fair clocks, $`B_N=2^{-N}`$. If $`M/\sqrt N\to c`$ finite, standardize k by subtracting N/2 and dividing by √N/2. Stirling's formula gives convergence of the rescaled mass function to the normal density uniformly on compact intervals. Its shift tends to 2c. The tail of the overlap outside such an interval is at most the square root of the unshifted tail probability by Cauchy–Schwarz. Thus the limit is the overlap of the two square-root Gaussian densities, $`\exp(-c^2/2)`$ by completing the square.

Continue to [One phase estimate for every slot](offsets.md). See the [sources and comparisons](../references/README.md).
