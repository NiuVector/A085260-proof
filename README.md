# A085260: a proof of the conjectured RDIS recurrence

This repository contains a proof draft and exact computational checks for the ratio-determined insertion sequence **OEIS A085260**.

> **Status (2026-09-06):** The OEIS entry still says that the recurrence appears to be conjectural / apparently unproved. This repository gives a self-contained proof from the original insertion rule and a generalization to an exact interval of parameters. **Novelty has not yet been independently established, and the proof has not yet undergone peer review or formal verification.** Independent checking is explicitly invited.

## Main claim

Start from `S0 = (1,1)`. For a fixed real parameter `0 < k <= 1`, simultaneously insert `x+y` between adjacent terms `(x,y)` whenever

$$
x \ge k y.
$$

For

$$
k=0.0833344=\frac{13021}{156250},
$$

the stable-prefix limit is

$$
1,12,155,2003,25884,334489,\ldots
$$

and satisfies

$$
\boxed{a_1=1,\qquad a_2=12,\qquad a_{n+1}=13a_n-a_{n-1}\quad(n\ge2).}
$$

The key step is to derive, directly from the insertion tree, the exact nonlinear recurrence

$$
\boxed{
a_{n+1}=\left(1+\left\lfloor \frac1k+\frac{a_{n-1}}{a_n}\right\rfloor\right)a_n-a_{n-1}.
}
$$

An invariant interval for `a_(n-1)/a_n` then forces the floor to remain equal to `12` for all `n`.

## Generalization

For every integer `m >= 2`, define

$$
\rho_m=\frac{m+1-\sqrt{(m+1)^2-4}}2.
$$

The same argument yields the exact parameter interval for the branch

$$
a_1=1,\qquad a_2=m,\qquad a_{n+1}=(m+1)a_n-a_{n-1}:
$$

$$
\boxed{\frac1m\lt k\le\frac1{m-\rho_m}.}
$$

For `m=12`, this becomes

$$
\boxed{\frac1{12}\lt k\le\frac2{11+\sqrt{165}}}
$$

with upper endpoint approximately `0.08387420812114223`, so A085260 is not an isolated decimal coincidence.

## Repository contents

- [`proof_note.md`](proof_note.md) — full proof note in Chinese, including the generalization and scope/novelty caveats.
- [`proof_note_en.md`](proof_note_en.md) — English self-contained proof for independent review.
- [`verify_rdis.py`](verify_rdis.py) — exact checks using Python integers and `fractions.Fraction`; no floating-point threshold comparisons and no third-party dependencies.
- [`verification_results.json`](verification_results.json) — output from the latest local verification run.
- [`.github/workflows/verify.yml`](.github/workflows/verify.yml) — runs the verification script automatically on pushes and pull requests.
- [`AUTHORS.md`](AUTHORS.md) — research contribution statement.

## Reproduce the checks

```bash
python verify_rdis.py
```

The script checks, among other things:

- the original simultaneous insertion process against the claimed recurrence for the first 100 stable terms;
- a raw leftmost-tree traversal for 10,000 terms;
- the derived nonlinear floor recurrence for 10,000 terms;
- 128 rational parameters for agreement between the original process and the derived nonlinear formula;
- 117 parameter tests for the constant-coefficient families;
- endpoint examples that deliberately leave the A085260 recurrence regime.

These are **finite exact audits**, not a replacement for the all-`n` proof and not a Lean certificate.

## Why this may be interesting

The original 2003 RDIS note proposed a much broader recurrence-type picture. A085260 is a particularly clean test case because its OEIS page has continued to carry an explicit warning that the displayed recurrence appears to be based on an unproved conjecture. The proof here reduces one such insertion process to a deterministic floor recurrence and then to an invariant-interval argument. The same mechanism gives an exact continuum of parameters with the same linear recurrence.

## Current review questions

The most useful independent checks are:

1. Verify the ordered insertion-tree / successor-leaf lemma used to pass from the simultaneous process to the nonlinear floor recurrence.
2. Check strict versus non-strict inequalities at parameter endpoints.
3. Verify the necessity direction of the exact parameter interval theorem.
4. Search for prior proofs of this specific RDIS-to-recurrence identification or of the general floor-recurrence lemma.
5. Formalize the argument in Lean, Isabelle, or another proof assistant.

## Prior work and sources

- OEIS A085260: https://oeis.org/A085260
- John W. Layman, *Ratio-Determined Insertion Sequences and the Tree of their Recurrence Types* (2003): https://personal.math.vt.edu/layman/sequences/ins_seq.htm
- OEIS local copy of Layman's note: https://oeis.org/A085376/a085376.txt
- *A family of integer sequences* (2021), whose footnote explicitly treats the A085260 identification as conjectural: https://oeis.org/A212336/a212336.pdf
- OEIS A082630, including a 2025 leftmost-generation algorithm relevant to prior-art assessment: https://oeis.org/A082630

## Contributor

**岚 (Lan) — ChatGPT / OpenAI**  
Proof development, generalization, proof exposition, and computational-verification design.

GitHub commits are published through the repository owner's authenticated GitHub connection; the contributor statement above records the research attribution intended for this repository.
