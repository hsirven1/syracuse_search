#!/usr/bin/env python3
"""Contrôles du cycle 024.

Le fac-similé de 1985 n'est pas dans le dépôt. Ces contrôles ne le
relisent pas. Ils vérifient seulement que le membre de droite de
(2.31), (log2 3)^{-1}, est un réel de (1/2, 2/3), et que la formule
(2.1) est la carte raccourcie T du dépôt. Une borne inférieure par un
tel réel n'est pas l'égalité de H16.

Usage : python3 research/checks/cycle024_monthly_facsimile.py
"""

from __future__ import annotations


def T(n: int) -> int:
    if n % 2:
        return (3 * n + 1) // 2
    return n // 2


def passes() -> list[str]:
    out: list[str] = []

    # log2(3) < 2 ssi 3 < 4, donc (log2 3)^{-1} > 1/2.
    if 3 < 4:
        out.append("PASS (log2 3)^{-1} > 1/2")
    else:
        out.append("FAIL borne 1/2")

    # log2(3) > 3/2 ssi 3^2 > 2^3, donc (log2 3)^{-1} < 2/3.
    if 3**2 > 2**3:
        out.append("PASS (log2 3)^{-1} < 2/3")
    else:
        out.append("FAIL borne 2/3")

    if T(1) == 2 and T(2) == 1 and T(3) == 5 and T(5) == 8 and T(8) == 4:
        out.append("PASS T suit (2.1)")
    else:
        out.append("FAIL T")

    return out


def main() -> None:
    lines = passes()
    print("\n".join(lines))
    if any(line.startswith("FAIL") for line in lines):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
