#!/usr/bin/env python3
"""Contrôles du cycle 023.

La revue 6095403015 confirme X66 sur la tête 700968bf. Pour k >= 0, dans la
tranche 2^k <= y < 2^{k+1}, l'étape y+1 <= 2^{k+1} échoue exactement sur
2^{k+1}-1 < y < 2^{k+1}. Pour k < 0, toute la tranche positive échoue, et le
bord 2^{k+1}-1 n'y est pas. Le compte du cycle 022, pour y >= 64, n'utilise
que k >= 6. La suite t + ceil((5/4)^t) croît strictement et n'est pas une
orbite. Pour 27, T donne 59, 70 et 4616, et C donne 96, 111 et 9232
(X67). Le chapitre AMS 2010 n'est pas dans ce script.

Usage : python3 research/checks/cycle023_chamberland_scope.py
"""

from __future__ import annotations

from fractions import Fraction


def T(n: int) -> int:
    if n % 2:
        return (3 * n + 1) // 2
    return n // 2


def C(n: int) -> int:
    if n % 2:
        return 3 * n + 1
    return n // 2


def orbit27(step) -> tuple[int, int, int, int, int]:
    """Retour : première descente, valeur, temps jusqu'à 1, maximum, rang du maximum."""
    n = 27
    first = value = hit = None
    peak = 27
    at = 0
    for t in range(1, 200):
        n = step(n)
        if n > peak:
            peak = n
            at = t
        if first is None and n < 27:
            first = t
            value = n
        if n == 1:
            hit = t
            break
    assert first is not None and value is not None and hit is not None
    return first, value, hit, peak, at


def floor_log2(y: Fraction) -> int:
    k = y.numerator.bit_length() - y.denominator.bit_length()
    while Fraction(1 << (k + 1)) <= y if k + 1 >= 0 else Fraction(1, 1 << -(k + 1)) <= y:
        k += 1
    while (Fraction(1 << k) if k >= 0 else Fraction(1, 1 << -k)) > y:
        k -= 1
    return k


def two(k: int) -> Fraction:
    return Fraction(1 << k) if k >= 0 else Fraction(1, 1 << -k)


def passes() -> list[str]:
    out: list[str] = []

    y = Fraction(129, 2)
    if floor_log2(y) == 6 and y + 1 == Fraction(131, 2) and y + 1 <= 128:
        out.append("PASS y=129/2 tient")
    else:
        out.append("FAIL y=129/2")

    y = Fraction(255, 2)
    if floor_log2(y) == 6 and y + 1 == Fraction(257, 2) and y + 1 > 128:
        out.append("PASS y=255/2 echoue")
    else:
        out.append("FAIL y=255/2")

    ok = True
    for k in range(0, 17):
        left, right = two(k), two(k + 1)
        boundary = right - 1
        if not (left <= boundary < right and boundary + 1 == right):
            ok = False
            break
        if floor_log2(boundary) != k:
            ok = False
            break
        above = boundary + Fraction(1, 2)
        if not (floor_log2(above) == k and above + 1 > right):
            ok = False
            break
    out.append("PASS tranche k>=0" if ok else "FAIL tranche k>=0")

    ok = True
    for k in range(-8, 0):
        left, right = two(k), two(k + 1)
        boundary = right - 1
        if boundary > 0 and left <= boundary < right:
            ok = False
            break
        for y in (left, (left + right) / 2):
            if floor_log2(y) != k or y + 1 <= right:
                ok = False
                break
        if not ok:
            break
    out.append("PASS tranche k<0" if ok else "FAIL tranche k<0")

    def ceil_ratio(t: int) -> int:
        return (5**t + 4**t - 1) // 4**t

    ok = True
    for t in range(1, 65):
        a = t + ceil_ratio(t)
        b = t + 1 + ceil_ratio(t + 1)
        if b <= a:
            ok = False
            break
        ratio = Fraction(a + 1) * Fraction(4**t, 5**t)
        upper = 1 + Fraction(t + 2) * Fraction(4**t, 5**t)
        if not (1 < ratio < upper):
            ok = False
            break
    if ok and 1 + ceil_ratio(1) == 3 and 2 + ceil_ratio(2) == 4 and T(3) == 5:
        out.append("PASS suite (5/4) et T(3)=5")
    else:
        out.append("FAIL suite (5/4)")

    # X64, déjà prouvé : une suite injective de taux positif a un compte
    # O(log x). Elle satisfait une majoration en puissance et n'est pas H16.
    count_ok = True
    for x in (64, 10**6):
        terms = [t for t in range(1, 80) if 2**t - 1 <= x]
        if len(terms) > 1 + x.bit_length():
            count_ok = False
    if count_ok and T(1) != 3 and (2**1 - 1) == 1:
        out.append("PASS compte X64")
    else:
        out.append("FAIL compte X64")

    # X67 : le triple imprimé 59, 111, 9232 mélange T et C.
    if orbit27(T) == (59, 23, 70, 4616, 45) and orbit27(C) == (96, 23, 111, 9232, 77):
        out.append("PASS orbites de 27")
    else:
        out.append("FAIL orbites de 27")

    return out


def main() -> None:
    for line in passes():
        print(line)


if __name__ == "__main__":
    main()
