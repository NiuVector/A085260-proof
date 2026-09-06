#!/usr/bin/env python3
"""Exact checks for the A085260 insertion-recurrence proof.

No floating-point comparisons and no third-party dependencies.
Finite tests audit implementations; the all-n proof is in proof_note.md.
Run: python verify_rdis.py
"""
from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys
from time import perf_counter


def validate(k: Fraction, n: int) -> None:
    if not isinstance(k, Fraction) or not (0 < k <= 1):
        raise ValueError("k must be a Fraction in (0, 1].")
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer.")


def original_parallel_prefix(k: Fraction, n: int, max_rounds: int = 100_000) -> tuple[list[int], int]:
    """Apply simultaneous insertion from (1,1), retaining the first n+1 entries.

    Trimming is safe: refining a pair wholly to the right cannot change
    any retained prefix. Stop only when all n-1 internal gaps are frozen.
    """
    validate(k, n)
    p, q = k.numerator, k.denominator
    row = [1, 1]
    cap = n + 1
    for rounds in range(max_rounds + 1):
        if len(row) >= n and all(q * row[i] < p * row[i + 1] for i in range(n - 1)):
            return row[:n], rounds
        if rounds == max_rounds:
            break
        nxt = [row[0]]
        for x, y in zip(row, row[1:]):
            if q * x >= p * y:
                nxt.append(x + y)
            nxt.append(y)
            if len(nxt) >= cap:
                break
        row = nxt[:cap]
    raise RuntimeError(f"The first {n} entries did not stabilize in {max_rounds} rounds.")


def raw_leftmost_prefix(k: Fraction, n: int) -> tuple[list[int], int]:
    """Refine the next active pair by actual repeated additions, not a recurrence."""
    validate(k, n)
    p, q = k.numerator, k.denominator
    result = [1]
    x, y = 1, 1
    additions = 0
    while len(result) < n:
        while q * x >= p * y:
            y += x
            additions += 1
        result.append(y)
        x, y = y, y - x
    return result, additions


def floor_prefix(k: Fraction, n: int) -> list[int]:
    """The exact nonlinear formula derived from the insertion tree."""
    validate(k, n)
    p, q = k.numerator, k.denominator
    result = [1]
    if n == 1:
        return result
    result.append(q // p + 1)
    while len(result) < n:
        prev, cur = result[-2:]
        coefficient = (q * cur + p * prev) // (p * cur) + 1
        result.append(coefficient * cur - prev)
    return result


def linear_prefix(m: int, n: int, twin: bool = True) -> list[int]:
    """Candidate recurrence: a1=1, a2=m (twin) or m+1, C=m+1."""
    if m < 2 or n < 1:
        raise ValueError("Require m>=2 and n>=1.")
    result = [1]
    if n >= 2:
        result.append(m if twin else m + 1)
    while len(result) < n:
        result.append((m + 1) * result[-1] - result[-2])
    return result


def exact_interval(k: Fraction, m: int, twin: bool) -> bool:
    """Test the theorem's square-root endpoints using only rational arithmetic.

    rho is the small root of x^2-(m+1)x+1=0.
    For the twin interval: 1/m < k <= 1/(m-rho).
    For the other interval: rho <= k <= 1/m.
    """
    if twin:
        if not k > Fraction(1, m):
            return False
        s = Fraction(m) - 1 / k
        return 0 < s < 1 and s * s - (m + 1) * s + 1 >= 0
    return 0 < k <= Fraction(1, m) and k * k - (m + 1) * k + 1 <= 0


def main() -> None:
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    start = perf_counter()
    k = Fraction("0.0833344")
    assert k == Fraction(13021, 156250)
    assert Fraction(1, 12) < k <= Fraction(13, 155)
    assert exact_interval(k, 12, twin=True)

    original, rounds = original_parallel_prefix(k, 100)
    raw, additions = raw_leftmost_prefix(k, 10_000)
    nonlinear = floor_prefix(k, 10_000)
    linear = linear_prefix(12, 10_000)
    assert original == linear[:100]
    assert raw == nonlinear == linear
    assert all(13 * linear[i - 1] > linear[i] for i in range(1, len(linear)))
    assert all(12 * linear[i - 1] <= linear[i] for i in range(1, len(linear)))
    assert all(linear[i] ** 2 - linear[i - 1] * linear[i + 1] == -11
               for i in range(1, 200))

    # Small independent audits of the general insertion formula, not restricted
    # to the constant-coefficient regime. Each is checked against parallel insertion.
    grid = sorted({Fraction(p, q) for q in range(1, 21) for p in range(1, q + 1)})
    for test_k in grid:
        original_test, _ = original_parallel_prefix(test_k, 30)
        raw_test, _ = raw_leftmost_prefix(test_k, 30)
        assert original_test == raw_test == floor_prefix(test_k, 30)

    # Test a rational subinterval of each of the two theorem families.
    parameter_tests = []
    for m in range(2, 41):
        lower = Fraction(1, m)
        rational_inner = Fraction(m + 1, m * (m + 1) - 1)
        for test_k in ((lower + rational_inner) / 2, rational_inner):
            assert exact_interval(test_k, m, twin=True)
            raw_test, _ = raw_leftmost_prefix(test_k, 200)
            assert raw_test == linear_prefix(m, 200, twin=True)
            parameter_tests.append((m, str(test_k), "a2=m"))
        assert exact_interval(lower, m, twin=False)
        raw_test, _ = raw_leftmost_prefix(lower, 200)
        assert raw_test == linear_prefix(m, 200, twin=False)
        parameter_tests.append((m, str(lower), "a2=m+1"))

    # Two nearby parameters illustrate why the endpoint cannot be ignored.
    edge_cases = []
    for test_k in (Fraction(1, 12), Fraction("0.08387"), Fraction("0.08388")):
        seq = floor_prefix(test_k, 100)
        first_mismatch = next((i + 1 for i, (a, b) in enumerate(zip(seq, linear)) if a != b), None)
        edge_cases.append({"k": str(test_k), "first_mismatch_with_target": first_mismatch,
                           "first_6_terms": seq[:6]})

    encoded = "\n".join(map(str, linear)).encode()
    report = {
        "parameter": str(k),
        "target_first_10": linear[:10],
        "parallel_terms_checked": len(original),
        "parallel_rounds_to_stabilize": rounds,
        "raw_addition_terms_checked": len(raw),
        "raw_additions": additions,
        "nonlinear_vs_linear_terms_checked": len(linear),
        "general_formula_rational_parameters_checked": len(grid),
        "general_formula_terms_per_parameter": 30,
        "theorem_parameter_tests": len(parameter_tests),
        "theorem_terms_per_parameter": 200,
        "a10000_decimal_digits": len(str(linear[-1])),
        "sha256_of_newline_separated_first_10000_terms_without_trailing_newline": sha256(encoded).hexdigest(),
        "endpoint_audits": edge_cases,
        "elapsed_seconds": round(perf_counter() - start, 3),
        "warning": "Finite exact tests are not an all-n proof, and this is not Lean verification."
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    Path(__file__).with_name("verification_results.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
