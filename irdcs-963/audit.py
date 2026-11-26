#!/usr/bin/env python3
"""Independent, standard-library checks for the 9-6-3 and minimum-modulus results.

python audit.py            reads the witness data and checks both finite obstructions
python audit.py --min4 N   constructs a cover of [1,N] with every modulus at least 4
"""
import argparse
import ast
from functools import lru_cache
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEED_FILE = ROOT / "irdcs_963_certificate.py"
TABLE_NAMES = {"SMALL_WITHOUT_TWO", "SMALL_963", "THREE_FREE", "PAIRED"}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def pointwise_classes(n, cover):
    """Find the unique owner of each point by testing every congruence separately."""
    moduli = [m for m, a in cover]
    need(len(set(moduli)) == len(moduli), f"{n}: repeated modulus")
    need(all(m >= 2 and 0 <= a < m for m, a in cover), f"{n}: invalid modulus/residue")
    counts = dict.fromkeys(moduli, 0)
    word = []
    for x in range(n):
        owners = [m for m, a in cover if x % m == a]
        need(len(owners) == 1, f"{n}: uncovered or multiply covered position {x}")
        word.append(owners[0])
        counts[owners[0]] += 1
    need(min(counts.values()) >= 2, f"{n}: class with fewer than two positions")
    return word


def verify_963_seeds():
    tree = ast.parse(SEED_FILE.read_text())
    literals = {node.targets[0].id: ast.literal_eval(node.value)
                for node in tree.body if isinstance(node, ast.Assign)
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id in TABLE_NAMES}
    need(set(literals) == TABLE_NAMES, "missing witness table")
    intervals = {"SMALL_WITHOUT_TWO": (17, 24), "SMALL_963": (25, 244),
                 "THREE_FREE": (41, 81), "PAIRED": (82, 244)}
    total = 0
    for name, (low, high) in intervals.items():
        rows = literals[name].strip().splitlines()
        need(len(rows) == high - low + 1, f"{name}: incomplete table")
        for n, row in enumerate(rows, low):
            index, data = row.split(maxsplit=1)
            need(int(index) == n, f"{name}: misplaced row")
            batches = data.split("|")
            need(len(batches) == (2 if name == "PAIRED" else 1), f"{name}: wrong row layout")
            supports = []
            for batch in batches:
                cover = [tuple(map(int, token.split(":"))) for token in batch.split()]
                word = pointwise_classes(n, cover)
                supports.append(set(word))
                total += 1
            if name == "SMALL_WITHOUT_TWO":
                need(min(supports[0]) >= 3, str(n))
            if name in {"SMALL_963", "PAIRED"}:
                need({3, 6, 9} <= supports[0], str(n))
            if name == "THREE_FREE":
                need(all(m % 3 for m in supports[0]), str(n))
            if name == "PAIRED":
                first, second = supports
                need(2 in second and all(m % 3 for m in second) and first.isdisjoint(second), str(n))
    return total


def minimum_four_seeds():
    """Compact notation lists moduli in the order of their first occurrence."""
    covers = {}
    for n, line in enumerate((ROOT / "min4_compact.txt").read_text().splitlines(), 17):
        index, *moduli = map(int, line.split())
        need(index == n and min(moduli) >= 4, f"{n}: invalid minimum-four witness row")
        remaining = set(range(n))
        cover = []
        for m in moduli:
            need(remaining, f"{n}: extraneous modulus")
            a = min(remaining) % m
            cover.append((m, a))
            remaining.difference_update(range(a, n, m))
        pointwise_classes(n, cover)
        covers[n] = cover
    need(set(covers) == set(range(17, 489)), "incomplete minimum-four table")
    return covers


def count_all_extensions(n, minimum, required):
    """Exhaust all residues of required moduli, then branch at the first uncovered point."""
    full = (1 << n) - 1
    by_position = [[] for _ in range(n)]
    by_modulus = {}
    for m in range(minimum, n):
        by_modulus[m] = []
        for a in range(m):
            points = range(a, n, m)
            if len(points) < 2:
                continue
            mask = sum(1 << x for x in points)
            by_modulus[m].append(mask)
            for x in points:
                by_position[x].append((m, mask))

    @lru_cache(maxsize=None)
    def completions(covered, used):
        if covered == full:
            return 1
        missing = full ^ covered
        x = (missing & -missing).bit_length() - 1
        return sum(completions(covered | mask, used | (1 << m))
                   for m, mask in by_position[x] if not (used >> m) & 1 and not (covered & mask))

    total = 0
    for masks in product(*(by_modulus[m] for m in required)):
        covered = 0
        for mask in masks:
            if mask & covered:
                break
            covered |= mask
        else:
            total += completions(covered, sum(1 << m for m in required))
    return total


def minimum_four(n, finite):
    if n < 17:
        raise ValueError("length must be at least 17")
    if n < 489:
        return finite[n]
    import irdcs_963_certificate as main
    larger, smaller = (n + 1) // 2, n // 2
    even = main.all_multiples_of_three(larger)
    odd = main.without_multiples_of_three(smaller)
    cover = [(2 * m, 2 * a) for m, a in even] + [(2 * m, 2 * a + 1) for m, a in odd]
    main.verify_large_cover(n, cover)
    need(min(m for m, _ in cover) >= 4, "unexpected small modulus")
    return cover


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min4", type=int, metavar="N", help="print a minimum-four cover")
    args = parser.parse_args()
    finite = minimum_four_seeds()
    if args.min4 is not None:
        result = minimum_four(args.min4, finite)
        print(f"{len(result)} congruences on [1,{args.min4}]")
        for m, a in sorted(result):
            print(f"x = {(a + 1) % m} (mod {m})")
    else:
        total = verify_963_seeds()
        print(f"Independent pointwise audit passed for {total} main and {len(finite)} additional covers.")
        for n, lower, mandatory in [(24, 2, (3, 6, 9)), (17, 5, ())]:
            solutions = count_all_extensions(n, lower, mandatory)
            need(solutions == 0, f"unexpected counterexample at {n}")
            print(f"Complete search at n={n}, minimum>={lower}, required={mandatory}: {solutions} covers.")
