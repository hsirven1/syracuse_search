#!/usr/bin/env python3
"""Contrôles du cycle 031.

Aucun couple réel (c, d) ne fait décroître
V(n)=log2(n+1)+c v_2(n+1)+d v_2(3n+1)
à chaque pas de U sur tout impair n>1. Les trois pas
U(3)=5, U(7)=11 et U(9)=7 suffisent, et 9>5 ferme
la contradiction. La grille rationnelle ne remplace pas
cette comparaison.

Usage : python3 research/checks/cycle031_two_valuations.py
"""

from __future__ import annotations


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def U(n: int) -> int:
    x = 3 * n + 1
    return x >> v2(x)


def passes() -> list[str]:
    out: list[str] = []
    images = (U(3), U(7), U(9))
    if images == (5, 11, 7):
        out.append("PASS images : U(3)=5, U(7)=11, U(9)=7")
    else:
        out.append(f"FAIL images {images}")
        return out

    vals = {
        3: (v2(3 + 1), v2(3 * 3 + 1)),
        5: (v2(5 + 1), v2(3 * 5 + 1)),
        7: (v2(7 + 1), v2(3 * 7 + 1)),
        9: (v2(9 + 1), v2(3 * 9 + 1)),
        11: (v2(11 + 1), v2(3 * 11 + 1)),
    }
    expected = {3: (2, 1), 5: (1, 4), 7: (3, 1), 9: (1, 2), 11: (2, 1)}
    if vals == expected:
        out.append("PASS valuations de n+1 et de 3n+1")
    else:
        out.append(f"FAIL valuations {vals}")
        return out

    # log2(6/4)=log2(3/2) et log2(12/8)=log2(3/2) ; log2(8/10)=log2(4/5).
    if (5 + 1) * 2 == (3 + 1) * 3 and (11 + 1) * 2 == (7 + 1) * 3 and 8 * 5 == 10 * 4:
        out.append("PASS rapports : 6/4 = 12/8 = 3/2 et 8/10 = 4/5")
    else:
        out.append("FAIL rapports de hauteur")
        return out

    # Écarts de valuation : (image − départ).
    dc_711 = vals[11][0] - vals[7][0]
    dd_711 = vals[11][1] - vals[7][1]
    dc_35 = vals[5][0] - vals[3][0]
    dd_35 = vals[5][1] - vals[3][1]
    dc_97 = vals[7][0] - vals[9][0]
    dd_97 = vals[7][1] - vals[9][1]
    if (dc_711, dd_711, dc_35, dd_35, dc_97, dd_97) == (-1, 0, -1, 3, 2, -1):
        out.append("PASS coefficients : d s'annule en 7→11, vaut +3 en 3→5 et −1 en 9→7")
    else:
        out.append(
            "FAIL coefficients "
            f"{(dc_711, dd_711, dc_35, dd_35, dc_97, dd_97)}"
        )
        return out

    # 2 log2(3/2) < log2(5/4) équivaut à 9 < 5.
    if 9 > 5:
        out.append("PASS contradiction : 9>5")
    else:
        out.append("FAIL 9>5")
        return out

    def lt_pow2(numerator: int, exp: int) -> bool:
        """numerator < 2^exp, avec numerator > 0 et exp entier."""
        if exp < 0:
            return False
        return numerator < (1 << exp)

    def le_pow2(numerator: int, exp: int) -> bool:
        if exp < 0:
            return False
        return numerator <= (1 << exp)

    # Pour c=p/q et d=r/q, q>0, comparaisons entières seulement :
    # V(11)<V(7) ssi 3^q < 2^{p+q}
    # V(5)<V(3) ssi 3^q * 2^{max(3r,0)} < 2^{p+q+max(-3r,0)}
    # V(7)<V(9) ssi 2^{max(2p+2q,0)} * [2^{max(-(2p+2q),0)} déplacé]
    #          ssi 2^{max(2p+2q-r,0)} < 5^q * 2^{max(r-(2p+2q),0)}
    #          après multiplication par la puissance de 2 qui positive l'exposant.
    # Forme utilisée : 2^{2p+2q+max(-r,0)} < 5^q * 2^{max(r,0)},
    # et si l'exposant de gauche est négatif le membre gauche est < 1
    # tandis que le droit est un entier ≥ 1, donc l'inégalité stricte tient.
    found_strict = None
    found_weak = None
    for q in range(1, 9):
        three_q = 3**q
        five_q = 5**q
        for p in range(-12, 25):
            for r in range(-24, 25):
                exp_711 = p + q
                exp_35 = p + q + max(-3 * r, 0)
                num_35 = three_q * (1 << max(3 * r, 0))
                exp_left_97 = 2 * p + 2 * q + max(-r, 0)
                num_right_97 = five_q * (1 << max(r, 0))
                if exp_left_97 < 0:
                    strict_97 = True
                    weak_97 = True
                else:
                    strict_97 = (1 << exp_left_97) < num_right_97
                    weak_97 = (1 << exp_left_97) <= num_right_97
                strict_711 = lt_pow2(three_q, exp_711)
                weak_711 = le_pow2(three_q, exp_711)
                strict_35 = lt_pow2(num_35, exp_35)
                weak_35 = le_pow2(num_35, exp_35)
                if strict_711 and strict_35 and strict_97:
                    found_strict = (p, r, q)
                    break
                if weak_711 and weak_35 and weak_97:
                    found_weak = (p, r, q)
                    break
            if found_strict or found_weak:
                break
        if found_strict or found_weak:
            break
    if found_strict is None and found_weak is None:
        out.append(
            "PASS grille : aucun p/q, r/q du rectangle "
            "1≤q≤8, −12≤p≤24, −24≤r≤24 ne donne trois écarts ≤0"
        )
    else:
        out.append(f"FAIL grille strict={found_strict} large={found_weak}")
    return out


if __name__ == "__main__":
    lines = passes()
    for line in lines:
        print(line)
    if any(line.startswith("FAIL") for line in lines):
        raise SystemExit(1)
