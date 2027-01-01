# Finite checks

From the repository root run `python3 verification/check.py` with Python 3.10 or later and NumPy. The check reconstructs every signed harmonic from actual measurement probabilities through eleven clocks. Successful completion prints PASS. The [script](check.py) exercises small cases. See the [theorem](../science/results.md) for uniform guarantees.

## Hidden grids for one gate

Use `python3 verification/check_clock_floor.py` with NumPy. The [script](check_clock_floor.py) builds the Fourier measurements and the Bell outputs at a grid of input phases. It tests a single N+2-point grid and two shifted grids with N+1 points each. As a control it also averages the trace distances after revealing the shift. That operation gives a larger worst-case value. The [equality proof](../science/clock-floor.md) handles arbitrary decoders and the continuous range of phases.

```text
PASS: one clock gives 1/2 and 1/4. Opposite aliases cancel for N = 1 through 16.
```
