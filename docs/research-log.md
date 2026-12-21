# Research Log

a dated record of work on the half square prime map: maths, experiments, code changes, results, limits and pending work.

computer results are observations, not proofs.

## 21 December 2026: Project Setup

### Work Done

* defined the half square prime map on the set of odd primes.
* wrote down the definition and the first list of research questions.
* proved the congruence restriction on the image.
* proved there are no fixed points.
* wrote the first python version and tests.
* chose python, rust and c as the three implementation languages.

### Definition

for every odd prime \(p\), define

\[
t(p)=\operatorname{lpf}\left(\frac{p^2+1}{2}\right),
\]

where \(\operatorname{lpf}(n)\) is the least prime factor of \(n\).

### Proven Results

**1. congruence restriction**

if \(q=t(p)\), then

\[
p^2+1\equiv 0\pmod q.
\]

so \(p\) has multiplicative order exactly four modulo \(q\), which gives

\[
q\equiv 1\pmod 4.
\]

every prime in the image of the map is therefore congruent to \(1\) modulo \(4\).

**2. no fixed points**

the map has no fixed points on the odd primes.

### Pending

* finish the literature review.
* write independent rust and c versions.
* study possible cycles and eventual convergence.
* formally certify the primality of large factors.

### Status

the basic maths and code are in place. no claim of originality is made for the definition or these elementary results until the literature review is done.

## 21 December 2026: Experiment 001, First Orbit Search

### Setup

* upper bound: 1,000
* starting values: all 167 odd primes \(p\leq 1000\)
* maximum iterations per orbit: 1,000
* implementation: python reference version

### Results

all 167 orbits resolved, none unresolved. every one reached the cycle

\[
5\rightarrow13\rightarrow5.
\]

transient lengths ranged from 0 to 5.

| transient length | starting primes |
|:---:|:---:|
| 0 | 2 |
| 1 | 100 |
| 2 | 34 |
| 3 | 15 |
| 4 | 12 |
| 5 | 4 |
| **total** | **167** |

this holds only for the tested range. it does not prove that every odd prime reaches this cycle.

### Reproduce

```bash
python -m experiments.orbit_search --limit 1000
```

## 21 December 2026: Experiment 002, Larger Orbit Search

### Setup

* upper bound: 10,000
* starting values: all 1,228 odd primes \(p\leq 10000\)
* maximum iterations per orbit: 1,000
* factorisation: custom miller rabin and pollard rho
* cycles stored in one standard form, so rotations are not counted twice

### Results

all 1,228 orbits resolved, none unresolved. every one reached the cycle

\[
5\rightarrow13\rightarrow5.
\]

the maximum transient length rose from 5 to 7.

| transient length | starting primes |
|:---:|:---:|
| 0 | 2 |
| 1 | 720 |
| 2 | 245 |
| 3 | 129 |
| 4 | 92 |
| 5 | 30 |
| 6 | 9 |
| 7 | 1 |
| **total** | **1,228** |

reported runtime was 3.295 seconds, with shell wall time of about 3.391 seconds.

### Limits

the code used deterministic miller rabin bases below \(2^{64}\) and probable prime testing above that. results involving larger numbers were not independently certified.

### Reproduce

```bash
python -m experiments.orbit_search --limit 10000
```

this version was later replaced because of speed problems in a larger search.

## 21 December 2026: Failed Attempt at Experiment 003

the goal was to search up to 100,000.

```bash
time python -m experiments.orbit_search --limit 100000
```

the run was stopped after about 1 hour 49 minutes. the traceback showed the time going into the custom pollard rho routine, which had no proper work limit. some hard composite inputs took far too long.

the custom code was judged unsuitable for larger runs and replaced with an established library. experiment 003 was not completed, so no results are claimed for 100,000.

## 21 December 2026: New Factorisation Method

### Changes

the custom factorisation was replaced with `factorint` from sympy, to make it faster and less likely to stall. the new code:

