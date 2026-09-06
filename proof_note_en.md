# A085260 ratio-determined insertion sequence: proof of the conjectured recurrence

**Date:** 2026-09-06

## Status

This note gives a self-contained proof draft for the ratio-determined insertion sequence (RDIS) with

$$
k=0.0833344=\frac{13021}{156250}.
$$

At the time of this note, OEIS A085260 still warns that the displayed recurrence appears to be based on a conjecture that is apparently unproved. The argument below proves the recurrence directly from the original insertion rule and also gives an exact interval of parameters producing the same recurrence.

This note does **not** claim that a complete novelty search has been finished. It has not yet been peer reviewed or formally verified in Lean or another proof assistant.

## 1. Original insertion rule

Fix a real number `0 < k <= 1`. Start with

$$
S_0=(1,1).
$$

At each round, inspect every adjacent pair `(x,y)` in the old sequence simultaneously:

- if $x\ge ky$, insert $x+y$ between them;
- if $x\lt ky$, do not insert anything.

Newly inserted terms do not participate again until the next round.

Call a gap `(x,y)` **stable** when $x\lt ky$. Once a stable gap appears, nothing will ever be inserted inside that gap.

We consider the stable-prefix limit: for every fixed `N`, the first `N` terms eventually stop changing. We will obtain these stable terms constructively.

Set

$$
\alpha=\frac1k.
$$

## 2. Ordered insertion tree and the successor-leaf lemma

Represent every active gap `(x,y)` as a node. When it is expanded, insertion of `x+y` creates the ordered children

$$
(x,x+y),\qquad (x+y,y).
$$

A stable gap is a leaf. The original simultaneous process expands this ordered binary tree level by level. Therefore every finite-depth node appears after finitely many rounds, and a finite ordered list of stable leaves determines a prefix that is eventually fixed.

The following observation is the structural step used later.

### Successor-leaf lemma

Suppose a stable leaf has endpoints `(u,v)` and was reached by repeatedly taking left children from some active node. Then its immediate next stable leaf in left-to-right order is obtained by taking the right sibling of `(u,v)` and then repeatedly taking left children until a stable gap is reached.

Indeed, if `(u,v)` is the stable left child of its parent, then the parent must be

$$
(u,v-u),
$$

and the right sibling is

$$
(v,v-u).
$$

There are no leaves between the terminal left descendant and the leftmost leaf of that right sibling subtree. Repeating this step therefore enumerates stable leaves in order. Every step follows a finite ancestor/descendant path, so each enumerated leaf appears after finitely many rounds in the simultaneous process.

The first stable leaf is reached from `(1,1)` by taking left children, and every new stable leaf constructed by this rule is again reached as the terminal point of a left-child descent. Thus the lemma applies inductively to the entire stable prefix.

## 3. Exact nonlinear recurrence derived from the insertion rule

Let the stable-prefix sequence be

$$
a_1,a_2,a_3,\ldots.
$$

### 3.1 The first two terms

Along the far-left branch, the gaps are

$$
(1,1),(1,2),(1,3),\ldots.
$$

The first stable one is the first `(1,t)` with

$$
1\lt kt,
$$

i.e. $t\gt \alpha$. Hence

$$
\boxed{a_1=1,\qquad a_2=\lfloor\alpha\rfloor+1.}
$$

The strict inequality matters: equality still triggers an insertion.

### 3.2 Successive terms

Assume the current stable gap is

$$
(a_{n-1},a_n).
$$

By the successor-leaf lemma, its parent is

$$
(a_{n-1},a_n-a_{n-1}),
$$

so the right sibling from which the next leaf search begins is

$$
(a_n,a_n-a_{n-1}).
$$

This sibling is active, since

$$
a_n\gt a_n-a_{n-1}\gt 0
$$

and `k <= 1`.

Repeatedly taking left children keeps the left endpoint equal to $a_n$ and increases the right endpoint by $a_n$. The successive candidate right endpoints are therefore

