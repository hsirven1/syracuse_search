#!/usr/bin/env python3
"""Contrôles du cycle 026.

Le scan de Steiner n'est pas dans le dépôt. Ces contrôles ne le relisent
pas. Ils vérifient l'identité diophantienne au point (1, 1, 1), le fait
que les deux exposants y coïncident, le témoin T(1)=2, et le circuit
7 → 13, qui monte et ne boucle pas. Aucun de ces contrôles n'est la
preuve du théorème 4.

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
    if T(1) == 2 and T(2) == 1:
        out.append("PASS T(1)=2 et T(2)=1")
    ck, ch, cm, cn = circuit(7)
    if (ck, ch, cm, cn) == (3, 1, 26, 13) and cn > 7:
        out.append("PASS le circuit de 7 vaut 13, strictement au-dessus")
    if cn != 7:
        out.append("PASS le circuit de 7 n'est pas un cycle")
    if (2 ** (2 + 1) - 3**2) * 1 != 2**1 - 1:
        out.append("PASS (2,1,1) ne résout pas l'équation de la preuve")
    return out


def main() -> None:
    rows = passes()
    for row in rows:
        print(row)
    if len(rows) != 8 or any(not row.startswith("PASS") for row in rows):
        raise SystemExit(f"attendu 8 PASS, obtenu {rows}")


if __name__ == "__main__":
    main()
