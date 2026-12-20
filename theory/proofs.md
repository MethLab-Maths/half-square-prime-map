# Proven Results

This file contains mathematical statements for which a complete proof has been established.

## Theorem 1: Congruence Restriction on the Image

For every odd prime \(p\),

\[
T(p)\equiv1\pmod4.
\]

### Proof

Let

\[
q=T(p).
\]

Then \(q\) is an odd prime and

\[
q\mid\frac{p^2+1}{2}.
\]

Since \(q\) is odd, multiplication by 2 is invertible modulo \(q\). Hence

\[
p^2+1\equiv0\pmod q.
\]

Therefore,

\[
p^2\equiv-1\pmod q.
\]

It follows that

\[
p^4\equiv1\pmod q.
\]

The order of \(p\) modulo \(q\) is exactly four: it divides four but does not divide two.

The multiplicative group modulo \(q\) has order \(q-1\). By Lagrange's theorem, the order of an element divides the order of the group.

Thus,

\[
4\mid q-1.
\]

Therefore,

\[
\boxed{T(p)\equiv1\pmod4}.
\]

Q.E.D.

## Theorem 2: Absence of Fixed Points

For every odd prime \(p\),

\[
T(p)\neq p.
\]

### Proof

Suppose that \(T(p)=p\).

By the definition of \(T\),

\[
p\mid\frac{p^2+1}{2}.
\]

Since \(p\) is odd, this implies

\[
p\mid p^2+1.
\]

But \(p\mid p^2\), so this would imply

\[
p\mid1,
\]

which is impossible for a prime.

Therefore,

\[
\boxed{T(p)\neq p}.
\]

Q.E.D.

## Proof Status

The results above are elementary deductions from the definition of the map.

They are not claimed as original theorems of MethLab.
