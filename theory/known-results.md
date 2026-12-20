# Known Results and Literature Review

## 1. Established Mathematical Facts

For every odd prime \(p\),

\[
p^2\equiv1\pmod8.
\]

Consequently,

\[
\frac{p^2+1}{2}
\]

is an odd integer greater than one.

Therefore, \(T(p)\) is well-defined and is an odd prime.

## 2. A Congruence Restriction

Let

\[
q=T(p).
\]

By definition,

\[
q\mid\frac{p^2+1}{2}.
\]

Since \(q\) is odd,

\[
p^2\equiv-1\pmod q.
\]

Thus, the multiplicative order of \(p\) modulo \(q\) is exactly four.

By Lagrange's theorem,

\[
4\mid q-1.
\]

Therefore,

\[
\boxed{T(p)\equiv1\pmod4}.
\]

## 3. Fixed Points

There are no fixed points.

Suppose that \(T(p)=p\). Then

\[
p\mid\frac{p^2+1}{2}.
\]

Since \(p\) is odd, this implies

\[
p\mid p^2+1.
\]

But this would imply \(p\mid1\), a contradiction.

Hence,

\[
\boxed{T(p)\neq p}
\]

for every odd prime \(p\).

## 4. Initial Examples

| p | (p² + 1)/2 | T(p) |
|---|---:|---:|
| 3 | 5 | 5 |
| 5 | 13 | 13 |
| 7 | 25 | 5 |
| 11 | 61 | 61 |
| 13 | 85 | 5 |
| 17 | 145 | 5 |

## 5. Literature Review Status

The literature review is incomplete.

Related mathematical topics to investigate include:

- Iterations involving polynomial expressions.
- Least-prime-factor functions.
- Prime factor dynamics.
- Arithmetic dynamical systems.
- Iterations involving \(n^2+1\).

No claim of originality is made for the map or its observed properties until the relevant literature has been examined.

## 6. Reference Policy

Every external result used in this project must be accompanied by:

- Author or authors.
- Title.
- Publication or repository.
- Year.
- DOI or stable URL, when available.
- A description of how the result relates to this project.
