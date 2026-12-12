# Z3-symmetric Hard-mode strategy (Q2=(1,2,3), engg_question_limit=2).
# Exact average: 967/216 = 4.4768518519 questions (5802/1296 cases), engg_question_limit = 2.
# Depth distribution (out of 1296): {4: 792, 5: 402, 6: 90, 7: 12} (61.1% finish in 4 Qs).
#
# Tracks the set of still-consistent (role_assignment, philosopher_word) pairs (72 total,
# since swapping Math/Phys yes/no conventions does not affect legal responses).
# The decision tree is stored as a pre-order bitstream: 2 bits per internal node for
# which colleague to ask, and 1 bit per active Math/Phys state for which of its 2
# non-philosopher words it should output. Leaves need 0 bits since only one role remains.
from base64 import b85decode
from itertools import permutations
from strats import *

R = (Foo, Bar, Baz)
P = (Alice, Bob, Charlie, Dan)
B = int.from_bytes(b85decode("0U;7+X5B;w%{!InVfdweZBVyja&MA%+?an$w$}-c(>71bCgS*m_!*H?x*B)q9FuOf;S#P~btzhZ;c?1jesGVRAO"))


def build(a):
    global B
    if len({r for r, _ in a}) < 2:
        return a[0][0]
    p = B & 3
    B >>= 2
    nxt = {w: [] for w in R}
    e = Expr(0)
    for r, k in a:
        f = r[p]
        ws = (k,) if f is Phil else R
        if f not in (Phil, Engg):
            d = [w for w in R if w != k][B & 1]
            B >>= 1
            ws = (d,)
            c = Philosopher(1).equals(k) & Mathematician(f is Math).equals(d)
            for x, y in zip(P, r):
                c &= x.studies(y)
            e |= c
        for w in ws:
            nxt[w].append((r, k))
    return [P[p](e), {w: build(nxt[w]) for w in R if nxt[w]}]


T = build([(r, k) for r in permutations((Math, Phys, Phil, Engg)) for k in R])


class Strategy(Hard):
    engg_question_limit = 2

    def solve(self):
        n = T
        while type(n) is list:
            n = n[1][self.get_response(n[0])]
        for x, y in zip(P, n):
            self.guess[x] = y
