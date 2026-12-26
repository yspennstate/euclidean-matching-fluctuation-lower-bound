# Lower bounds for the fluctuations of Euclidean minimum matching in the unit cube

Yitzchak Shmalo

Zenodo: https://doi.org/10.5281/zenodo.24465762

Let H_n be the minimum total length of a perfect matching of n independent uniform points in [0,1]^d, where d >= 2
and n is even. There is a constant a_d > 0 such that, for all large n, every interval of length a_d n^(1/2-1/d) has
probability at most 1/2 under the law of H_n, and the variance of H_n is at least a positive constant times n^(1-2/d). With the upper bound of Feng, the
variance of H_n is of order n^(1-2/d), and in the plane H_n has fluctuations of order one. This answers a question of
Chatterjee and, for d >= 3, proves the variance lower bound suggested by Talagrand.

- `main.tex`, [`main.pdf`](main.pdf): the paper.
- `checks/constants.py`: exact rational checks of the three numerical inequalities used in the proofs (the margins in
  the two steps of Lemma 2.1 and the central binomial bound of Lemma 4.1). It needs Python 3 and nothing else.

See `CREDITS.md` for the work this paper builds on.
