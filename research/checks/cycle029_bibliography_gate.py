#!/usr/bin/env python3
"""Contrôles du cycle 029.

La revue 6163035843 confirme B35, les congruences (15)–(16) et X77.
L'identité n - Φ_t = 2^t T^t(n) / 3^{O(t)} est prouvée par récurrence
dans le cycle. Ce script la vérifie sur un rectangle fini, ainsi que
la valuation exacte et l'assemblage des sommes partielles. Il ne lit
pas le PDF de la bibliographie, et il ne prouve pas H16.

Usage : python3 research/checks/cycle029_bibliography_gate.py
"""

from __future__ import annotations

import math


def T(n: int) -> int:
    if n % 2:
        return (3 * n + 1) // 2
    return n // 2


def v2(n: int) -> int:
    n = abs(n)
    if n == 0:
        return 10**9
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def reduce(num: int, den: int) -> tuple[int, int]:
    g = math.gcd(abs(num), den)
    return num // g, den // g


def prefix(n0: int, steps: int) -> tuple[int, int, int, int]:
    """Somme Φ des uns strictement avant steps, puis l'état et O(steps)."""
    n = n0
    num = 0
    den = 1
    odds = 0
    for i in range(steps):
        if n % 2:
            odds += 1
            num = num * 3**odds - (1 << i) * den
            den *= 3**odds
            num, den = reduce(num, den)
        n = T(n)
    return num, den, n, odds


def passes() -> list[str]:
    out: list[str] = []

    identity_ok = True
    valuation_ok = True
    for n0 in range(-40, 257):
        limit = 64 if n0 > 0 else 24
        for t in range(0, limit + 1):
            num, den, nt, odds = prefix(n0, t)
            if den % 2 == 0:
                identity_ok = False
                break
            # (n0 - Φ) * 3^O = 2^t * n_t, avec Φ = num/den.
            left = (n0 * den - num) * 3**odds
            right = den * (1 << t) * nt
            if left != right:
                identity_ok = False
                break
            if nt != 0 and v2(n0 * den - num) - v2(den) != t + v2(nt):
                valuation_ok = False
                break
        if not identity_ok or not valuation_ok:
            break
    if identity_ok:
        out.append(
            "PASS identité : n - Φ_t = 2^t T^t(n) / 3^{O(t)} "
            "pour -40≤n≤256 et t jusqu'à 64 si n>0"
        )
    else:
        out.append(f"FAIL identité en n={n0}, t={t}")
    if valuation_ok and identity_ok:
        out.append(
            "PASS valuation exacte t+v_2(T^t(n)) lorsque l'état n'est pas nul"
        )
    else:
        out.append(f"FAIL valuation en n={n0}, t={t}")

    # Toute orbite qui atteint 1 entre ensuite dans 1→2. Sur ce cycle,
    # le membre de droite croît comme (4/3)^{s/2}.
    n = 27
    seen = None
    for t in range(80):
        if n == 1:
            seen = t
            break
        n = T(n)
    grows = False
    if seen is not None:
        num, den, nt, _odds = prefix(27, seen)
        num2, den2, nt2, _odds2 = prefix(27, seen + 20)
        earlier = abs((27 * den - num) * den2)
        later = abs((27 * den2 - num2) * den)
        grows = nt == 1 and nt2 == 1 and later > earlier
    if seen == 70 and grows:
        out.append(
            "PASS l'orbite de 27 atteint 1 au rang 70, et le membre de droite "
            "est plus grand vingt pas plus tard"
        )
    else:
        out.append(f"FAIL croissance après 1, rang {seen}")

    # Assemblage : 510 mots de longueur 1 à 8, puis 1020 prolongements.
    assembly_ok = True
    words = 0
    extensions = 0
    for ell in range(1, 9):
        mod = 1 << ell
        for mask in range(1 << ell):
            num, den, _, _ = prefix_mask(mask, ell)
            if den % 2 == 0:
                assembly_ok = False
                break
            residue = (num % mod) * pow(den % mod, -1, mod) % mod
            state = residue
            for i in range(ell):
                if state % 2 != (mask >> i) & 1:
                    assembly_ok = False
                    break
                if state % 2:
                    state = (3 * state + 1) // 2
                else:
                    state //= 2
            if not assembly_ok:
                break
            words += 1
            for bit in (0, 1):
                num2, den2, _, _ = prefix_mask(mask | (bit << ell), ell + 1)
                diff_num = num2 * den - num * den2
                diff_den = den * den2
                diff_num, diff_den = reduce(diff_num, diff_den)
                if bit == 0:
                    if diff_num != 0:
                        assembly_ok = False
                        break
                elif v2(diff_num) - v2(diff_den) != ell:
                    assembly_ok = False
                    break
                extensions += 1
            if not assembly_ok:
                break
        if not assembly_ok:
            break
    if assembly_ok and words == 510 and extensions == 1020:
        out.append(
            "PASS assemblage : 510 résidus reproduisent le mot, "
            "et 1020 prolongements ont une différence nulle ou de valuation ℓ"
        )
    else:
        out.append(
            f"FAIL assemblage {words} {extensions} ell={ell} mask={mask}"
        )

    # L'annotation Matthews–Watts demande le produit des pentes > d^d.
    # Pour T, les pentes sont 1 et 3, et d=2.
    if 1 * 3 < 2**2:
        out.append(
            "PASS pour T, le produit des pentes vaut 3, strictement inférieur à 4"
        )
    else:
        out.append("FAIL produit des pentes")

    return out


def prefix_mask(mask: int, ell: int) -> tuple[int, int, int, int]:
    num = 0
    den = 1
    odds = 0
    for i in range(ell):
        if (mask >> i) & 1:
            odds += 1
            num = num * 3**odds - (1 << i) * den
            den *= 3**odds
            num, den = reduce(num, den)
    return num, den, 0, odds


def main() -> None:
    for line in passes():
        print(line)


if __name__ == "__main__":
    main()
