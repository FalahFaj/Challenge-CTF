#!/usr/bin/env python3
"""
Verification script demonstrating why naive base-10 packing fails on Countach
due to the 53-bit significand (~15.95 decimal digits) limit of IEEE-754 float64.
"""
import random


def test_naive_decimal_packing(trials=100):
    corrupted = 0
    for t in range(1, trials + 1):
        a, b, c = random.randint(1, 15), random.randint(1, 15), random.randint(1, 15)
        x0, x1, x2 = random.sample(range(1, 16), 3)
        y0 = a * x0**2 + b * x0 + c
        y1 = a * x1**2 + b * x1 + c
        y2 = a * x2**2 + b * x2 + c

        # Naive decimal packing (requires 2 + 4 + 2 + 4 + 2 + 4 = 18 decimal digits):
        # x0 * 10^0 + y0 * 10^-4 + x1 * 10^-6 + y1 * 10^-10 + x2 * 10^-12 + y2 * 10^-16
        val = (
            x0 * 1e0
            + y0 * 1e-4
            + x1 * 1e-6
            + y1 * 1e-10
            + x2 * 1e-12
            + y2 * 1e-16
        )
        v_str = str(val)
        reconstructed = int(round(float(v_str) * 1e16))

        rec_y2 = reconstructed % 10000
        reconstructed //= 10000
        rec_x2 = reconstructed % 100
        reconstructed //= 100
        rec_y1 = reconstructed % 10000
        reconstructed //= 10000
        rec_x1 = reconstructed % 100
        reconstructed //= 100
        rec_y0 = reconstructed % 10000
        rec_x0 = reconstructed // 10000

        if (rec_x0, rec_y0, rec_x1, rec_y1, rec_x2, rec_y2) != (x0, y0, x1, y1, x2, y2):
            corrupted += 1
            if corrupted <= 5:
                print(
                    f"[Trial {t:3d}] CORRUPTED! True y2={y2:04d}, Recovered y2={rec_y2:04d} "
                    f"(float={v_str})"
                )

    print(f"\n[!] Naive base-10 packing failed in {corrupted}/{trials} single rounds!")
    print(
        f"[!] Probability of passing 16 consecutive rounds with naive base-10: "
        f"{((trials - corrupted) / trials) ** 16:.8f}"
    )
    assert corrupted > 0, "Expected naive base-10 packing to fail due to IEEE-754 precision!"


if __name__ == "__main__":
    test_naive_decimal_packing()
