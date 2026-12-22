import random
from fractions import Fraction
rng = random.Random(20250)
for _ in range(5000):
    P = Fraction(rng.randint(100, 5000), 1); u0 = Fraction(rng.randint(20, 60), 100); u1 = u0 + Fraction(rng.randint(1, 39), 100)
    assert P * u1 - P * u0 == P * (u1 - u0) > 0
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(20, 150), 1); p0 = p1 + Fraction(rng.randint(20, 400), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(10000, 100) - Fraction(10000, 500) == 80
print("HLTH-20250 VERIFY_ALL_PASS (5000 trials)")
