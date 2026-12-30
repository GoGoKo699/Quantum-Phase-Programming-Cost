# One phase estimate for every slot

Use Q equally spaced angles φ on the circle, with $`Q>N+M`$. On the program span measure the effects $`|v_\phi\rangle\langle v_\phi|/Q`$, where

```math
|v_\phi\rangle=\sum_{k=0}^N e^{ik\phi}|k\rangle .
```

Summing the roots of unity gives the identity. Extend arbitrarily off the span. Expanding the squared overlap and summing again gives $`\mathbb E e^{ij\phi}=B_{|j|}e^{ij\theta}`$ for all $`|j|\le M`$. The strict grid condition excludes a wrapped harmonic.

## Inverting all modes at once

For $`0\le j\le M`$ put $`c_j=1/B_j`$. On the circle of length 2M define $`f_j=c_{\min(j,2M-j)}`$ for representatives from 0 through 2M−1. Use signed weights

```math
w_l=\frac1{2M}\sum_{j=0}^{2M-1} f_j e^{-i\pi jl/M}.
```

Reflection makes them real. Fourier inversion says the signed average of $`\exp(ij(\phi+\pi l/M))`$ over l and the actual φ measurement equals $`\exp(ij\theta)`$ for every required mode, including both extreme modes. Every fixed record of an adaptive M-slot experiment is multilinear in its channel slots, each with modes 0, 1 and −1. Thus the single replacement angle works throughout the record. Linearity also allows summing records or measuring outputs later.

## Why their absolute sum is optimal

The zero-extended sequence $`a_k=\sqrt{p_k}`$ is log concave. The Toeplitz matrix with entries $`a_{i-j}`$ has nonnegative two-by-two minors. Indeed the diagonal product uses indices closer together with the same sum, and decreasing successive ratios give the inequality when the outer product is positive. Reflection preserves this property. Matrix multiplication convolves sequences and Cauchy–Binet preserves these minors, with finite sums at each entry. Hence the symmetric autocorrelation B is log concave, by its adjacent minors. It decreases away from zero. The reciprocals increase and are convex by the arithmetic-geometric mean inequality.

Translate f by M. Its values at circular distance j are $`g_j=c_{M-j}`$, decreasing convexly to 1. Write $`d_r=g_{r-1}-g_r`$ and set $`d_{M+1}=0`$. Summing differences gives

```math
g_j=1+\sum_{r=1}^M (d_r-d_{r+1})(r-j)_+ .
```

The triangular sequence at circular distance j is the circular autocorrelation of an indicator of r consecutive sites, even for r=M. Its Fourier transform is nonnegative. Translation therefore gives $`(-1)^lw_l\ge0`$. Evaluating the unshifted transform inversion at j=M proves $`\sum_l|w_l|=c_M`$.

Sample l with probability $`|w_l|/c_M`$, measure φ once, run every slot at the shifted angle, and score the final bounded observation with multiplier $`(-1)^l c_M`$. A unit-bounded real observation has second moment at most $`c_M^2`$. For N=M=2 the four weights are $`(5+2\sqrt2,-3,5-2\sqrt2,-3)/4`$. Their sum is one and absolute sum four. This price measures uniform signed range. It gives no lower bound of sixteen shots for a particular observable. The calculation assumes exact known measurements and rotations and does not price circuit synthesis.

[Model and theorem](results.md) · [Check the example](../verification/README.md) · [Overview](../README.md)
