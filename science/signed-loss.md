# Exact signed phase gates after flagged loss

Use N parallel calls to diag(1, exp(iθ)), each followed independently by erasure to a flagged vacuum with probability 1/2. The input may use noiseless ancillas. Later supply M ideal slots at the same angle to an arbitrary adaptive experiment. Fixed real coefficients multiply complete physical processors, with each processor allowed its own probe and coherent storage. Require exact equality of all unnormalized records and outputs for every θ, including with a reference.

**Theorem.** If M/√N tends to a fixed c > 0, the minimum total absolute coefficient tends to exp(c²/2). For M = ⌊√N⌋ this gives √e. A single phase measurement followed by one signed offset shared across all slots suffices. The cost counts absolute weight, with exact known controls and unrestricted computation.

The [count tag for lossy conversion](https://github.com/GoGoKo699/Lossy-Phase-Conversion/blob/7865dbac1847da98a9440731f1fc782ca890c475/science/extraction.md) resolves the physical loss branches. The [clock offset construction](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/48f3ca320adbb823df5d8cb730acbc3f12b55252/science/offsets.md) inverts the resulting phase moments. Approximate clock extraction alone would leave an error, and a mixture of branch overlaps needs a new convexity argument.

## Which harmonic survives?

Write a purified probe as a sum of normalized weight-k components with real nonnegative amplitudes a(k). Define b(n,u) = 2⁻ⁿ binom(n,u), extended by zero, and set

    v(k; u,v) = √[b(k,u) b(N−k,v)]
    X(k) = a(k) v(k)
    B(h) = Σ_k ⟨X(k),X(k+h)⟩.

Here v(k) is a vector over pairs of loss counts. Extend X by zero. For h ≥ 0, the trace norm of the coefficient of exp(ihθ) in the available state is at most B(h).

Indeed, refine the erased system mathematically into the erased positions and their computational string. Each cross term between k and k+h is a sum of outer products of surviving vectors with the same refined record. Its norm is bounded by the sum of products of their lengths. Group by erased ones u and zeros v and use Cauchy–Schwarz. For any weight-k input the probability of those counts is b(k,u)b(N−k,v), since the count effect is diagonal and constant on that weight space. This proves the bound without giving the receiver any erased string.

Equality holds for the superposition of normalized Dicke states with an orthogonal weight tag k. With the mask known, subtract the surviving weight coherently from the tag to read u, and infer v. Conditional on mask and counts the surviving Dicke vectors with their tags form a pure superposition over k. At fixed counts the masks are equiprobable independently of k by permutation symmetry. The h-mode shifts each k to k+h, with disjoint rows and columns. Summing its singular values over all records gives exactly B(h).

For each k the overlap of v(k) and v(k+h) is bounded by tilting their squared probabilities by exp(t(u−v)) and its reciprocal before Cauchy–Schwarz. The result is

    exp(−th/2) cosh(t/2)^N ≤ exp(−th/2 + Nt²/8).

Set t = 2h/N. Since Σ a(k)a(k+h) ≤ 1, we have B(h) ≤ exp(−h²/(2N)). Feed the slots on separate wires and test the matrix unit from the all-zero to the all-one string. Linearity extends equality on states to this unit. Its ideal M-mode has trace norm one. Physical postprocessing contracts trace norm even for this non-Hermitian input, by operator norm contraction of the adjoint via isometric dilation and trace duality. Thus absolute weight at least exp(M²/(2N)) is necessary even with coherent storage.

## Why one offset distribution works

Take a(k) proportional to (1−x²)³ for |x| ≤ 1, zero elsewhere, with x = (k−N/2)/N^(3/4). On each resolved branch, use the phase effects formed from the outer products of vectors with entries exp(ikφ), divided by Q, at Q equally spaced angles with Q > N+M. The branch basis consists of the surviving tagged Dicke vectors. Extend the measurement arbitrarily on its unused complement. Summing roots of unity gives

    E exp(ihφ) = B(h) exp(ihθ)     for |h| ≤ M.

For sufficiently large N, the reciprocal sequence C(h) = 1/B(h) is increasing and convex on 0 through M, as proved below. Reflect C to a period of length 2M by setting f(j) = C(min(j,2M−j)) for 0 ≤ j < 2M. Use fixed signed coefficients

    w(l) = Σ_j f(j) exp(−iπjl/M) / (2M),    0 ≤ l < 2M.

Reflection makes these real. For choice l, use φ+πl/M throughout. Fourier inversion matches every required mode exactly. Each adaptive record is multilinear in the slots, hence contains only those modes. The *same* coefficients work after averaging over all masks, with no postselection.

Translating f by M gives the decreasing convex function C(M−j) of circular distance j. It is a nonnegative combination of a constant and the tents max(r−j,0), 1 ≤ r ≤ M, by taking successive differences of the nonnegative drops and appending a final drop zero. Each tent is the circular autocorrelation of r consecutive ones. Its transform is nonnegative. Undoing the translation shows (−1)^l w(l) ≥ 0. Thus Σ |w(l)| = C(M) exactly, the lower bound for this particular probe.

## Convexity after combining records

Put δ = 1/√N. Uniformly on bounded intervals of s = hδ,

    B(h) → F(s) = exp(−s²/2).

To see this, k/N tends uniformly to 1/2 on the support. The overlap of the square roots of fair binomial masses of sizes k and k+h tends to exp(−s²/4). Indeed the means differ by h/2 and both variances divided by N tend to 1/8. Stirling's formula on bounded standardized intervals gives the Gaussian integral, with the tails bounded by Cauchy–Schwarz and Chebyshev. The second binomial gives the same factor. The autocorrelation of a tends to one because h/N^(3/4) tends to zero. These arguments apply along every convergent sequence of scaled shifts, giving uniformity by compactness.

Convergence of values alone would leave a gap. Write Δ for a forward difference of one lattice site. In the square-sum norm over k and both counts,

    ‖X‖ = 1,     ‖ΔX‖ = O(δ),     ‖Δ²X‖ = O(δ²).

Here are details. For y(n) with entries √b(n,u), the ratio y(n−1)/y(n) equals √[2(n−u)/n] on the support of y(n). Its deviation from one has root mean square O(n^(−1/2)) under b(n). On u ≤ 3n/4 the analogous ratio for n−1 differs from the first by O(1/n). Consequently the second backward difference divided by y(n) is the square of the first ratio's deviation plus O(1/n). Its root mean square is O(1/n) by the fourth centered moment of a fair binomial, O(n²). On the excluded exponentially small tail all three amplitudes divided by y(n) are bounded, using zero extension. Apply these bounds to the tensor factors of v(k) in the central window. The normalized smooth envelope has difference norms O(N^(−3j/4)) for j = 1,2, by bounded derivatives and support size. The product difference rule proves the estimates.

Move one difference to the other factor of the autocorrelation by reindexing. Cauchy–Schwarz now bounds |ΔʲB| by O(δʲ) for j = 1,2,3, splitting three differences as one and two. Thus the linear interpolants of B, ΔB/δ and Δ²B/δ² are uniformly bounded and equicontinuous on compact scaled intervals. Any subsequential uniform limits are F, F′ and F″ by telescoping and taking Riemann sums. Since F stays positive there, the reciprocal has the corresponding difference limits by the quotient rule. In particular

    Δ²C/δ² → (1+s²) exp(s²/2) > 0.

Symmetry gives increase from zero. This proves the required eventual convexity and C(M) → exp(c²/2). The proof makes no finite-N optimal-probe claim.

For comparison, [Kołodyński and Demkowicz-Dobrzański](https://arxiv.org/abs/1006.0734) study phase estimation under loss. Here the quantity controlled is an exact family of harmonics with a common signed cost. For channels and measurements see [Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), §§2.2–2.3.

Run `python3 verification/check_signed_loss.py` from the repository root for the [companion checks](../verification/check_signed_loss.py).

[Overview](../README.md)
