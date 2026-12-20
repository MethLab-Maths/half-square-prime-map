# Mathematical Definitions

## 1. Odd Prime

An odd prime is a prime number greater than 2.

Let

\[
\mathbb{P}_{\mathrm{odd}}
=
\{3,5,7,11,13,\ldots\}.
\]

## 2. Least Prime Factor

For an integer \(n>1\), define

\[
\operatorname{lpf}(n)
\]

to be the smallest prime dividing \(n\).

For example,

\[
\operatorname{lpf}(45)=3.
\]

## 3. Half Square Prime Map

Define

\[
T(p)=\operatorname{lpf}\left(\frac{p^2+1}{2}\right)
\]

for every \(p\in\mathbb{P}_{\mathrm{odd}}\).

The map sends odd primes to odd primes.

## 4. Orbit

Given an initial odd prime \(p_0\), define its orbit recursively by

\[
p_{n+1}=T(p_n).
\]

Thus, the orbit is

\[
p_0,p_1,p_2,\ldots
\]

where every term is an odd prime.

## 5. Cycle

A cycle of length \(k\) is a sequence of distinct primes

\[
p_0,p_1,\ldots,p_{k-1}
\]

such that

\[
T(p_i)=p_{i+1}
\]

for \(0\leq i<k-1\), and

\[
T(p_{k-1})=p_0.
\]

## 6. Transient Length

For an orbit that eventually enters a cycle its transient length is the number of iterations before its first entry into that cycle.

## 7. Open Questions

- Does every orbit eventually enter a cycle?
- Can cycles of arbitrarily large length exist?
- Are there restrictions on possible cycle lengths?
- Can transient lengths be arbitrarily large?
