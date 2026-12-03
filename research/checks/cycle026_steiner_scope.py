#!/usr/bin/env python3
"""Contrôles du cycle 026.

Le scan de Steiner n'est pas dans le dépôt. Ces contrôles ne le relisent
pas. Ils vérifient l'identité de montée, l'équation de fermeture d'exposant
k, le point (1, 1, 1), les témoins 1 et 7, et deux paires où l'inégalité
d'exposant l n'est pas (3). Ces paires ne donnent pas d'entier h. Le double
de (1, 1, 1) est le 2-cycle trivial. La recherche jusqu'à 2048 n'est pas
une preuve d'unicité.

Usage : python3 research/checks/cycle026_steiner_scope.py
"""

from __future__ import annotations


def T(n: int) -> int:
    if n % 2:
        return (3 * n + 1) // 2
    return n // 2


def v2(n: int) -> int:
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def circuit(n: int) -> tuple[int, int, int, int]:
    """Formules de la preuve : k = v_2(n+1), m + 1 = 3^k (n+1) / 2^k."""
    k = v2(n + 1)
    h = (n + 1) // 2**k
    m = 3**k * h - 1
    ell = v2(m)
    return k, h, m, m // 2**ell


def passes() -> list[str]:
    out: list[str] = []
    k, ell, h = 1, 1, 1
    if (2 ** (k + ell) - 3**k) * h == 2**ell - 1:
        out.append("PASS (1,1,1) satisfait l'équation écrite dans la preuve")
    if 3**ell == 3**k:
        out.append("PASS au point (1,1,1) les exposants k et l coïncident")
    if 2**k * h - 1 == 1 and 3**k * h - 1 == 2:
        out.append("PASS (1,1,1) donne n=1 et m=2")
    gap = 2 ** (k + ell) - 3**k
    if 0 < gap <= 2**ell - 1:
        out.append("PASS (3) tient en (1,1,1), avec égalité à droite")
    if T(1) == 2 and T(2) == 1 and circuit(1) == (1, 1, 2, 1):
        out.append("PASS T(1)=2, T(2)=1 et S(1)=1")
    ck, ch, cm, cn = circuit(7)
    if (ck, ch, cm, cn) == (3, 1, 26, 13) and cn > 7:
        out.append("PASS le circuit de 7 vaut 13, strictement au-dessus")
    if cn != 7:
        out.append("PASS le circuit de 7 n'est pas un cycle")
    orbit = [7]
    x = 7
    for _ in range(4):
        x = T(x)
        orbit.append(x)
    if orbit == [7, 11, 17, 26, 13] and cm + 1 == 27 == 3**ck * ch and 3**1 * ch == 3:
        out.append("PASS l'orbite de 7 est 7,11,17,26,13 et m+1=3^k h")
    if (2 ** (2 + 1) - 3**2) * 1 != 2**1 - 1:
        out.append("PASS (2,1,1) ne résout pas l'équation de la preuve")
    # (2, 3) : l'inégalité d'exposant l tient, (3) non, et 5 ne divise pas 7.
    if 0 < 2**5 - 3**3 <= 2**3 - 1 and 2**5 - 3**2 > 2**3 - 1 and (2**3 - 1) % (2**5 - 3**3):
        out.append("PASS (2,3) sépare l'exposant l de l'inégalité (3)")
    # (3, 5) : 0 < 256-243=13 ≤ 31, tandis que 256-27=229 > 31.
    if 0 < 2**8 - 3**5 <= 2**5 - 1 and 2**8 - 3**3 > 2**5 - 1 and (2**5 - 1) % (2**8 - 3**5):
        out.append("PASS (3,5) sépare l'exposant l de l'inégalité (3)")
    # Restes 2 et 5 : aucune des deux paires n'est une solution entière.
    if (
        (2**3 - 1) % (2**5 - 3**3) == 2
        and (2**3 - 1) % (2**5 - 3**2) == 7
        and (2**5 - 1) % (2**8 - 3**5) == 5
        and (2**5 - 1) % (2**8 - 3**3) == 31
    ):
        out.append("PASS (2,3) et (3,5) ont les restes 2 et 5, sans entier h")
    orbit_double = [1]
    x = 1
    for _ in range(3):
        x = T(x)
        orbit_double.append(x)
    if orbit_double == [1, 2, 1, 2] and orbit_double[0] == orbit_double[2] == 1:
        out.append("PASS le double de (1,1,1) est le 2-cycle trivial 1,2,1,2")

    identity_ok = True
    for n in range(1, 65536, 2):
        kk = v2(n + 1)
        hh = (n + 1) // 2**kk
        x = n
        previous = n
        for j in range(1, kk + 1):
            x = T(x)
            if x + 1 != 3**j * 2 ** (kk - j) * hh:
                identity_ok = False
                break
            if j < kk and (x % 2 == 0 or x <= previous):
                identity_ok = False
                break
            if j == kk and x % 2 == 1:
                identity_ok = False
                break
            previous = x
        if not identity_ok:
            break
        m = 3**kk * hh - 1
        ee = v2(m)
        y = m
        descent_ok = True
        for _ in range(ee):
            if y % 2 or y < 2:
                descent_ok = False
                break
            nxt = y // 2
            if nxt >= y:
                descent_ok = False
                break
            y = nxt
        s = m // 2**ee
        if x != m or s % 2 == 0 or not descent_ok or y != s:
            identity_ok = False
            break
        eq = (2 ** (kk + ee) - 3**kk) * hh == 2**ee - 1
        if (s == n) != eq:
            identity_ok = False
            break
    if identity_ok:
        out.append("PASS l'identité et l'équation de fermeture tiennent pour les impairs jusqu'à 65535")

    k_ineq = []
    k_sol = []
    l_ineq = []
    l_sol = []
    coeffs_odd = True
    for ell in range(1, 2049):
        rhs = 2**ell - 1
        for kk in range(1, 2049):
            d = 2 ** (kk + ell) - 3**kk
            if d % 2 == 0:
                coeffs_odd = False
            if 0 < d <= rhs:
                k_ineq.append((kk, ell))
                if rhs % d == 0:
                    k_sol.append((kk, ell, rhs // d))
            d2 = 2 ** (kk + ell) - 3**ell
            if 0 < d2 <= rhs:
                l_ineq.append((kk, ell))
                if rhs % d2 == 0:
                    l_sol.append((kk, ell, rhs // d2))
    if (
        coeffs_odd
        and k_ineq == [(1, 1)]
        and k_sol == [(1, 1, 1)]
        and l_sol == [(1, 1, 1)]
        and l_ineq == [(1, 1), (2, 3), (3, 5)]
    ):
        out.append("PASS jusqu'à 2048, (3) et les deux équations ne donnent que (1,1,1), hors les deux paires")
    return out


def main() -> None:
    rows = passes()
    for row in rows:
        print(row)
    if len(rows) != 15 or any(not row.startswith("PASS") for row in rows):
        raise SystemExit(f"attendu 15 PASS, obtenu {rows}")


if __name__ == "__main__":
    main()
