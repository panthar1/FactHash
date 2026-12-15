"""
Seal: Bp|Num + bad cong + |eps|<a2/2 + eps≠0 ⇒ a2|10s ⇒ contradiction.

Step A (necessary): from δ = s m(m-2)(m-3)(m-4) - L(m+1)B
  with |δ|=12|eps|(2m+1), δ≡60s≡-12eps (mod m+1),
  get (m+1)|120s i.e. a2|10s.

Step B: a2|10s + bad-cong window ⇒ eps=0 (hence not eps≠0).
"""
import math
import sympy as sp

a2, n, t1, g = sp.symbols("a2 n t1 g", integer=True, positive=True)

# s = a2 t1 / g with g=gcd(a2,10)
# zeta0 = t1(n-1)/(3g) + 317 t1/(36 g) - 5 t1/(36 a2 g)
# = t1(n+25)/(3g) + 5 t1/(36 g) - 5 t1/(36 a2 g)

# 36 g zeta0 = 12 t1 (n+25) + 5 t1 - 5 t1 / a2
# = t1(12n + 300 + 5) - 5 t1/a2
# = t1(12n + 305) - 5 t1/a2

# For zeta0 near integer K: |36 g (zeta0 - K)| < 36 g /(72 a2) = g/(2 a2)
# |t1(12n+305) - 36 g K - 5 t1/a2| < g/(2 a2)

# Multiply by a2: |a2 t1(12n+305) - 36 g K a2 - 5 t1| < g/2

# Left side integer if... a2 t1(12n+305) - 36 g K a2 - 5 t1 is integer (yes).
# So |INTEGER| < g/2 ≤ 5.
# Possible values: integer with absolute value ≤ 4 (since g≤10, g/2≤5; strict < g/2).

# Let Int = t1 (a2(12n+305) - 5) - 36 g K a2
# |Int| < g/2

# Also eps = 36 a2^2 (zeta0 - nearest) roughly, more exactly:
# For integer zeta=K minimizing, eps = s Pn + 36 a2^2 K

def scan_a2_div_10s(a2_max=200):
    """Find any bad-cong window hit with a2|10s (eps any)."""
    hits = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        g = math.gcd(a2v, 10)
        mv = 12 * a2v - 1
        # s = (a2/g)*t1, |s|<mv ⇒ |t1| < mv * g / a2 ≈ 12 g
        t1_max = int(mv * g / a2v)  # exclusive bound roughly
        mod = 36 * a2v * a2v
        for t1v in range(-t1_max, t1_max + 1):
            if t1v == 0:
                continue
            sv = (a2v // g) * t1v
            if abs(sv) >= mv:
                continue
            for nv in range(1, mv):
                Bp = 4 * a2v * nv - 1
                if Bp <= 0 or Bp % 3 == 0:
                    continue
                Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
                r = (sv * Pn) % mod
                if r > mod - r:
                    r -= mod
                if abs(r) < a2v / 2:
                    hits.append((a2v, nv, sv, r, g, t1v, Bp))
    return hits


hits = scan_a2_div_10s(100)
print("window hits with a2|10s:", len(hits))
print("eps=0:", sum(1 for h in hits if h[3] == 0))
print("eps≠0:", sum(1 for h in hits if h[3] != 0))
print("sample:", hits[:20])

# Analytic: |t1(12n+305)a2 - 5 t1 - 36 g K a2| < g/2
# Factor t1: |t1(a2(12n+305)-5) - 36 g K a2| < g/2
# Since left is integer and g/2 ≤ 5, check when left can be 0 (only possibility for large a2 with g/2 < 1? no g≥1)

# If g=1: |Int| < 0.5 ⇒ Int=0
# If g=2: |Int| < 1 ⇒ Int=0
# If g=5: |Int| < 2.5 ⇒ Int ∈ {-2,-1,0,1,2}
# If g=10: |Int| < 5 ⇒ Int ∈ {-4..4}


def check_Int_zero_necessity(a2_max=100):
    """For window hits with a2|10s, verify Int is small and analyze."""
    results = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        gv = math.gcd(a2v, 10)
        mv = 12 * a2v - 1
        t1_max = int(mv * gv / a2v) + 1
        mod = 36 * a2v * a2v
        for t1v in range(-t1_max, t1_max + 1):
            if t1v == 0:
                continue
            sv = (a2v // gv) * t1v
            if abs(sv) >= mv or sv == 0:
                continue
            for nv in range(1, mv):
                Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
                # Find best K
                zeta0 = -sv * Pn / mod
                K = round(zeta0)
                # Int = t1(a2(12n+305)-5) - 36 g K a2
                Int = t1v * (a2v * (12 * nv + 305) - 5) - 36 * gv * K * a2v
                r = (sv * Pn) % mod
                if r > mod - r:
                    r -= mod
                if abs(r) < a2v / 2:
                    results.append((a2v, nv, sv, r, gv, t1v, Int, abs(Int) < gv / 2))
    return results


res = check_Int_zero_necessity(80)
print("\nVerified window a2|10s:", len(res))
print("Int < g/2:", sum(1 for r in res if r[7]))
print("eps=0 among them:", sum(1 for r in res if r[3] == 0))
# Show Int values for any hits
print("Int values:", sorted(set(r[6] for r in res))[:30])

# PROOF for g|2 (g=1,2): must Int=0
# Int=0: t1(a2(12n+305)-5) = 36 g K a2
# t1 a2 (12n+305) - 5 t1 = 36 g K a2
# 5 t1 = a2 (t1(12n+305) - 36 g K)
# So a2 | 5 t1
# But s = a2 t1 / g, and g=gcd(a2,10)
# a2 | 5 t1: let a2 = g a2', gcd(a2',10/g) may vary
# Since gcd(a2,10)=g, gcd(a2/g, 10/g)=1, so a2/g coprime to 10/g
# a2 | 5 t1 ⇒ (a2/g) | 5 t1 / ?? 
# a2/g | (5 t1)/gcd(5 t1, g)? Better: a2|5 t1, gcd(a2,5)|5.
# If 5∤a2, then a2|t1. But |t1|<12g ≤24, and a2≥1, for a2>|t1| only t1=±a2 with |t1|=a2<12g.
# Then s = a2/g * t1 = a2/g * (±a2) = ±a2²/g, |s|<12 a2 ⇒ a2/g < 12, OK for small.

print("\n=== Case Int=0: a2|5 t1 ===")
# From Int=0: 5 t1 = a2 * integer, a2|5 t1
