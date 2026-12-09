"""What D values actually appear for DB survivors? Digit-feasibility."""
import math


def vf1_window(a, s):
    # v = -120s + a vf, |v|<=a-5, vf even = 2 vf1
    # | -120s + 2 a vf1 | <= a-5
    center = 60.0 * s / a  # for vf1: 2a vf1 ≈ 120 s, vf1 ≈ 60s/a
    # Actually vf1 from 5s/a2 with a=12 a2: 
    pass


# For a=204, m=203, D=2(a-2)=404
# positions between m-1=202 and m-5=198: 201,200,199
# max U: 202,201,200. None >= 404.

# Maybe gap-4 slots are (m-1,m-4) with only TWO middle? But text says (m-1,m-5).

# Or D runs over ALL divisors of W0 with D≡-4 (mod a), and D=2(a-2) is one candidate
# that need NOT be a single digit — wait it must be.

# Check: perhaps U_k can be up to k! or something else? No, factoradic digit c_k in 0..k, U=c+1 in 1..k+1.

# Alternative: Y,B,D are NOT required to be single-position; the Horner expansion
# groups several digits into effective Y,B,D blocks?
# s_D = (((A+1)Y+1)B+1)D+1 suggests four factors A,Y,B,D.

# Look at survivor (203,181): compute W0 and its divisors ≡ -4 (mod a)
a = 204
m = 203
s = 181
a2 = 17
vf1 = 53  # from earlier
v = -120 * s + 2 * a * vf1
P4 = (m - 1) * (m - 2) * (m - 3) * (m - 4)
d1 = s * P4 + v
kappa = 2 * d1 // a
W0 = -m * kappa + v
print("v", v, "kappa", kappa, "W0", W0)
print("W0 / 2(a-2)", W0 / (2 * (a - 2)))

# Digit-feasible D ≡ -4 (mod a) with 1 <= D <= (m-2)+1 = m-1 = 202 (highest middle)
# D = a n_D - 4, 1<= a n_D - 4 <= m-1=203? 
# a n_D <= 207, n_D <= 207/204 = 1.01, so n_D=1, D=200.
# Only feasible D is a-4=200!

D_feas = a - 4
print("feasible D", D_feas, "W0%D", W0 % D_feas)

# So the "dominant" D=2(a-2) is NOT digit-feasible!
# Unless middle includes higher positions... 

# If Y is at m-2 (max U=m-1), B at m-3 (max m-2), D at m-4 (max m-3):
# D=a-4=m-3 exactly max for n_D=1.

# Then the proof's focus on D=2(a-2) would be a RED HERRING for actual factoradic,
# OR n_D=2 is used when D is allowed as composite/block.

# Check text again: "D=2(a-2) (the case n_D=2, which covers every DB-survivor except (36,21))"
# So they claim DB-survivors have n_D=2. But that violates digit bounds!

# UNLESS a ≠ m+1. In some sections a is the shared gcd or deep product modulus?
# From (x.a): a|H4, and a is used as m+1 typically since primary aπ|2mδ with a=m+1.

print("m+1", m + 1, "a", a)

# Perhaps U_D = D is not bounded by position+1 when using the "offset" form
# in the packaging where Y,B,D absorb carries? Unlikely.

# Check (36,21): m=36, a=37 prime. D=2(35)=70. Middle positions 35,34,33? 
# slots (35,31), middle 34,33,32 max U 35,34,33. D=70 > 35. Still bad.

# WAIT. Maybe Y,B,D are the *quotients* in the cascade, not the digits themselves?
# But text says "middle digits Y,B,D (residues -2,-3,-4)".

# Or residue -4 means D ≡ -4 (mod a) where D is the digit *product* of the lower-middle?
print("bracket etc")
# From W0 = -(a-2)*bracket, so D dividing W0 with D≡-4 (mod a).
# Possible D values: ..., a-4, 2a-4, 3a-4, ... 
# For digit U_D=D, only a-4 fits.

# Let me check if survivors use D=a-4:
print("W0%(a-4)", W0 % (a - 4))
print("W0%(2*(a-2))", W0 % (2 * (a - 2)))