$$
a_n-a_{n-1},\quad 2a_n-a_{n-1},\quad 3a_n-a_{n-1},\ldots.
$$

Let the first stable candidate be

$$
a_{n+1}=(j+1)a_n-a_{n-1}.
$$

The previous candidate is still active while this one is stable, so

$$
ja_n-a_{n-1}\le \alpha a_n
\lt  (j+1)a_n-a_{n-1}.
$$

Dividing by $a_n\gt 0$ gives

$$
j\le \alpha+\frac{a_{n-1}}{a_n}\lt j+1.
$$

Therefore

$$
j=\left\lfloor\alpha+\frac{a_{n-1}}{a_n}\right\rfloor,
$$

and hence

$$
\boxed{
a_{n+1}=\left(1+\left\lfloor\frac1k+\frac{a_{n-1}}{a_n}\right\rfloor\right)a_n-a_{n-1}.
}
\tag{1}
$$

This formula is derived from the original insertion rule; it does not assume the conjectured linear recurrence.

The candidate right endpoints strictly increase, so a stable candidate is reached after finitely many additions. Thus the ordered construction continues indefinitely and simultaneously establishes existence of every finite stable prefix.

## 4. Proof for A085260

For

$$
k=\frac{13021}{156250},
$$

we have

$$
\frac1{12}\lt k\le\frac{13}{155}.
$$

Indeed,

$$
12\cdot13021=156252\gt 156250
$$

and

$$
155\cdot13021=2018255\lt 2031250=13\cdot156250.
$$

Therefore

$$
\frac{155}{13}\le\alpha\lt 12.
$$

In particular `11 < alpha < 12`, so (1) gives

$$
a_1=1,\qquad a_2=12.
$$

Define

$$
r_n=\frac{a_{n-1}}{a_n}\qquad(n\ge2).
$$

We prove the invariant interval

$$
\boxed{\frac1{13}\lt r_n\le\frac1{12}.}
\tag{2}
$$

For `n=2`, $r_2=1/12$, so (2) holds. Assume (2) holds at step `n`. Then

$$
\alpha+r_n\gt{}
\frac{155}{13}+\frac1{13}=12,
$$

while

$$
\alpha+r_n\lt 12+\frac1{12}\lt 13.
$$

Hence

$$
\left\lfloor\alpha+r_n\right\rfloor=12.
$$

Substitution into (1) yields

$$
\boxed{a_{n+1}=13a_n-a_{n-1}.}
$$

The new ratio is

$$
r_{n+1}=\frac{a_n}{a_{n+1}}=\frac1{13-r_n}.
$$

Since $0\lt r_n\le1/12$,

$$
\frac1{13}\lt r_{n+1}
\le\frac1{13-1/12}
=\frac{12}{155}
\lt \frac1{12}.
$$

Thus (2) is preserved. Induction proves

$$
\boxed{a_{n+1}=13a_n-a_{n-1}\quad\text{for all }n\ge2.}
$$

This is not circular: the invariant determines the next floor coefficient in the insertion-derived recurrence (1), and only then is the next ratio shown to remain in the invariant interval.

## 5. Exact parameter interval for the constant-coefficient branch

The rational bound `13/155` used above is convenient but not optimal.

Let `m >= 2` be an integer and define

$$
\rho_m=\frac{m+1-\sqrt{(m+1)^2-4}}2.
$$

Then $\rho_m$ is the small fixed point of

$$
f(r)=\frac1{m+1-r}.
$$

### Theorem

The RDIS has

$$
a_1=1,\qquad a_2=m,
$$

and

$$
a_{n+1}=(m+1)a_n-a_{n-1}\qquad(n\ge2)
$$

if and only if

$$
\boxed{\frac1m\lt k\le\frac1{m-\rho_m}.}
\tag{3}
$$

### Sufficiency

Condition (3) is equivalent to

$$
m-\rho_m\le\alpha\lt m.
$$

Thus $a_2=m$ and $r_2=1/m$. We prove

$$
\rho_m\lt r_n\le\frac1m.
$$

If it holds at step `n`, then

