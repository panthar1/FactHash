#!/usr/bin/env python3
"""
Lemma 28: floor=2 ⇒ κ mod-4 lock.

  κ = (P−2m)N + Q − 1 with U1=2 ⇒ P even, N even ⇒ (P−2m)N ≡ 0 (mod 4)
  ⇒ κ ≡ Q−1 ≡ 2 x2 (mod 4), x2 = Horner through U2.

  (i) m odd: U_k ≡ k+1 (mod 2) digit-free (a even). Trailing after U3
      forces x2 even ⇒ κ ≡ 0 (mod 4).
  (ii) m even, c2=1: U2=a+3 even ⇒ reset at end ⇒ x2 odd ⇒ κ ≡ 2 (mod 4).

Cross-chamber: even chamber with c2=1 is κ-disjoint mod 4 from any
odd chamber floor=2 fibre. Residual collisions need c2=2 on the even side.
"""
from __future__ import annotations

from math import factorial as fac


def mixQ(us):
    x = 0
    for u in us:
        x = x * u + 1
    return x


def digits(N, m):
    rest, cs = N, []
    for j in range(m, 0, -1):
        cs.append(rest // fac(j))
        rest %= fac(j)
    return cs


def floor_of(cs):
    m = len(cs)
    for j in range(1, m):
        if cs[m - j] != 0:
            return j
    return m


def kappa_x2(N, m):
    a = m + 1
    cs = digits(N, m)
    us = [a * cs[m - k] + k + 1 for k in range(m, 0, -1)]
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    x = 0
    for u in us[:-1]:
        x = x * u + 1
    kap = (P - 2 * m) * N + Q - 1
    return kap, x, cs


def sample(m, c2, limit=200):
    out = []
    start = fac(m)
    rem = (2 * c2 - (start % 6)) % 6
    N = start + rem
    steps = 0
    while N < fac(m + 1) and len(out) < limit:
        if floor_of(digits(N, m)) == 2:
            out.append(N)
        N += 6
        steps += 1
        if steps > limit * 200:
            break
    return out


def main():
    print("=== (i) m odd ⇒ κ≡0 mod 4 on all floor=2 ===")
    for m in range(3, 25, 2):
        for c2 in (1, 2):
            Ns = sample(m, c2, 150)
            assert Ns, m
            for N in Ns:
                k, x2, cs = kappa_x2(N, m)
                assert k % 4 == 0, (m, N, k % 4)
                assert x2 % 2 == 0
        print(f"  m={m}: OK")

    print("\n=== (ii) m even, c2=1 ⇒ κ≡2 mod 4 ===")
    for m in range(4, 26, 2):
        Ns = sample(m, 1, 150)
        assert Ns, m
        for N in Ns:
            k, x2, cs = kappa_x2(N, m)
            assert cs[-2] == 1
            assert k % 4 == 2, (m, N, k % 4)
            assert x2 % 2 == 1
        print(f"  m={m}: OK")

    print("\n=== Cross-chamber: even c2=1 disjoint from odd chamber ===")
    for m in range(4, 20, 2):
        # m even: left c2=1 → κ≡2; right m+1 odd → κ≡0
        left = sample(m, 1, 80)
        right = sample(m + 1, 1, 80) + sample(m + 1, 2, 80)
        km = {kappa_x2(N, m)[0] % 4 for N in left}
        kp = {kappa_x2(N, m + 1)[0] % 4 for N in right}
        assert km == {2}, km
        assert kp == {0}, kp
        assert km.isdisjoint(kp)
        print(f"  m={m}: κ%4={km} vs κ'%4={kp} DISJOINT")

    print("\nOK: floor=2 mod-4 lock sealed")


if __name__ == "__main__":
    main()
