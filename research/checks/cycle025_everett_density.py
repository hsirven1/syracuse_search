#!/usr/bin/env python3
"""Contrôles du cycle 025.

Le rapport LA-6449-MS et la page 42 du journal ne sont pas dans le
dépôt. Ces contrôles ne les relisent pas. Ils vérifient que la
fonction (1) est la carte raccourcie T, que l'orbite imprimée de 7
atteint 1 au rang 11, que 1 n'a aucun itéré strictement plus petit,
que le cycle -5 a un itéré plus petit sans atteindre 1, que le seuil
imprimé log 2 / log(10/3) est l'inégalité 10^X < 2^N 3^X, et que,
hors de la classe 3 mod 4, seul 1 n'a pas de temps d'arrêt fini.
Aucun de ces contrôles n'est la densité A(M)/M.

Usage : python3 research/checks/cycle025_everett_density.py
"""

from __future__ import annotations


def T(n: int) -> int:
    if n % 2:
        return (3 * n + 1) // 2
    return n // 2


def f(m: int) -> int:
    """Fonction (1) : f(2n) = n et f(2n+1) = 3n+2."""
    if m % 2 == 0:
        return m // 2
    n = (m - 1) // 2
    return 3 * n + 2


def passes() -> list[str]:
    out: list[str] = []

    if all(f(m) == T(m) for m in range(-200, 201)):
        out.append("PASS (1) est la carte T")
    else:
        out.append("FAIL carte")

    orbit = [7]
    x = 7
    for _ in range(11):
        x = T(x)
        orbit.append(x)
    if orbit == [7, 11, 17, 26, 13, 20, 10, 5, 8, 4, 2, 1] and orbit[11] == 1:
        out.append("PASS f^11(7) = 1")
    else:
        out.append("FAIL orbite de 7")

    # L'orbite de 1 est 1, 2, 1, 2. Aucun terme n'est strictement < 1.
    if T(1) == 2 and T(2) == 1 and min(1, 2) == 1:
        out.append("PASS 1 n'a aucun itéré plus petit")
    else:
        out.append("FAIL le point 1")

    # -5 -> -7 -> -10 -> -5. Le premier itéré est déjà plus petit,
    # et 1 n'est pas dans le cycle.
    cycle = [-5]
    y = -5
    for _ in range(3):
        y = T(y)
        cycle.append(y)
    if cycle == [-5, -7, -10, -5] and -7 < -5 and 1 not in cycle:
        out.append("PASS -5 descend sans atteindre 1")
    else:
        out.append("FAIL cycle -5")

    # (1/2)^{N-X} (5/3)^X < 1 équivaut à 10^X < 2^N 3^X.
    # Pour N=5, X=2 l'inégalité tient ; pour X=3 elle échoue.
    if 10**2 < 2**5 * 3**2 and 10**3 > 2**5 * 3**3:
        out.append("PASS le seuil est log 2 / log(10/3)")
    else:
        out.append("FAIL seuil")

    # n pair >= 2 : un pas. n = 4k+1, k >= 1 : deux pas, valeur 3k+1.
    even_ok = all(T(n) < n for n in range(2, 401, 2))
    class_ok = all(T(T(4 * k + 1)) == 3 * k + 1 < 4 * k + 1 for k in range(1, 101))
    if even_ok and class_ok and T(T(1)) == 1:
        out.append("PASS hors de 3 mod 4, seul 1 ne descend pas")
    else:
        out.append("FAIL partage des classes")

    # 3 ≡ 3 mod 4, et T^4(3) = 2 < 3. La classe n'est pas toute exceptionnelle.
    z = 3
    for _ in range(4):
        z = T(z)
    if z == 2 and 2 < 3:
        out.append("PASS 3 mod 4 n'est pas toute exceptionnelle")
    else:
        out.append("FAIL exemple 3")

    # A(M) compte les m positifs <= M qui ont un itéré < m.
    # A(1) = 0. A(2) = 1, le seul terme étant 2.
    if T(2) < 2:
        out.append("PASS A(1) = 0 et A(2) = 1")
    else:
        out.append("FAIL petit compte")

    return out


def main() -> None:
    lines = passes()
    for line in lines:
        print(line)
    if any(line.startswith("FAIL") for line in lines):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
