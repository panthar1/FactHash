"""theta in (t,s,n,j,a1); excess => theta odd."""
import sympy as sp

a1, s, n, j, t = sp.symbols("a1 s n j t", integer=True)
kappa1 = t + 8 * a1 * s - 18 * s
vf = 10 * s + 2 * a1 * t
theta = (
    -16 * a1 * j * n * s
    - 4 * a1 * kappa1
    + 4 * a1 * n * vf
    + 12 * j * s
    + kappa1
    + 32 * n * s
    - 72 * s
    - 2 * vf
)
theta = sp.expand(theta)
print("theta=", sp.factor(theta))
print("theta=", theta)
print("mod2=", sp.Poly(theta, a1, s, n, j, t, modulus=2).as_expr())

# Factor
print("factor=", sp.factor(theta))

# W and v2 analysis with t
a = 4 * a1
v = 24 * s + a * vf
v = sp.expand(v)
print("v=", v)
B = a * n - 3
Y = a * j - 2
kappa = 72 * s + a * kappa1
m = a - 1
W = sp.expand(-m * kappa + (B + 1) * v)
print("W=", sp.factor(W))

# a1*theta + s*B*Y parity for excess
expr = sp.expand(a1 * theta + s * B * Y)
print("a1*theta+sBY=", sp.factor(expr))
print("that mod 2=", sp.Poly(expr, a1, s, n, j, t, modulus=2).as_expr())
# Excess iff this is even

# When t even: theta even (from mod2=t). Is excess possible?
# When t odd: theta odd. Excess iff a1 even.

# For a|(r-4s) with r-4s = a theta/(BY):
# Need BY | a theta? No - r-4s must be integer first (yes on locus) and a|(r-4s)
# means BY | theta? Wait:
# r-4s = a theta / (BY). For this to be integer divisible by a:
# a theta / (BY) ≡ 0 mod a ⇒ theta/(BY) integer, i.e. BY|theta.
# Combined with v2: already v2(a theta/(BY)) >= v2(a) iff v2(theta)>=v2(BY)=1.

# So a|(r-4s) requires:
# (i) BY | a theta (for r-4s integer - already true)
# (ii) a | (a theta/(BY)) i.e. BY|theta
# Actually if r-4s is integer and we need a to divide it:
# a theta / (BY) = a * integer ⇒ theta/BY integer ⇒ BY|theta.

# Kill: show BY does not divide theta on excess, OR v2(theta)=0.

# Size: |BY| = |(an-3)(aj-2)| roughly a^2 n j
# |theta| ~ from formula

print("\ntheta degree analysis:")
print(sp.degree(theta, a1), sp.degree(theta, n), sp.degree(theta, j))

# Explicit theta after sub:
# Should be linear in t, etc.
th_f = sp.factor(theta)
print(th_f)

# Compute BY - theta relationship
# On the known hit a=240,a1=60,s=107,n=10,j=1,v=168
# vf from v=24s+a vf => 168=24*107+240*vf => 168=2568+240 vf => vf=-10
# vf=10s+2 a1 t => -10=1070+120 t => 120 t = -1080 => t=-9 odd. Matches theta odd.