* keeps trial division as a reference method.
* still returns the least prime factor and caches results.
* counts inputs, records the largest one and tracks those at or above \(2^{64}\).
* checks that the factors multiply back to the input.
* checks each factor with `isprime` from sympy, and tracks checks on factors at or above \(2^{64}\).

for an input \(n\), the code verifies that

\[
n=\prod_{i=1}^{k}q_i^{e_i}
\]

and raises an arithmetic error if this fails.

### Benchmarks

| input | factorisation | runtime |
|:---:|:---:|:---:|
| \(1000003\times1000033\) | \(1000003\times1000033\) | 0.000194 s |
| \(1000000007\times1000000009\) | \(1000000007\times1000000009\) | 0.000187 s |
| \(1000000007^2\) | \(1000000007^2\) | 0.000066 s |

these cover only the chosen inputs and say nothing about arbitrary integers.

### Tests

all 11 existing tests passed.

```text
11 passed in 0.30s
```

## 21 December 2026: Experiment 001 Repeated

experiment 001 was run again with sympy and the new checks. the cycle and transient table matched the first run exactly: 167 of 167 orbits reached \(5\leftrightarrow13\), with maximum transient length 5. runtime was 0.347 seconds.

### Factorisation Audit

| measure | result |
|:---:|:---:|
| factorisation inputs | 371 |
| largest input | 1478377763350768865497751804719275901 |
| inputs at or above \(2^{64}\) | 4 |
| verified factorisations | 371 |
| primality checks on factors at or above \(2^{64}\) | 1 |

all factorisations passed both checks.

### Reproduce

```bash
python -m experiments.orbit_search --limit 1000
```

## 21 December 2026: Experiment 002 Repeated

the cycle and transient table matched the first run exactly: 1,228 of 1,228 orbits reached \(5\leftrightarrow13\), with maximum transient length 7. runtime fell from 3.295 to 1.979 seconds, though this was not a controlled benchmark.

### Factorisation Audit

| measure | result |
|:---:|:---:|
| factorisation inputs | 2,703 |
| largest input | 1320706689599485332114252551255126659803831018003001 |
| inputs at or above \(2^{64}\) | 34 |
| verified factorisations | 2,703 |
| primality checks on factors at or above \(2^{64}\) | 10 |

all factorisations passed both checks.

### Reproduce

```bash
python -m experiments.orbit_search --limit 10000
```

## Current Assessment

### Proven

1. every prime in the image of the map is congruent to \(1\pmod4\).
2. the map has no fixed points.

### Observed

1. every odd prime up to 10,000 reached the cycle \(5\leftrightarrow13\).
2. the longest transient seen was 7.
3. both experiments gave the same results after the factorisation change.

### Limits

* there is no proof that every odd prime reaches this cycle.
* the search up to 100,000 is incomplete.
* multiplying factors back together does not prove they are prime.
* the sympy primality test is deterministic below \(2^{64}\) and probable prime above it.
* large factors still need formal certification for fully certified results.
* the literature review is incomplete, so originality is not established.

## Pending Research

### Maths

* check whether \(5\leftrightarrow13\) is the only cycle.
* check whether every odd prime eventually enters it.
* search for other cycles and exceptional starting values.
* study bounds on transient length.
* find a theoretical explanation for the orbit behaviour.

### Computation

* add progress reporting, run limits and failure logging.
* look into formal primality certification.
* run a controlled search above 10,000.
* write independent rust and c versions and compare results.

### Research Integrity

* keep experiment commands reproducible.
* save raw outputs and code versions.
* keep observations separate from proven theorems.
* record limits and failed experiments.
* finish the literature review before claiming any discovery.

## Overall Status

**stage:** basic maths and computer exploration.

**done:** first proofs, python version, tests, two experiments, new factorisation method and repeat runs of both.

**not done:** certification of all large primality results, the 100,000 search, rust and c versions, and a proof of how all orbits behave.

no general convergence theorem or original discovery is claimed.
