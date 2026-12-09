#!/usr/bin/env python3
"""Top-two Thm 18: probe reconstructed seed vs C8 head B*256^B."""
from __future__ import annotations

import math
from math import factorial as fac
from collections import Counter


def U(a: int, c: int, k: int) -> int:
    return a * c + k + 1


def from_digits(cs: list[int]) -> int:
    return sum(c * fac(k) for k, c in enumerate(cs, start=1))


def is_C8_head(H: int) -> tuple[bool, int | None]:
    if H <= 0:
        return False, None
    for B in range(1, 24):
        val = B * (256**B)
        if val == H:
            return True, B
        if val > H:
            break
    return False, None


def enumerate_survivors(mmax: int = 14, deeps_fn=None):
    out = []
    for m in range(5, mmax + 1):
        if deeps_fn is None:
            deeps = [[0] * (m - 2)]
        else:
            deeps = deeps_fn(m)
        a = m + 1
        for deep in deeps:
            for cm in range(0, m + 1):
                for cmp in range(0, cm):
                    for cm1 in range(0, m):
                        for cm1p in range(cm1 + 1, m):
                            s = cm - cmp
                            t = cm1p - cm1
                            alpha = cm + 1
                            alphap = cmp + 1
                            beta = a * cm1 + m
                            D = a * t * alphap - s * beta
                            if D <= 0:
                                continue
                            pi = 1
                            for k, c in enumerate(deep, start=1):
                                pi *= U(a, c, k)
                            sigma = s * m - t
                            delta = fac(m - 1) * sigma
                            rhs = 2 * m * delta
                            if rhs % (a * pi) != 0:
                                continue
                            e = rhs // (a * pi)
                            num = delta * alpha * beta - t - e
                            if num % D != 0:
                                continue
                            npr = num // D
                            if delta * alpha * beta - npr * D - t <= 0:
                                continue
                            if npr < 0:
                                continue
                            Np = from_digits(list(deep) + [cm1p, cmp])
                            N = from_digits(list(deep) + [cm1, cm])
                            head = Np - npr
                            out.append(
                                {
                                    "m": m,
                                    "cm": cm,
                                    "cmp": cmp,
                                    "cm1": cm1,
                                    "cm1p": cm1p,
                                    "deep": deep,
                                    "npr": npr,
                                    "Np": Np,
                                    "N": N,
                                    "head": head,
                                    "e": e,
                                    "D": D,
                                    "delta": delta,
                                    "pi": pi,
                                    "sigma": sigma,
                                    "s": s,
                                    "t": t,
                                    "alpha": alpha,
                                    "beta": beta,
                                    "a": a,
                                }
                            )
    return out


def zero_deep_closed_form(m, s, t, alpha, beta, D, cm1p, cmp, deep=None):
    """For zero-deep, pi=(m-1)!, e=2m*sigma/a."""
    a = m + 1
    sigma = s * m - t
    assert (2 * m * sigma) % a == 0
    e = (2 * m * sigma) // a
    delta = fac(m - 1) * sigma
    pi = fac(m - 1)
    npr = (delta * alpha * beta - t - e) // D
    return e, delta, pi, npr


def main():
    zs = enumerate_survivors(18)
    print("zero-deep survivors", len(zs))
    matches = []
    for r in zs:
        ok, B = is_C8_head(r["head"])
        if ok:
            matches.append((B, r))
    print("exact C8 head matches", len(matches))
    # Thm 18D: H>0 ⇒ v2(H)<8
    def v2(n):
        if n <= 0:
            return -1
        c = 0
        while n % 2 == 0:
            n //= 2
            c += 1
        return c

    pos = [r for r in zs if r["head"] > 0]
    print(
        "H>0 count",
        len(pos),
        "max v2(H)",
        max((v2(r["head"]) for r in pos), default=None),
    )
    signs = Counter(
        "pos" if r["head"] > 0 else "neg" if r["head"] < 0 else "zero" for r in zs
    )
    print("head signs", dict(signs))

    print("\n--- sample rows ---")
    for r in zs[:12]:
        print(
            f"m={r['m']} head={r['head']} npr={r['npr']} Np={r['Np']} "
            f"e={r['e']} sigma={r['sigma']} D={r['D']}"
        )

    # Algebraic target for zero-deep:
    # e = 2m sigma / a
    # npr = (delta*alpha*beta - t - e)/D
    # Np = cmp*(m)! + cm1p*(m-1)! + 0 deep = (m-1)! * (cmp*m + cm1p)
    # head = Np - npr
    print("\n--- zero-deep head algebra check ---")
    for r in zs[:5]:
        m, a, s, t = r["m"], r["a"], r["s"], r["t"]
        sigma = r["sigma"]
        e_cf = (2 * m * sigma) // a
        assert e_cf == r["e"]
        Np_cf = fac(m - 1) * (r["cmp"] * m + r["cm1p"])
        assert Np_cf == r["Np"], (Np_cf, r["Np"])
        # npr * D = delta*alpha*beta - t - e
        assert r["npr"] * r["D"] == r["delta"] * r["alpha"] * r["beta"] - t - r["e"]

    # Try to prove head never C8: factor head
    print("\n--- factor heads (pos) ---")
    for r in zs:
        if r["head"] <= 0:
            continue
        h = r["head"]
        # remove factorials
        f = fac(r["m"] - 1)
        print(
            f"m={r['m']} head={h} head/(m-1)!={h/f:.6f} "
            f"sigma={r['sigma']} e={r['e']} cmp={r['cmp']} cm1p={r['cm1p']}"
        )
        if r["m"] >= 10:
            break

    # Search identity for head * D
    print("\n--- head*D expansion ---")
    for r in zs[:8]:
        m = r["m"]
        D, Np, npr = r["D"], r["Np"], r["npr"]
        # head*D = Np*D - (delta*a*b - t - e)
        expr = Np * D - (r["delta"] * r["alpha"] * r["beta"] - r["t"] - r["e"])
        assert expr == r["head"] * D
        # Np = (m-1)! * (cmp*m + cm1p)
        # delta = (m-1)! * sigma
        # expr = (m-1)!*(cmp*m+cm1p)*D - (m-1)!*sigma*alpha*beta + t + e
        f = fac(m - 1)
        rest = (r["cmp"] * m + r["cm1p"]) * D - r["sigma"] * r["alpha"] * r["beta"]
        expr2 = f * rest + r["t"] + r["e"]
        assert expr2 == expr
        print(
            f"m={m} rest={rest} t+e={r['t']+r['e']} expr={expr} "
            f"head={r['head']}"
        )

    # Light deep
    def light(m):
        ds = [[0] * (m - 2)]
        if m >= 5:
            ds.append([1] + [0] * (m - 3))
        if m >= 6:
            ds.append([0] * (m - 3) + [1])
        return ds

    ls = enumerate_survivors(12, light)
    print("\nlight-deep survivors", len(ls))
    lm = sum(1 for r in ls if is_C8_head(r["head"])[0])
    print("light-deep C8 head matches", lm)


if __name__ == "__main__":
    main()
