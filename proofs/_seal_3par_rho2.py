"""Efficient scan: only s where ||zeta0|| < 1/(72 a2), then test Bp|Num."""
import math
from collections import defaultdict


def centered_mod(a, m):
    r = a % m
    if r > m // 2:
        r -= m
    return r


def scan(a2_max=60, n_cap=None):
    stats = defaultdict(int)
    surv = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        Mv = (3 * a2v - 1) * (4 * a2v - 1) * (12 * a2v - 5) * (12 * a2v - 1)
        mv = 12 * a2v - 1
        n_hi = mv - 1 if n_cap is None else min(mv - 1, n_cap)
        for nv in range(1, n_hi + 1):
            Bp = 4 * a2v * nv - 1
            if Bp <= 0 or Bp % 3 == 0:
                continue
            d = math.gcd(24 * a2v - 1, abs(nv - 6))
            assert d == math.gcd(24 * a2v - 1, Bp)
            # Pn = 12 a2^2 (1-n) - 317 a2 + 5
            Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
            # Need || s Pn / (36 a2^2) || < 1/(72 a2)
            # I.e. || s Pn ||_{36 a2^2} < a2/2
            mod = 36 * a2v * a2v
            thresh = a2v / 2
            # s * Pn ≡ small (mod mod). Solve for s.
            # Let gP = gcd(Pn, mod). Need gP divides the target residue.
            gP = math.gcd(abs(Pn), mod)
            # We need s Pn = q * mod + eps with |eps|<thresh
            # For each possible eps in (-thresh, thresh) with eps ≡ ... actually
            # Brute s is OK for a2≤60 (m≤719): m * n_hi could be large.
            # Better: s runs, but only those with small ||s Pn / mod||.
            # Use: s ≡ eps * inv(Pn) (mod mod/gP) for |eps|<thresh and gP|eps.
            if Pn % mod == 0:
                # Pn ≡ 0 mod mod: then eps = s*0 = 0 always for any zeta? 
                # Actually if mod|Pn, then eps = s Pn + mod * zeta' with zeta'=zeta, 
                # min |eps| = 0 by choosing zeta = -s Pn/mod. Always in window!
                # Then eps can be 0.
                for sv in range(1, mv):
                    stats["Pn_0_mod"] += 1
                    eps_v = 0  # achievable
                    # vf1 check: eps≡5s (mod a2)
                    if (5 * sv) % a2v != 0:
                        continue
                    Num = sv * Mv  # + 0
                    if Num % Bp == 0:
                        vf1 = (5 * sv) // a2v
                        v = -120 * sv + 24 * a2v * vf1
                        surv.append((a2v, nv, sv, 0, v, Bp, d, "Pn0"))
                continue

            # For general: iterate possible eps values that are ≡ 0? No —
            # eps = s Pn + mod * zeta, so eps ≡ s Pn (mod mod).
            # Faster approach: for s=1..m-1, compute rem = centered(s*Pn, mod)
            # Skip if |rem|>=thresh. a2=60, m=719, n up to 718: ~60*700*700/2 huge.
            # Need smarter.

            # Diophantine: find s with |s Pn mod mod| < thresh.
            # This is |s * (Pn/gP) mod (mod/gP)| < thresh/gP  after scaling... 
            # Actually solutions s are in arithmetic progressions when we fix target residue.

            # For |eps|<thresh to be possible: need some integer e with |e|<thresh
            # and e ≡ 0 (mod gP)? No: e = s Pn - mod zeta, so gP | e only if... 
            # s Pn - mod zeta always divisible by gP=gcd(Pn,mod). Yes e ≡ 0 (mod gP).
            # So possible eps are multiples of gP with |eps|<thresh.
            # If gP >= thresh (i.e. gP ≥ a2/2), only eps=0 possible.
            if gP > thresh + 1e-9:
                # only eps=0, need mod|s Pn, i.e. (mod/gP)|s(Pn/gP) with gcd(Pn/gP,mod/gP)=1
                # so (mod/gP)|s.
                step = mod // gP
                # |s| < m, s multiple of step
                if step >= mv:
                    stats["no_s_for_eps0"] += 1
                    continue
                for sv in range(step, mv, step):
                    for sgn in (1, -1):
                        s2 = sgn * sv
                        if abs(s2) >= mv or s2 == 0:
                            continue
                        # eps=0
                        if (5 * s2) % a2v != 0:
                            continue
                        Num = s2 * Mv
                        if Num % Bp == 0:
                            vf1 = (5 * s2) // a2v
                            v = -120 * s2 + 24 * a2v * vf1
                            surv.append((a2v, nv, s2, 0, v, Bp, d, "gP_large"))
                continue

            # gP ≤ thresh: possible eps = 0, ±gP, ±2gP, ... 
            # For each target eps_t with |eps_t|<thresh, gP|eps_t:
            # s Pn ≡ eps_t (mod mod)
            # s (Pn/gP) ≡ eps_t/gP (mod mod/gP)
            # inv of Pn/gP mod mod/gP exists.
            Pn1 = Pn // gP
            mod1 = mod // gP
            try:
                inv = pow(Pn1, -1, mod1)
            except ValueError:
                stats["no_inv"] += 1
                continue
            max_k = int(thresh / gP)
            for k_eps in range(-max_k, max_k + 1):
                eps_t = k_eps * gP
                if abs(eps_t) >= thresh and eps_t != 0:
                    continue
                # s ≡ (eps_t/gP) * inv (mod mod1)
                s0 = ((eps_t // gP) * inv) % mod1
                # s = s0 + t * mod1, |s|<mv
                # mod1 = 36 a2^2 / gP ≥ 36 a2^2 / (a2/2) = 72 a2 for gP≤a2/2
                # Typically mod1 >> m ≈ 12 a2, so at most one s in range.
                if mod1 >= mv:
                    candidates = [s0] if 1 <= s0 < mv else ([s0 - mod1] if 1 <= s0 - mod1 < mv else [])
                    # also negative s
                    cand = []
                    for sc in [s0, s0 - mod1, s0 + mod1, -s0, -(s0 - mod1)]:
                        if 1 <= abs(sc) < mv and sc != 0:
                            # verify
                            rem = centered_mod(sc * Pn, mod)
                            if abs(rem) < thresh:
                                cand.append(sc)
                    candidates = list(set(cand))
                else:
                    candidates = []
                    t = 0
                    while True:
                        sc = s0 + t * mod1
                        if abs(sc) >= mv and t > 0:
                            break
                        if 1 <= abs(sc) < mv:
                            candidates.append(sc)
                        if t > 0:
                            sc2 = s0 - t * mod1
                            if 1 <= abs(sc2) < mv:
                                candidates.append(sc2)
                        t += 1
                        if t > mv // mod1 + 2:
                            break
                    # also negatives of s0 class already covered if s0 can be neg via t
                    candidates = list(set(candidates))

                for sv in candidates:
                    stats["eps_ok"] += 1
                    # vf1 integer: eps ≡ 5s (mod a2)
                    if (eps_t - 5 * sv) % a2v != 0:
                        # Wait: eps = 5s - a2 vf1, so eps ≡ 5s (mod a2)
                        # We used eps_t as the achieved eps (with sign)
                        # Need to get actual signed eps = centered(s*Pn, mod) which equals eps_t
                        actual_eps = centered_mod(sv * Pn, mod)
                        if (actual_eps - 5 * sv) % a2v != 0:
                            stats["vf1_fail"] += 1
                            continue
                        eps_use = actual_eps
                    else:
                        eps_use = eps_t
                        actual_eps = centered_mod(sv * Pn, mod)
                        if actual_eps != eps_t:
                            # sign/centering mismatch
                            if abs(actual_eps) < thresh:
                                eps_use = actual_eps
                            else:
                                stats["center_mismatch"] += 1
                                continue
                        if (eps_use - 5 * sv) % a2v != 0:
                            stats["vf1_fail"] += 1
                            continue

                    Num = sv * Mv + eps_use * (24 * a2v - 1)
                    if Num % Bp != 0:
                        stats["Bp_fail"] += 1
                        continue
                    vf1 = (5 * sv - eps_use) // a2v
                    v = -120 * sv + 24 * a2v * vf1
                    tag = "hit"
                    surv.append((a2v, nv, sv, eps_use, v, Bp, d, tag))
                    stats["survivor"] += 1
    return surv, stats


surv, stats = scan(30, n_cap=40)
print("stats:", dict(stats))
print("total surv:", len(surv))
nz = [x for x in surv if x[4] != 0]
z = [x for x in surv if x[4] == 0]
print("v=0:", len(z), "v≠0:", len(nz))
print("v≠0 sample:", nz[:20])
print("v=0 sample:", z[:10])

# Classify v≠0 by n
from collections import Counter

print("v≠0 n counts:", Counter(x[1] for x in nz))
print("v≠0 d counts:", Counter(x[6] for x in nz))
