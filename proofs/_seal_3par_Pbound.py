"""For eps≠0 window hits: compute |P|=|s Rest + 12 a2 C zeta| vs |Bp|."""
import math
from collections import Counter

def scan(a2_max=40):
    out = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        mv = 12 * a2v - 1
        Cv = 24 * a2v - 1
        Rest = 576 * a2v**3 - 528 * a2v**2 - 2328 * a2v + 111
        mod = 36 * a2v * a2v
        Mv = (3 * a2v - 1) * (4 * a2v - 1) * (12 * a2v - 5) * (12 * a2v - 1)
        for nv in range(1, mv):
            Bp = 4 * a2v * nv - 1
            if Bp <= 0 or Bp % 3 == 0:
                continue
            Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
            for sv in range(-mv + 1, mv):
                if sv == 0:
                    continue
                r = (sv * Pn) % mod
                if r > mod - r:
                    r -= mod
                if abs(r) >= a2v / 2:
                    continue
                eps = r
                # zeta = (eps - s Pn) / mod  exactly
                assert (eps - sv * Pn) % mod == 0
                zeta = (eps - sv * Pn) // mod
                P = sv * Rest + 12 * a2v * Cv * zeta
                Num = sv * Mv + eps * Cv
                out.append(
                    dict(
                        a2=a2v,
                        n=nv,
                        s=sv,
                        eps=eps,
                        Bp=Bp,
                        P=P,
                        Num=Num,
                        Bp_div_P=(P % Bp == 0),
                        Bp_div_Num=(Num % Bp == 0),
                        absP=abs(P),
                        absBp=abs(Bp),
                        P_lt_Bp=abs(P) < abs(Bp),
                    )
                )
    return out


data = scan(25)
enz = [d for d in data if d["eps"] != 0]
ez = [d for d in data if d["eps"] == 0]
print("window total", len(data), "eps0", len(ez), "eps≠0", len(enz))

# For eps≠0: does Bp ever divide P?
bp_div = [d for d in enz if d["Bp_div_P"]]
print("eps≠0 with Bp|P:", len(bp_div))

# How often |P| < |Bp|?
plt = [d for d in enz if d["P_lt_Bp"]]
print("eps≠0 with |P|<|Bp|:", len(plt), "of", len(enz))
print("among those Bp|P (should force P=0):", sum(1 for d in plt if d["Bp_div_P"]))

# For eps≠0 with |P| >= |Bp|: could Bp|P with P≠0
big = [d for d in enz if not d["P_lt_Bp"]]
print("eps≠0 with |P|≥|Bp|:", len(big))
print("among those Bp|P:", sum(1 for d in big if d["Bp_div_P"]))

# Ratio |P|/|Bp| distribution for eps≠0
ratios = sorted(d["absP"] / d["absBp"] for d in enz)
print("ratio |P|/|Bp| min/median/max:", ratios[0], ratios[len(ratios)//2], ratios[-1])

# For eps=0: Bp|P rate
print("\neps=0 Bp|P:", sum(1 for d in ez if d["Bp_div_P"]), "of", len(ez))
print("eps=0 Bp|Num:", sum(1 for d in ez if d["Bp_div_Num"]), "of", len(ez))

# CRITICAL CHECK: is P related to Num by P = Num / something?
# From theory P should satisfy Bp|P iff Bp|Num
mismatch = [d for d in data if d["Bp_div_P"] != d["Bp_div_Num"]]
print("mismatch Bp|P vs Bp|Num:", len(mismatch))

# For eps≠0, show |P| mod Bp never 0 — and lower bound
rems = []
for d in enz:
    r = d["P"] % d["Bp"]
    if r > d["Bp"] - r:
        r -= d["Bp"]
    rems.append(abs(r))
print("eps≠0 |P mod Bp| min:", min(rems) if rems else None)

# Analytic: when eps≠0, P = ?
# P = s Rest + 12 a2 C zeta
# zeta = (eps - s Pn)/mod
# P = s Rest + 12 a2 C (eps - s Pn)/mod
# = [s Rest * 36 a2^2 + 12 a2 C eps - 12 a2 C s Pn] / (36 a2^2)
# = [s (Rest * 36 a2^2 - 12 a2 C Pn) + 12 a2 C eps] / (36 a2^2)

# Num = s M + eps C
# Relation P vs Num?
