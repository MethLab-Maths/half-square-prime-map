# Research Log

Chronological record of research activity for the Half Square Prime Map project.

## 2026-12-21 ~ Project Foundation

### Work Completed

- Defined the half square prime map.
- Established the domain as the set of odd primes.
- Documented the mathematical definition.
- Established an initial research question register.
- Proved the congruence restriction on the image.
- Proved the absence of fixed points.
- Defined the three implementation environments: Python, Rust and C.

### Current Mathematical Results

1. Every image prime is congruent to 1 modulo 4.
2. The map has no fixed points.

### Pending Work

- Complete the literature review.
- Implement a reference Python version.
- Develop independent Rust and C implementations.
- Establish automated test cases.
- Run reproducible computational experiments.
- Investigate possible cycle structures.

### Research Status

Foundational stage. No new computational findings are claimed in this entry.

## 2026-12-21 ~ Experiment 001: Initial Orbit Search

### Experiment Setup

- **Upper bound:** 1,000
- **Starting values:** All odd primes \(p \leq 1000\)
- **Number of starting primes:** 167
- **Method:** Python implementation of the half-square prime map.

### Results

- All 167 tested starting primes reached the cycle \(5 \rightarrow 13 \rightarrow 5\).
- Maximum observed transient length: 5.
- Minimum observed transient length: 0.

### Transient Length Distribution

| Transient length | Starting primes |
|---|---:|
| 0 | 2 |
| 1 | 100 |
| 2 | 34 |
| 3 | 15 |
| 4 | 12 |
| 5 | 4 |

### Interpretation

All tested starting primes reached the same two-cycle.

This is a computational observation limited to the tested range. It does not prove that every odd prime eventually reaches this cycle.

### Reproducibility

Command executed:

```bash
python -m experiments.orbit_search --limit 1000
```

### Research Status

Initial computational experiment completed successfully. Further experiments at larger bounds are pending.

## 2026-12-21 ~ Experiment 002: Extended Orbit Search

### Experiment Setup

- **Upper bound:** 10,000
- **Starting values:** All odd primes \(p \leq 10,000\)
- **Number of starting primes:** 1,228
- **Maximum iterations per orbit:** 1,000
- **Factorisation:** Miller Rabin and Pollard's Rho
- **Cycle representation:** Canonicalised to avoid counting rotations separately.

### Results

- 1,228 starting primes examined.
- 1,228 orbits resolved within the iteration limit.
- 0 unresolved orbits.
- All resolved orbits reached the cycle \(5 \rightarrow 13 \rightarrow 5\).
- Maximum observed transient length: 7.

### Transient Length Distribution

| Transient length | Starting primes |
|---|---:|
| 0 | 2 |
| 1 | 720 |
| 2 | 245 |
| 3 | 129 |
| 4 | 92 |
| 5 | 30 |
| 6 | 9 |
| 7 | 1 |
| **Total** | **1,228** |

### Performance

- Reported experiment runtime: 3.295 seconds.
- Shell reported wall time: approximately 3.391 seconds.

### Interpretation

The experiment extends the observed convergence to the cycle \(5 \leftrightarrow 13\) from the initial search bound of 1,000 to 10,000.

The maximum observed transient length increased from 5 to 7.

These findings are computational observations and do not establish eventual convergence for every odd prime.

### Computational Limitations

The implementation uses deterministic Miller Rabin bases for integers below \(2^{64}\). For larger integers, its primality classification is probabilistic.

Consequently, results involving integers above this threshold have not yet been independently certified.

### Reproducibility

```bash
python -m experiments.orbit_search --limit 10000
```

**Status:** Completed computational experiment; independent factorisation certification pending.
