"""
Lean-ready seals for soft gaps B.4–B.8.
Probes only: UniqueVal bounds, Wilson residues, gap patterns, smooth inventories.
No O(m^6) digit sweeps.
"""
from __future__ import print_function
import math
from collections import Counter


def R_bullet(m):
    a = m + 1
    Umax = (a + 1) * (m - 1) + 1
    P = (m - 3) + (m - 2) ** 2 + (m - 1) ** 2 * (m - 2)
    return (m - 3) + (m - 2) * Umax + (m - 3) * Umax + m * (2 * P) // a


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def lpf(n):
    n = abs(int(n))
    best = 1
    d = 2
    while d * d <= n:
        while n % d == 0:
            best = d
            n //= d
        d += 1
    if n > 1:
        best = n
    return best


def odd_part(n):
    n = abs(int(n))
    while n % 2 == 0:
        n //= 2
    return n


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


# ---------------------------------------------------------------------------
# Item 4: F-smooth / ratio m>=64 — UniqueVal size kill (no soft induction)
# ---------------------------------------------------------------------------
def probe_item4():
    print("=== Item 4: F-smooth size kill / ratio envelope ===")
    print("R_bullet(m) and Q0-thresholds for odd(Um)>=1,3,m+1:")
    for m in [64, 80, 100, 127, 128, 256]:
        Rb = R_bullet(m)
        a = m + 1
        # F-smooth => |1+ell Um| >= 256*odd(Um)-1
        # worst (smallest) Q0 is 255 when odd(Um)=1
        # typical cm=0: Um=a, odd(Um)=odd(a)
        Um0 = a
        Q0 = 256 * odd_part(Um0) - 1
        print(
            "m",
            m,
            "R•",
            Rb,
            "R/255",
            round(Rb / 255.0, 3),
            "cm0 Q0",
            Q0,
            "R/Q0",
            round(Rb / float(Q0), 3),
            "2(m-2)(m-1)",
            2 * (m - 2) * (m - 1),
            "unit floor beats R/Q0(cm0)?",
            2 * (m - 2) * (m - 1) > Rb / float(Q0),
        )

    # Power-of-two Um inventory: m+1 and (cm+1) both powers of 2
    print("\nPower-of-2 Um candidates (odd(Um)=1) for 64<=m<=512:")
    pow2_um = []
    for s in range(7, 10):  # m+1 = 128,256,512
        a = 1 << s
        m = a - 1
        if m < 64:
            continue
        for t in range(0, s + 1):
            cm = (1 << t) - 1
            if cm > m:
                continue
            Um = a * (cm + 1)
            assert odd_part(Um) == 1
            g = gcd(Um, 256)
            ell_min = 256 // g
            Q0 = ell_min * Um - 1
            pow2_um.append((m, cm, Um, Q0, R_bullet(m) / float(Q0)))
    for row in pow2_um:
        print("  (m,cm,Um,Q0,R/Q0)=", row)

    # Unit-delta exclusion check (Diophantine core; Lean: unitPackModForm_ne_zero)
    print("\nUnit-delta exclusion m>=20: e1-3e2+6e3 !=0 for ei in {+/-1}:")
    bad = 0
    for e1 in (-1, 1):
        for e2 in (-1, 1):
            for e3 in (-1, 1):
                if e1 - 3 * e2 + 6 * e3 == 0:
                    bad += 1
    print("  vanishing patterns", bad, "(expect 0)")

    # Homogeneous |delta1| at U'=slot+1, pack-gated, |D|<=6
    print("\nHomogeneous |delta1| at U'=slot+1, |D|<=6, pack-gated:")
    for m in [64, 80, 100, 128]:
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        Ui, Uj, Uk = i + 1, j + 1, k + 1
        best = None
        n_pack = 0
        for Di in range(-6, 7):
            if Di == 0:
                continue
            for Dj in range(-6, 7):
                if Dj == 0:
                    continue
                for Dk in range(-6, 7):
                    if Dk == 0:
                        continue
                    if max(abs(Di), abs(Dj), abs(Dk)) < 2:
                        continue
                    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
                    if pack <= 0 or (2 * pack) % a != 0:
                        continue
                    n_pack += 1
                    Lam = Di * Uj * Uk + Dj * Ui * Uk + Dk * Ui * Uj
                    Q = Di * Dj * Uk + Di * Dk * Uj + Dj * Dk * Ui
                    cub = Di * Dj * Dk
                    d1 = abs(Lam + a * Q + a * a * cub)
                    if best is None or d1 < best:
                        best = d1
        print(
            "  m",
            m,
            "pack patterns",
            n_pack,
            "min|d1|",
            best,
            "R/255",
            round(R_bullet(m) / 255.0, 3),
            "min>R/255",
            best is not None and best > R_bullet(m) / 255.0,
        )


