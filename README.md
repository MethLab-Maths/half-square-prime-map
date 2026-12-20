# Half Square Prime Map

A mathematical and computational investigation of prime dynamics under the map

\[
T(p)=\operatorname{lpf}\left(\frac{p^2+1}{2}\right),
\]

where \(p\) is an odd prime and \(\operatorname{lpf}(n)\) denotes the least prime factor of \(n\).

This project belongs to **MethLab** an independent mathematical research organisation.

## 1. Mathematical Definition

Let \(\mathbb{P}_{\mathrm{odd}}\) denote the set of odd primes.

Define

\[
T:\mathbb{P}_{\mathrm{odd}}\to\mathbb{P}_{\mathrm{odd}}
\]

by

\[
T(p)=\operatorname{lpf}\left(\frac{p^2+1}{2}\right).
\]

Since every odd prime satisfies \(p^2\equiv1\pmod 8\), the expression
\((p^2+1)/2\) is an odd integer greater than one.

Therefore, its least prime factor is well defined.

## 2. Research Objectives

We aim to investigate:

- The existence and structure of cycles.
- The possible lengths of cycles.
- The behaviour of transient orbits.
- Arithmetic restrictions on consecutive primes in an orbit.
- The relationship between prime factorisation and orbit structure.
- Whether computational observations can lead to rigorous theorems.

## 3. Implementations

This project uses three programming languages:

| Language | Purpose |
|---|---|
| Python | Prototyping, experimentation and analysis |
| Rust | Efficient computational searches |
| C | Independent low-level implementation and benchmarking |

All implementations should be independently testable.

## 4. Research Methodology

1. Define the mathematical objects precisely.
2. Review existing mathematical literature.
3. Develop computational implementations.
4. Run reproducible experiments.
5. Formulate conjectures from observations.
6. Attempt rigorous proofs or counterexamples.
7. Document and publish verified findings.

## 5. Research Status

This repository is under active investigation.

Computational observations are not automatically mathematical discoveries. Conjectures are not theorems, and reproduced results are not claimed as original contributions.

The status of each result will be explicitly documented.

## 6. Repository Structure

- `theory/` — definitions, known results, conjectures and proofs.
- `src/` — Python, Rust and C implementations.
- `experiments/` — computational experiments.
- `data/` — datasets and their documentation.
- `paper/` — research manuscripts and references.
- `docs/` — research logs and project documentation.

## 7. Contribution Standards

All contributions should:

- Preserve mathematical correctness.
- Include reproducible computational procedures.
- Distinguish conjectures from proven statements.
- Cite existing mathematical work.
- Include tests for computational implementations.

## 8. Organisation

**MethLab ~ Mathematics. Experiments. Discoveries.**
