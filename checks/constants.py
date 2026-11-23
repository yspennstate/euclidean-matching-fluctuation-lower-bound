"""Exact checks of the numerical inequalities used in the paper.

1. 32(2 - sqrt3) - 6 > 0, from sqrt3 < 7/4 (Lemma 2.1, Step 1).
2. 3(1 - 4 eps) - 2 sqrt2 > 1/8 with eps = 1/1000 (Lemma 2.1, Step 2).
3. max_j C(g, j) / 2^g <= sqrt(2 / (g + 1)) for 1 <= g <= 2000 (Lemma 4.1),
   checked as max_j C(g, j)^2 (g + 1) <= 2 * 4^g in integers.
Run with Python 3; no packages are needed.
"""
from fractions import Fraction as F
from math import comb

# 1. sqrt3 < 7/4 since 3 < 49/16; then 32(2 - sqrt3) - 6 > 32(2 - 7/4) - 6 = 2.
assert F(7, 4) ** 2 > 3
assert 32 * (2 - F(7, 4)) - 6 > 0

# 2. sqrt2 < 283/200 since 2 < (283/200)^2; then 3(1 - 4 eps) - 2 sqrt2 > 3(1 - 4 eps) - 283/100.
eps = F(1, 1000)
assert F(283, 200) ** 2 > 2
lhs = 3 * (1 - 4 * eps) - 2 * F(283, 200)
assert lhs > F(1, 8), lhs

# 3. Largest binomial probability.
for g in range(1, 2001):
    m = comb(g, g // 2)
    assert m * m * (g + 1) <= 2 * 4 ** g, g

print("all checks passed; step-2 margin", float(lhs - F(1, 8)))
