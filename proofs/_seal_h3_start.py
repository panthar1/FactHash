"""H≥3 same-c_m: start from Thm 21 master identity + factorials."""
import sympy as sp

# Theorem 21:
# κ - κ' = U_m (n π - n' π') + (Q - Q') - 2m δ
# Collision: U_m (n'π' - nπ) + (Q' - Q) = -2m δ
# Or: α(n'π' - nπ) + ΔR = -2m δ / a
#
# For Hamming-3: three slots differ. Say positions i < j < k < m
# (or including patterns with top involvement).
#
# Factorial packaging: π = prod U_r for r < m
# When digits differ at three places, π'/π is a ratio of three U-pairs.
#
# c_g style: for a "gap" pattern among three slots, the Horner carry
# produces (g+1)! type coefficients.

# First classify H3 patterns by which slots differ.
# Oriented: c_p > c_p', and the other two compensate.

print("=== H3 pattern taxonomy ===")
# Slots 0..m-1 (or 1..m); U_k = a c_k + k + 1
# Hamming-3: exactly three indices with c ≠ c'

# Master: α(n'π' - nπ) + ΔR + 2m δ / a = 0
# For C8: δ related to N-N' = 256^{B-L}(n-n') etc.

# Secondary C* = -K/(α D) style generalization for three slots.

# Probe: for small m, enumerate H3 same-c_m pairs with primary
# and check if C* can be C8.


def factoradic_digits(N, m):
    """Return digits c_1..c_m for N in factoradic (c_k in 0..k)."""
    digits = [0] * (m + 1)
    for k in range(m, 0, -1):
        digits[k] = N % (k + 1)
        N //= k + 1
    return digits  # digits[1..m]


def from_digits(digits, m):
    N = 0
    for k in range(1, m + 1):
        N = N * (k + 1) + digits[k]
    return N


def unique_vals(digits, m, a):
    return [0] + [a * digits[k] + k + 1 for k in range(1, m + 1)]


def kappa_from(digits, m, a):
    """Compute κ via Horner / UniqueVal product form if available.
    Fallback: use FactHash-style if we can import."""
    U = unique_vals(digits, m, a)
    # P = prod U_k, Q = Horner sum — use recursive
    # From paper: κ = Q + n(P - 2m) with n related to...
    # Simpler: try import FactHash
    return None


# Import FactHash
import sys

sys.path.insert(0, r"c:\Users\bobby\Desktop\FactHash")
try:
    import FactHash as FH

    print("FactHash loaded", dir(FH)[:20])
except Exception as e:
    print("FactHash import failed:", e)

# Enumerate small H3 collisions abstractly
def hamming(d1, d2, m):
    return sum(1 for k in range(1, m + 1) if d1[k] != d2[k])


def scan_h3_affine(m_max=12, n_max=5):
    """Find same-c_m H3 pairs with κ equal for some affine n (seed)."""
    # This requires κ(n, digits). Check FactHash API.
    return []


# Check FactHash API
if "FH" in dir() or "FactHash" in sys.modules:
    import FactHash as FH

    attrs = [a for a in dir(FH) if not a.startswith("_")]
    print("attrs:", attrs)
