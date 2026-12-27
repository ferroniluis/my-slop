#!/usr/bin/env python3
"""Exact arithmetic for Matroid_faces.tex. Run with Python 3.9+.

No installations, data files, network access or floating-point tests.
Default: verify all examples and the finite lower-bound certificates.
Use --examples to run just the short checks.
"""
from argparse import ArgumentParser
import math
from math import comb as C


def check(condition, info):
    if not condition:
        raise ArithmeticError(info)


def subset_counts(labels, k, target):
    """Count subsets of up to k elements and sum up to target."""
    count = [[0] * (target + 1) for _ in range(k + 1)]
    count[0][0] = 1
    for i, x in enumerate(labels):
        for j in range(min(i + 1, k), 0, -1):
            for s in range(x, target + 1):
                count[j][s] += count[j - 1][s - x]
    return count


def row(k, m, d):
    """Return F_d, P_d, -epsilon_d in the face formula."""
    n = k + m
    if not d:
        return C(n, k), -1, 0
    F = C(n, d + 1) * sum(C(n - d - 1, j)
                           for j in range(max(0, k - d), k))
    if d == 1:
        return F, -k * m, 0
    P = (C(n, d + 2) - C(k, d + 2) - C(m, d + 2)
         - k * C(m + 1, d + 1) - m * C(k + 1, d + 1))
    return F, P, -int(d in (2, 3))


def interval_count(n, k, target):
    """Coefficient of q^(target-k(k-1)/2) in the Gaussian binomial [n,k]."""
    degree = target - k*(k-1)//2
    if degree < 0:
        return 0
    coeff = [1] + [0]*degree
    for i in range(1, k+1):
        gap = n-k+i
        for j in range(degree, gap-1, -1):
            coeff[j] -= coeff[j-gap]
        for j in range(i, degree+1):
            coeff[j] += coeff[j-i]
    return coeff[degree]


def interval_example():
    """The hand proof in Section 1. No need to compute any subset sums."""
    a, b, c = [row(23, 23, d) for d in (17, 18, 19)]
    check(a[1] < b[1] < c[1] and a[2] == b[2] == c[2] == 0, 'slopes')
    lo = (b[0]-c[0]) // (c[1]-b[1]) + 1
    hi = (a[0]-b[0]-1) // (b[1]-a[1])
    check((lo, hi) == (135603926, 136600872), ('interval', lo, hi))
    check(lo <= 136000000 <= hi and C(46, 23) > (23**2+1)*136000000, 'pigeonhole')
    print(f'Valley at 18 for every integer lambda in [{lo}, {hi}].')