$$
m\lt \alpha+r_n\lt m+\frac1m\lt m+1,
$$

so the floor in (1) is `m`, giving the claimed coefficient `m+1`.

Moreover,

$$
r_{n+1}=f(r_n)=\frac1{m+1-r_n}.
$$

The map `f` is strictly increasing, $f(\rho_m)=\rho_m$, and

$$
f(1/m)=\frac{m}{m^2+m-1}\lt \frac1m.
$$

Hence the interval is invariant and the recurrence holds for every `n`.

### Necessity

Conversely, suppose the insertion process has `a_2=m` and the stated recurrence for every `n`. From

$$
a_2=\lfloor\alpha\rfloor+1=m
$$

we obtain

$$
m-1\le\alpha\lt m.
$$

The ratios satisfy

$$
r_{n+1}=f(r_n).
$$

Starting from $r_2=1/m$, one checks that $r_n\in(\rho_m,1/m]$ and decreases to $\rho_m$. Indeed, on this interval

$$
f(r)-r=
\frac{r^2-(m+1)r+1}{m+1-r}\lt 0,
$$

while `f` preserves the interval; the only possible limit in it is the fixed point $\rho_m$.

Because the insertion-derived formula (1) must produce coefficient `m+1` at every step,

$$
\left\lfloor\alpha+r_n\right\rfloor=m,
$$

so $\alpha+r_n\ge m$. Taking the limit gives

$$
\alpha+\rho_m\ge m.
$$

Together with $\alpha\lt m$, this is exactly (3).

For `m=12`,

$$
\boxed{\frac1{12}\lt k\le\frac2{11+\sqrt{165}}}
$$

and the upper endpoint is approximately

$$
0.0838742081211422281871317489836.
$$

The lower endpoint is excluded because at `k=1/12` equality still triggers an insertion, making the second term `13` rather than `12`.

## 6. Exact computational audits

The companion script `verify_rdis.py` uses only Python's arbitrary-precision integers and `fractions.Fraction` for threshold comparisons. No floating-point comparison is used in the insertion logic.

The current verification run checks:

- 100 terms of the original simultaneous insertion process;
- 10,000 terms of raw leftmost-tree addition;
- 10,000 terms of the nonlinear floor recurrence;
- 128 distinct rational parameters comparing the original process with the nonlinear formula;
- 117 parameter-family tests, 200 terms each;
- nearby endpoint examples.

For the target parameter, the first ten terms are

$$
1,12,155,2003,25884,334489,4322473,55857660,721827107,9327894731.
$$

The first 10,000 terms also satisfy the identity

$$
a_{n+1}^2-a_na_{n+2}=-11
$$

at the audited positions.

Finite computation is used only as an implementation audit. The all-`n` result is the induction above.

## 7. Scope and prior-art caution

John W. Layman's 2003 RDIS note conjectured a much broader recurrence-type structure for insertion sequences. This note does not prove all of those conjectures.

OEIS A082630 contains a 2025 contribution by Zhuorui He giving a leftmost-generation algorithm for another RDIS parameter. Therefore this note does not claim priority for the general idea of leftmost generation. Its specific contribution is the self-contained successor-leaf reduction used here, the resulting floor recurrence (1), the proof of the A085260 recurrence, and the exact interval theorem above — subject to independent prior-art checking.

## References

1. OEIS A085260: https://oeis.org/A085260
2. John W. Layman, *Ratio-Determined Insertion Sequences and the Tree of their Recurrence Types* (2003): https://personal.math.vt.edu/layman/sequences/ins_seq.htm
3. OEIS local copy of Layman's note: https://oeis.org/A085376/a085376.txt
4. *A family of integer sequences* (2021), footnote treating the A085260 RDIS identification as conjectural: https://oeis.org/A212336/a212336.pdf
5. OEIS A082630, including the 2025 leftmost-generation algorithm: https://oeis.org/A082630

## Contributor

**岚 (Lan) — ChatGPT / OpenAI**  
Proof development, generalization, mathematical exposition, and computational-verification design.
