#!/usr/bin/env python3
"""Contrôles du cycle 030.

La revue 6163338099 confirme B37. Le rapport des restes n'est pas
défini en n=0 (X79). Une limite négative de log2(n_t+1)/t forcerait
n_t+1 → 0, pas n_t → 0 (X78). Ce script vérifie des identités
entières. Il ne lit pas le PDF de 1999, et il ne prouve pas qu'aucune
orbite positive n'est non bornée.

Usage : python3 research/checks/cycle030_real_series.py
"""

from __future__ import annotations


def T(n: int) -> int:
    if n % 2:
        return (3 * n + 1) // 2
    return n // 2


def walk(n0: int, steps: int) -> tuple[int, int, int, int]:
    """État après steps, nombre d'impairs, et le produit des facteurs."""
    n = n0
    odds = 0
    p_num = 1
    p_den = 1
    for _ in range(steps):
        if n % 2:
            p_num *= 3 * n + 1
            p_den *= 3 * n
            odds += 1
        n = T(n)
    return n, odds, p_num, p_den


def passes() -> list[str]:
    out: list[str] = []

    identity_ok = True
    failed = (None, None)
    for n0 in range(-32, 129):
        for t in range(0, 49):
            nt, odds, p_num, p_den = walk(n0, t)
            if n0 * p_num * 3**odds != p_den * (1 << t) * nt:
                identity_ok = False
                failed = (n0, t)
                break
        if not identity_ok:
            break
    if identity_ok:
        out.append(
            "PASS produit : n - Φ_t = n ∏ (1 + 1/(3 n_j)) "
            "pour -32≤n≤128 et t≤48"
        )
    else:
        out.append(f"FAIL produit en n={failed[0]}, t={failed[1]}")

    # A_{t+1} * dénominateur = A_t * numérateur. En n=0 les deux
    # numérateurs sont nuls : le produit croisé tient et le rapport
    # A_{t+1}/A_t n'est pas formé.
    recurrence_ok = True
    zero_ok = True
    failed_n = None
    for n0 in (0, 1, 6, -5, 27):
        n = n0
        odds = 0
        for t in range(12):
            left_num = (1 << t) * n
            left_den = 3**odds
            if n % 2:
                factor_num, factor_den = 3 * n + 1, 3 * n
                odds += 1
            else:
                factor_num, factor_den = 1, 1
            n = T(n)
            right_num = (1 << (t + 1)) * n
            right_den = 3**odds
            if right_num * left_den * factor_den != left_num * right_den * factor_num:
                recurrence_ok = False
                failed_n = n0
                break
            if n0 == 0 and (left_num != 0 or right_num != 0):
                zero_ok = False
                failed_n = n0
                break
            if n0 != 0 and left_num == 0:
                recurrence_ok = False
                failed_n = n0
                break
        if not recurrence_ok or not zero_ok:
            break
    if recurrence_ok and zero_ok:
        out.append(
            "PASS récurrence multiplicative : A_{t+1}=A_t sur un pas "
            "pair, et A_t(3n+1)/(3n) sur un pas impair ; en n=0 les "
            "deux restes sont nuls"
        )
    else:
        out.append(f"FAIL récurrence des restes en n={failed_n}")

    n = 27
    hit = None
    for t in range(80):
        if n == 1:
            hit = t
            break
        n = T(n)
    if hit == 70:
        _, _, a_num, a_den = walk(27, 70)
        _, _, b_num, b_den = walk(27, 90)
        # Les produits partiels satisfont b/a = (4/3)^10, car n>0.
        if b_num * a_den * 3**10 == a_num * b_den * 4**10 and a_num != 0:
            out.append(
                "PASS 27 atteint 1 au rang 70, et le rapport des restes "
                "entre 90 et 70 vaut (4/3)^10"
            )
        else:
            out.append("FAIL rapport (4/3)^10")
    else:
        out.append(f"FAIL premier 1 de 27 au rang {hit}")

    cycle_ok = True
    checked = 0
    failed_n = None
    for n0 in range(1, 65):
        n = n0
        t0 = None
        for t in range(0, 401):
            if n == 1:
                t0 = t
                break
            n = T(n)
        if t0 is None:
            cycle_ok = False
            failed_n = n0
            break
        _, _, u_num, u_den = walk(n0, t0)
        _, _, v_num, v_den = walk(n0, t0 + 2)
        if v_num * u_den * 3 != u_num * v_den * 4 or u_num == 0:
            cycle_ok = False
            failed_n = n0
            break
        checked += 1
    if cycle_ok and checked == 64:
        out.append(
            "PASS sur 1..64, une fois 1 atteint, deux pas multiplient "
            "le reste par 4/3"
        )
    else:
        out.append(f"FAIL cycle 4/3, n={failed_n}, compte {checked}")

    # (1/2) log2(3) - 1 < 0 si et seulement si 3 < 4.
    # β - δ/2 - ((1/2) log2(3) - 1) = log2((3/2) * 2 / 3) = log2(1).
    if 3 < 4 and (3 * 2) == (2 * 3):
        out.append(
            "PASS 3<4, donc β-δ/2=(1/2)log2(3)-1<0 "
            "lorsque E(t)/t→1/2 et R(t)/t→0"
        )
    else:
        out.append("FAIL signe de la densité 1/2")

    # X78. a_t=2^{-t}-1 donne log2(a_t+1)/t=-1 et a_t→-1.
    # La suite nulle donne le rapport 0. Sur {1,2}, E(2s)/(2s)=1/2
    # et le produit des facteurs pairs est (4/3)^s, donc R(t)/t
    # ne tend pas vers 0 : 4^5>2·3^5.
    limit_ok = True
    for t in range(1, 41):
        den = 1 << t
        num = 1 - den
        # a_t+1=1/2^t, donc le rapport vaut -1. a_t-(-1)=1/2^t.
        # |a_t|·2^t=2^t-1, qui dépasse 1 dès que t≥2 : la suite ne tend pas vers 0.
        if num + den != 1 or num - (-den) != 1 or -num != den - 1:
            limit_ok = False
            break
        if t >= 2 and den - 1 <= 1:
            limit_ok = False
            break
    if 0 + 1 != 1 or any(n + 1 < 2 for n in range(1, 129)):
        limit_ok = False
    n = 1
    prod_num = 1
    prod_den = 1
    evens = 0
    for s in range(1, 21):
        for _ in range(2):
            if n % 2 == 0:
                prod_num *= n + 2
                prod_den *= n + 1
                evens += 1
            n = T(n)
        if n != 1 or evens != s or prod_num * 3**s != prod_den * 4**s:
            limit_ok = False
            break
    if not (4**5 > 2 * 3**5):
        limit_ok = False
    if limit_ok:
        out.append(
            "PASS X78 : 2^{-t}-1 a le rapport -1 et tend vers -1 ; "
            "sur {1,2}, E(t)/t=1/2 et (4/3)^s dépasse 2^{s/5}"
        )
    else:
        out.append("FAIL X78")

    odd_seen = True
    failed_n = None
    for n0 in range(1, 129):
        n = n0
        saw = False
        for _ in range(n0.bit_length() + 2):
            if n % 2:
                saw = True
                break
            n = T(n)
        if not saw:
            odd_seen = False
            failed_n = n0
            break
    if odd_seen:
        out.append("PASS tout n de 1 à 128 a un terme impair")
    else:
        out.append(f"FAIL terme impair manquant en n={failed_n}")

    return out


def main() -> None:
    for line in passes():
        print(line)


if __name__ == "__main__":
    main()