def examples():
    interval_example()
    # n, rank, largest label, sum, lambda, central index, three face numbers
    cases = [
        (46, 23, 57, 361, 136517663, 18,
         [1323143866094151058342, 1323022880836176641660, 1324242990068493625922]),
        (48, 20, 54, 306, 285683297, 19,
         [10787150976660785533150, 10787011564885259004872, 10789879006073221562972]),
        (44, 22, 43, 316, 14068905, 19,
         [72041030743435127220, 57859585252178390340, 46485321703587023130]),
        (154, 11, 153, 111, 167672, 139,
         [11989246306937078637823112, 857279843531207846584912, 61300528997630202673976]),
    ]
    for n, k, last, target, expected, center, triple in cases:
        m = n - k
        D = subset_counts(range(n - 1), k, target)
        left = D[k][target]
        right = D[k - 1][target - last] if last <= target else 0
        check(left == interval_count(n-1, k, target), 'first Gaussian coefficient')
        check(right == interval_count(n-1, k-1, target-last), 'second Gaussian coefficient')
        lam = left + right
        check(lam == expected, (n, k, 'subset count', lam))
        print(f'n={n}, k={k}: lambda = {left} + {right} = {lam}')
        for d in range(1, n):
            F, P, _ = row(k, m, d)
            # Double count incidences with the hypersimplex vertices.
            parts = [C(n, k) * C(k, a) * C(m, d + 1 - a)
                     for a in range(1, d + 1)]
            check(all(v % C(d + 1, a) == 0 for a, v in enumerate(parts, 1)),
                  (n, d, 'divisibility'))
            check(F == sum(v // C(d + 1, a) for a, v in enumerate(parts, 1)),
                  (n, d, 'F'))
            if d >= 2:
                S = sum(C(k, a) * C(m, d + 2 - a) for a in range(2, d + 1))
                check(P == S - k * C(m, d) - m * C(k, d), (n, d, 'P'))
        values = []
        for d in range(center - 1, center + 2):
            F, P, z = row(k, m, d)
            check(z == 0, 'these entries must be independent of mu')
            values.append(F + lam * P)
            print(f'  d={d}   F={F}   P={P}   f={values[-1]}')
        x, y, z = values
        check(values == triple, (n, 'triple', values))
        check(y * y < x * z, (n, 'log-concavity'))
        if n in (46, 48):
            check(x > y < z, (n, 'strict valley'))
        print(f'  determinant = {y*y-x*z}')


def bounds(k, m):
    return C(k + m, k) // (m + 1), C(k, 2) * (m // 2)


def unimodality(k, m):
    """Rule out any strict drop followed by a strict rise."""
    U, L = bounds(k, m)
    lo, hi = U + 1, -1  # empty hull of lambda values for earlier drops
    prev = row(k, m, 0)
    for d in range(k + m - 1):
        nxt = row(k, m, d + 1)
        a, b, c = (x - y for x, y in zip(nxt, prev))
        prev = nxt
        lower = 2*b + min(c, 0)*L
        upper = 2*b + max(c, 0)*L
        if lo <= hi:
            check(2*a + max(upper*lo, upper*hi) < 2,
                  ('possible rise after drop', k, m, d, lo, hi))
        # Intersect 2a + lower * lambda <= -2 with [0,U] over integers.
        p, q = 0, U
        if lower > 0:
            q = min(q, (-2 - 2*a) // lower)
        elif lower < 0:
            p = max(p, -((-2 - 2*a) // (-lower)))
        elif 2*a > -2:
            continue
        if p <= q:
            lo, hi = min(lo, p), max(hi, q)


def log_concavity(k, m):
    """Integer quadratic minimum test. Here n >= 5."""
    U, L = bounds(k, m)
    rows = [row(k, m, d) for d in range(k + m)]
    H = [(2*f, 2*p) for f, p, _ in rows]
    for d in range(1, k + m - 1):
        a, b = H[d]
        b += rows[d][2]*L
        check(min(a, a+b*U) >= 0, ('negative lower bound', k, m, d))
        u, v = H[d-1]
        w, z = H[d+1]
        A, B, D = b*b - v*z, 2*a*b - u*z - v*w, a*a - u*w
        points = {0, U}
        if A > 0:
            t = (-B) // (2*A)
            points.update(x for x in (t, t+1) if 0 <= x <= U)
        check(min((A*x+B)*x+D for x in points) >= 0,
              ('possible failure of log-concavity', k, m, d))


def _newton(samples):
    """Coefficients in the binomial basis, starting at the first sample."""
    coeffs = []
    while samples:
        coeffs.append(samples[0])
        samples = [v - u for u, v in zip(samples, samples[1:])]
    return coeffs


def _tail_pair(k, n, e):
    """Scaled endpoint values for e >= k+1, omitting the mu correction."""
    h = n - e - 1
    r = n - k + 1
    a = math.factorial(k) * r * (e + 2) * sum(math.comb(h, j) for j in range(k))
    b = (a + math.perm(n, k) * h - math.perm(h, k + 1)
         - k * (e + 2) * r * math.perm(h, k - 1))
    return a, b


def _low_pair(k, n, e, d):
    """Endpoints scaled by 4 k!, with the worst mu only at the center d."""
    c = math.comb
    m = n - k
    if e == 0:
        f, p = c(n, k), -1
    else:
        f = c(n, e + 1) * sum(c(n - e - 1, j) for j in range(max(0, k - e), k))
        p = (c(n, e + 2) - c(k, e + 2) - c(m, e + 2)
             - m * c(k + 1, e + 1) - k * c(m + 1, e + 1) + k * m * (e == 1))
    penalty = c(k, 2) * m if e == d and e in (2, 3) else 0
    a = 4 * math.factorial(k) * f
    return a, a + math.perm(n, k - 1) * (4 * p - penalty)


def _log_sample(k, n, d):
    """Center at the upper endpoint, then the three quadratic coefficients and 4ac-b^2."""
    indices = (d - 1, d, d + 1)
    if d <= k + 1:
        left, center, right = [_low_pair(k, n, e, d) for e in indices]
        w = z = 1
    else:
        left, center, right = [_tail_pair(k, n, e) for e in indices]
        h = n - d - 1
        w, z = (d + 3) * (h + 1), (d + 2) * h
    x, y = center
    a = w * x * x - z * left[0] * right[0]
    b = 2 * w * x * y - z * (left[0] * right[1] + left[1] * right[0])
    c = w * y * y - z * left[1] * right[1]
    return y, a, b, c, 4 * a * c - b * b


def _check_log_grid(grid, region):
    def positive(index):
        rows = [_newton([sample[index] for sample in row]) for row in grid]
        return all(min(_newton(col)) >= 0 for col in zip(*rows))

    if not (positive(0) and positive(1) and positive(3) and (positive(2) or positive(4))):
        raise ArithmeticError(("log-concavity", region))


def certify_log_rank():
    """All ranks 2 through 10 and coranks m >= max(k, 3)."""
    for k in range(2, 11):
        m0 = max(k, 3)
        for d in range(1, k + 2):
            row = [_log_sample(k, k + m, d) for m in range(m0, m0 + 8 * k + 13)]
            _check_log_grid([row], (k, "low", d))

        size = 4 * k + 9
        degrees = range(k + 2, k + 2 + size)
        for h in range(1, 10):
            row = [_log_sample(k, d + h + 1, d) for d in degrees]
            _check_log_grid([row], (k, "fixed codimension", h))
        grid = [[_log_sample(k, d + h + 1, d) for h in range(10, 10 + size)]
                for d in degrees]
        _check_log_grid(grid, (k, "tail"))


def _increment_pair(k, p, s, i):
    n, d = k + 2 * s + p, s + i
    h = n - d - 1
    x, y = _tail_pair(k, n, d)
    u, v = _tail_pair(k, n, d + 1)
    return h * u - (d + 3) * x, h * v - (d + 3) * y


def certify_uni_rank():
    """Exclude a descent followed by an ascent in the critical window, m >= 8k."""
    for k in range(2, 20):
        for p in (0, 1):
            samples = range(4 * k, 4 * k + 2 * k + 5)
            pairs = {}
            for i in range(-1, k - 1):
                x, y = zip(*(_increment_pair(k, p, s, i) for s in samples))
                cx, cy = _newton(x), _newton(y)
                pairs[i] = x, y, min(cx), min(cy), max(cx), max(cy)
            for i, (x, y, xmin, ymin, _, _) in pairs.items():
                if xmin >= 0 and ymin >= 0:
                    continue
                for j in range(i + 1, k - 1):
                    u, v, _, _, umax, vmax = pairs[j]
                    if umax <= 0 and vmax <= 0:
                        continue
                    det = [a * t - b * r for a, b, r, t in zip(x, y, u, v)]
                    if umax > 0 or ymin < 0 or min(_newton(det)) < 0:
                        raise ArithmeticError(("unimodality", k, p, i, j))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--examples', action='store_true', help='check only the witnesses')
    args = parser.parse_args()
    examples()
    if not args.examples:
        count = 0
        for n in range(5, 44):
            for k in range(2, n//2 + 1):
                log_concavity(k, n-k)
                count += 1
        print('Log-concavity, 5 <= n <= 43:', count, 'pairs passed.')
        count = 0
        for k in range(2, 20):
            for m in range(max(k, 3), 8*k):
                unimodality(k, m)
                count += 1
        print('Unimodality, small rank and m < 8k:', count, 'pairs passed.')
        count = 0
        for n in range(40, 46):
            for k in range(20, n//2 + 1):
                unimodality(k, n-k)
                count += 1
        print('Unimodality, remaining n <= 45:', count, 'pairs passed.')
        certify_uni_rank()
        print("Unimodality, ranks 2 to 19, m >= 8k: certificates passed.")
        certify_log_rank()
        print("Log-concavity, ranks 2 to 10: certificates passed.")
    print('All requested checks passed.')


if __name__ == '__main__':
    main()
