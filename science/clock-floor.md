# One physical phase gate from a finite message

A controller receives N ≥ 1 identical equatorial qubits with unknown phase θ and sends one of M classical messages. Only afterwards does a processor receive the data qubit. It may apply any quantum channel specified by the message and a shared seed. The seed is independent of phase and data. No quantum system or prior entanglement connects the two parties. Average over the hidden seed, measurement results and private randomization before taking the worst over θ of half the diamond distance from the gate diag(1, exp(iθ)). Every run must produce a physical output. There are no signed weights or discarded runs.

For the [binomial clock](results.md) define

```math
p_k=2^{-N}\binom Nk,\qquad
B=\sum\nolimits_{k=0}^{N-1}\sqrt{p_k p_{k+1}},\qquad
E_0=\frac{1-B}{2}.
```

Even a processor holding the full quantum clock cannot beat error E₀. The **smallest message alphabet attaining it** is N+2 without a shared seed and N+1 with a fair shared bit. Even unlimited shared randomness cannot reduce it further.

## Test a single coherence

For the actual channel Λ at angle θ let y(θ) be the 1,0 entry of the output on the matrix unit with its one in position 1,0. Use the normalized Bell state on data and reference. The difference of the two output states has an off-diagonal entry between 11 and 00 equal to half the difference of the two coherence multipliers. Testing the Hermitian off-diagonal observable of norm one with matching phase gives

```math
E\ \ge\ \tfrac12\sup_\theta|e^{i\theta}-y(\theta)|
\ \ge\ \tfrac12(1-\mathrm{Re}\,\widehat y_1).
```

Here the hat extracts the coefficient of exp(iθ) by uniform integration. For a mixture of phase rotations the first bound is an equality. The difference map removes the diagonal and multiplies the two coherences by conjugate factors. Diagonal removal is half the difference of identity and conjugation by Z, with diamond norm one. An output rotation supplies the phase of the multiplier.

The first Fourier coefficient of the program is a weighted shift with trace norm B. Tensor it with the data matrix unit. Any physical processor on clock and data contracts trace norm, also on this non-Hermitian input, by [channel duality](results.md). A matrix entry is bounded by trace norm, so the real coefficient is at most B. Conversely the [finite phase measurement](offsets.md) on N+2 angles followed by the measured rotation gives y(θ) = B exp(iθ) exactly.

## What equality forces on every seed

On the symmetric clock span with charge basis k = 0 through N, fix one seed. Combine the controller's operations into measurement effects Fⱼ for the messages, and let cⱼ be the output coherence of the jth decoder on the same data matrix unit. Each has modulus at most one by trace norm contraction. Define

```math
v_{jk}=\sqrt{F_j}|k\rangle,\qquad
v_k=\bigoplus\nolimits_j v_{jk},\qquad
a_j=\sum\nolimits_{k=0}^{N-1}\sqrt{p_kp_{k+1}}\,
\langle v_{jk},v_{j,k+1}\rangle .
```

The columns vₖ are orthonormal because the effects sum to identity. The coefficient for this seed is the sum of cⱼaⱼ. Choose unit phases zⱼ so that zⱼaⱼ = |aⱼ|. Let D act by zⱼ on block j and put uₖ = Dᵏvₖ. Expanding squared distances gives

```math
B-\mathrm{Re}\,\widehat y_{1,\mathrm{seed}}
\ \ge\ B-\sum\nolimits_j |a_j|
=\tfrac12\sum\nolimits_{k=0}^{N-1}\sqrt{p_k p_{k+1}}\,
\|u_{k+1}-u_k\|^2 .
```

Attaining E₀ forces equality after averaging, hence a zero deficit for almost every seed. All adjacent weights are positive. Every adjusted column must equal u₀. In particular all original columns lie in the span of the M separate blocks of v₀. Their orthonormality requires M ≥ N+1.

For M = N+1, let rⱼ be the squared norm of block j of v₀. Each aⱼ equals B rⱼ times the conjugate of zⱼ. The square matrix with entries √rⱼ times zⱼ raised to power −k has orthonormal columns. Its rows are therefore orthonormal. Each rⱼ equals 1/(N+1), and summing the geometric series for different rows forces their phase ratios to be distinct from one and to be (N+1)st roots of unity. In particular every aⱼ is nonzero, so equality requires cⱼ = zⱼ. This conclusion concerns the tested coherence and needs no assumption of unitary decoding.

## The extra frequency

Write zⱼ = exp(iφⱼ) where the φⱼ form the regular (N+1)-point grid starting at α. The forced probability of j is the squared modulus of the sum over k of √pₖ exp(ik(θ−φⱼ)), divided by N+1. Multiplying by zⱼ and summing gives

```math
y_\alpha(\theta)=B e^{i\theta}+2^{-N}e^{i(N+1)\alpha-iN\theta}.
```

Indeed the only charge differences congruent to one modulo N+1 are 1 and −N. The latter term comes from the two endpoint amplitudes. Without a shared seed some θ makes this term point directly against the target, so equality fails. For the upper bound choose the two grid origins 0 and π/(N+1) with equal probability. Both grids define complete measurements. The processor rotates by the reported grid angle. Their unwanted terms cancel. Revealing the seed to the output user would invalidate this averaging argument.

For a fixed finite alphabet the infimum is attained. Measurements and channels form compact sets in finite dimension, and unrestricted sharing takes their compact convex hull in the finite space of channel Fourier coefficients. Worst-case distance is continuous there.

At N = 1, M = 2 with no common seed all attainable y(θ) for any fixed strategy lie on a line segment. A unit circle point at perpendicular distance at least one from its line gives error at least 1/2. Complete dephasing attains 1/2. The two shifted grids give 1/4.

The [message threshold in Collective-Phase-Programming](https://github.com/GoGoKo699/Collective-Phase-Programming/blob/main/science/clock-alphabet.md) uses the same deficit quantitatively. It combines interpolation of the measured angle with an orthogonality bound to show why matching the leading error can require far fewer messages than exact attainment.

[Finite checks](../verification/check_clock_floor.py) · [Learning route](../learning/README.md) · [Overview](../README.md)
