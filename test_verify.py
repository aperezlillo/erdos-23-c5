"""Cross-check the proof using explicit edges and exhaustive small examples."""
import math
import random
import unittest
from itertools import combinations, product

import verify


def graph(n, s):
    classes = [i for i in range(5) for _ in range(n[i])]
    linked = [j < s[i] for i in range(5) for j in range(n[i])]
    edges = [(i, j) for i, j in combinations(range(len(classes)), 2)
             if (classes[i]-classes[j]) % 5 in (1, 4)
             and not (linked[i] and linked[j])]
    edges.extend((i, len(classes)) for i, b in enumerate(linked) if b)
    return classes, linked, edges


def literal(n, s):
    classes, linked, edges = graph(n, s)
    for start in range(5):
        for flip in ((), (0,), (1,), (0, 1)):
            for root in (1, 0):
                offsets = [(i-start) % 5 for i in classes]
                colors = [int(j in (2, 4)) ^ int(b and j in flip)
                          for j, b in zip(offsets, linked)] + [root]
                yield sum(colors[i] == colors[j] for i, j in edges)


class Check(unittest.TestCase):
    def test_cut_identities(self):
        rng = random.Random(23)
        for _ in range(500):
            n = tuple(rng.randrange(12) for _ in range(5))
            s = tuple(rng.randint(0, a) for a in n)
            self.assertEqual(list(literal(n, s)), list(verify.cuts(n, s)))

    def test_profiles(self):
        # Independent generation by class sizes, with zero classes allowed.
        for r in range(5):
            m = 3
            expected = set()
            for a in product(range(5*m+r), repeat=4):
                sizes = a+(5*m+r-1-sum(a),)
                if min(sizes) < 0:
                    continue
                k = 2*m+int(r >= 3)-min(sizes[i]+sizes[i-1] for i in range(5))
                if k <= 2:
                    expected.add(sizes)
            got = set()
            for k in range(3):
                for a in verify.profiles(r, k):
                    n = tuple(m+i for i in a)
                    if min(n) >= 0:
                        got.update(verify.rotations(n))
                        got.update(verify.rotations(n[::-1]))
            self.assertEqual(got, expected)

    def test_beltran(self):
        # Delete x as the apex. y occupies one extra slot in class 0.
        for m in (1, 2, 3):
            n = (m+1, m, m, m, m)
            s = (1, 1, 0, 0, 1)
            _, _, edges = graph(n, s)
            adj = [set() for _ in range(5*m+2)]
            for i, j in edges:
                adj[i].add(j)
                adj[j].add(i)
            self.assertFalse(any(adj[i] & adj[j] for i,j in edges))
            best = min(sum((mask >> i & 1) == (mask >> j & 1) for i,j in edges)
                       for mask in range(1 << (5*m+1)))
            self.assertEqual(best, m*m+int(m >= 2))

    def test_small_templates(self):
        # Independent direct counts across every template of order 5..9.
        total = 0
        for seq in combinations(range(12), 4):
            for size in range(max(4, seq[-1]-3), 9):
                n = tuple(y-x-1 for x,y in zip((-1,)+seq, seq+(size+4,)))
                for s in product(*(range(v+1) for v in n)):
                    total += 1
                    self.assertLessEqual(min(literal(n,s)), [1,1,1,2,2][size-4])
        self.assertEqual(total, sum(math.comb(i+9,9) for i in range(4,9)))


if __name__ == '__main__':
    unittest.main()