# ---------------------------------------------------------------------------
# Item 5: non-smooth first-order contradiction
# ---------------------------------------------------------------------------
def probe_item5():
    print("\n=== Item 5: non-smooth first-order branches ===")
    print("Identity: Um*S + er = ed*(t*Um + 1), S=F'*mu*Vp")
    print("If p|ed, p>m-3, p!~(Um mu Vp): LHS≡er, RHS≡0 => p|er => p|R1")
    print("Boxed Um*F*mu*V + 2*R1 ≡ 0 (mod p) + p|R1 => Um F mu V ≡0 => contrad.")
    for m in [64, 100, 256]:
        a = m + 1
        P = (m - 3) + (m - 2) ** 2 + (m - 1) ** 2 * (m - 2)
        mu_max = 2 * P // a
        Umax = (a + 1) * (m - 1) + 1
        Rwo = (m - 3) + (m - 2) * Umax + (m - 3) * Umax
        print(
            "m",
            m,
            "mu_max",
            mu_max,
            "Umax",
            Umax,
            "p>m-3 & p|mu => p<=mu_max (gap",
            mu_max - (m - 3),
            ")",
        )
        # p|mu branch: |m mu| dominates R1 linear form
        # |R1| >= m|mu| - Rwo >= m(m-2) - Rwo for p>=m-2
        for p in [m - 2, m - 1, m + 1, mu_max]:
            if p <= m - 3:
                continue
            R1_low = m * p - Rwo
            print("  p", p, "R1_low=m*p-Rwo", R1_low, "positive?", R1_low > 0)


# ---------------------------------------------------------------------------
# Item 6: Wilson leading coef / bad m residues
# ---------------------------------------------------------------------------
def probe_item6():
    print("\n=== Item 6: Wilson A and leading coef in Dk ===")
    print("A ≡ -((k+1)!)^{-1} (mod p); leading vanishes iff m ≡ -inv(1+2B) (mod p)")
    print("B=(k+1)(k!)^2; residual i<=4 => k<=6")
    nd8 = []  # (k,p,bad_residue)
    for k in range(2, 7):
        B = (k + 1) * (math.factorial(k) ** 2)
        denom = 1 + 2 * B
        print("k", k, "B", B, "1+2B", denom)
        for p in range(k + 2, 60):
            if not is_prime(p):
                continue
            if denom % p == 0:
                # leading * (k+1)! ≡ m-a ≡ -1 (mod p) — never 0
                print("  p", p, "denom≡0: leading ≡ -1/unit NEVER vanishes")
                continue
            inv = pow(denom % p, p - 2, p)
            bad_r = (-inv) % p
            if bad_r == 0:
                continue  # p|m excluded by Bertrand choice p!~m
            nd8.append((k, p, bad_r))
            if p <= 37:
                print("  p", p, "bad m ≡", bad_r, "(mod p)")
    print("ND8 inventory size (k,p,bad_r) with p<60:", len(nd8))
    # Bertrand witness exists for residual k<=6, m>=12
    print("Bertrand witness k<=6, m>=12 (prime in (k+1,m]):")
    missing = []
    for k in range(2, 7):
        for m in range(max(12, k + 2), 80):
            found = None
            for p in range(k + 2, m + 1):
                if is_prime(p) and m % p != 0:
                    found = p
                    break
            if found is None:
                missing.append((k, m))
    print("  missing Bertrand+p!~m:", missing[:10], "count", len(missing))


# ---------------------------------------------------------------------------
# Item 7: non-consec gap-smooth classification
# ---------------------------------------------------------------------------
def probe_item7():
    print("\n=== Item 7: non-consec k=m-1 always gaps m-3 or m-2 ===")
    # Every non-top-consec triple with k=m-1 omits m-3 or m-2 (or both)
    print("Structural: top-consec is exactly {m-3,m-2,m-1}; else gap at m-3 and/or m-2")
    gap_smooth = []
    for m in range(12, 121):
        # odd member of {m-1,m-2}
        odd_u = m - 1 if (m - 1) % 2 else m - 2
        even_u = m - 2 if odd_u == m - 1 else m - 1
        if not is_prime(odd_u):
            gap_smooth.append((m, odd_u, even_u, lpf(odd_u), lpf(even_u)))
    print("gap-smooth m (odd U composite), 12..120: count", len(gap_smooth))
    print("  first 20:", gap_smooth[:20])
    # ND9 threshold: through m=40 gap-smooth list is finite and small
    print("  m<=40 gap-smooth:", [(m, o) for m, o, e, lo, le in gap_smooth if m <= 40])


# ---------------------------------------------------------------------------
# Item 8: shared deep c_{m-1}=c≠0
# ---------------------------------------------------------------------------
def probe_item8():
    print("\n=== Item 8: U=(m+1)(c+1)-1 large prime factor / smooth ND ===")
    bad = []
    good_prime = 0
    for m in range(5, 81):
        for c in range(1, m):
            Uval = (m + 1) * (c + 1) - 1
            lp = lpf(Uval)
            if lp <= m - 2:
                bad.append((m, c, Uval, lp))
            else:
                good_prime += 1
    print("m=5..80: large-prime-ok", good_prime, "smooth leftovers", len(bad))
    print("smooth by m (top):", Counter(b[0] for b in bad).most_common(12))
    # ND10: explicit inventory m<=24
    small = [(m, c, U) for m, c, U, p in bad if m <= 24]
    print("ND10 inventory m<=24 count", len(small))
    print("  ", small)
    # Identity check
    print("Identity U=a*c+m = (m+1)(c+1)-1:")
    ok = all(
        (m + 1) * c + m == (m + 1) * (c + 1) - 1
        for m in range(5, 40)
        for c in range(1, m)
    )
    print("  holds", ok)


def main():
    probe_item4()
    probe_item5()
    probe_item6()
    probe_item7()
    probe_item8()
    print("\n=== ALL PROBES DONE ===")


if __name__ == "__main__":
    main()
