"""Exact probabilities for uniformly sampled subsets. Supply N, marked K, draws n, hit count x."""
import argparse
from fractions import Fraction
from math import comb


def distribution(total, marked, draws):
    if not 0 <= marked <= total or not 0 <= draws <= total:
        raise ValueError("Require 0 <= marked, draws <= total")
    denom = comb(total, draws)
    lo, hi = max(0, draws - (total - marked)), min(draws, marked)
    return {i: Fraction(comb(marked, i) * comb(total - marked, draws - i), denom)
            for i in range(lo, hi + 1)}


def results(total, marked, draws, hits):
    probs = distribution(total, marked, draws)
    p = probs.get(hits, Fraction(0))
    positive = 1 - probs.get(0, Fraction(0))
    cond = (p if hits > 0 else Fraction(0)) / positive if positive else None
    return p, positive, cond


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ("total", "marked", "draws", "hits"):
        ap.add_argument(name, type=int)
    a = ap.parse_args()
    try:
        p, q, cond = results(a.total, a.marked, a.draws, a.hits)
    except ValueError as error:
        ap.error(str(error))
    print(f"P(X={a.hits})={p}  P(X>=1)={q}  P(X={a.hits}|X>=1)={cond if cond is not None else 'undefined'}")
