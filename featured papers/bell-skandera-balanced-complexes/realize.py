"""Optional explicit construction from coefficients in ascending order.
Example: python3 realize.py 1 5 6 1
Vertex v gets color (v-1) % d. Output lists all faces, including ().
This demonstration is separate from the proof checks.
"""
from itertools import islice
from sys import argv


def colored_colex(n, k, d, forbidden=frozenset()):
    """Yield the k-subsets of [n] with distinct allowed colors in colex order."""
    if k == 0:
        yield ()
        return
    for v in range(k, n+1):
        c = (v-1) % d
        if c in forbidden:
            continue
        for face in colored_colex(v-1, k-1, d, forbidden | {c}):
            yield face + (v,)


def realize(coefficients):
    """Return rank lists and check downward closure. Intended for small examples."""
    a = tuple(coefficients)
    if not a or a[0] != 1 or any(type(x) is not int or x <= 0 for x in a):
        raise ValueError("Use positive integer coefficients starting with 1.")
    d = len(a)-1
    levels = [[()]]
    for k in range(1, d+1):
        faces = list(islice(colored_colex(a[1], k, d), a[k]))
        if len(faces) != a[k]:
            raise ValueError(f"Too few available faces of size {k}.")
        previous = set(levels[-1])
        for face in faces:
            for j in range(k):
                if face[:j]+face[j+1:] not in previous:
                    raise ValueError(f"Shadow inequality fails at size {k}.")
        levels.append(faces)
    return levels


if __name__ == "__main__":
    for level in realize(map(int, argv[1:])):
        print(*level)
