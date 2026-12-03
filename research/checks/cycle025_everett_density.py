#!/usr/bin/env python3
"""Contrôles du cycle 025.

Le rapport LA-6449-MS et la page 42 du journal ne sont pas dans le
dépôt. Ces contrôles ne les relisent pas. Ils vérifient que la
fonction (1) est la carte raccourcie T, que l'orbite imprimée de 7
atteint 1 au rang 11, que 1 n'a aucun itéré strictement plus petit,
que le cycle -5 a un itéré plus petit sans atteindre 1, que le seuil
imprimé log 2 / log(10/3) est l'inégalité 10^X < 2^N 3^X, et que,
hors de la classe 3 mod 4, seul 1 n'a pas de temps d'arrêt fini.
Ils vérifient aussi B31 : la bijection des mots de parité, le critère
10^X < 2^k 3^X, les témoins 3 et 7, le cas m=2 où le critère tient
et T^2(2)=2, le cas m=5 couvert par le plafond et qui atteint 1 au
rang 4, et le majorant 49 sur 1..2^16. Aucun de ces contrôles n'est
la densité A(M)/M, ni une borne pour tout départ.

Usage : python3 research/checks/cycle025_everett_density.py
"""

from __future__ import annotations

from fractions import Fraction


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

    # B31. sigma(3)=4 > ceil(log2 3)=2, et sigma(7)=7 > 3.
    # T^7(7)=5, T^11(7)=1.
    def orbit_of(start: int, steps: int) -> list[int]:
        values = [start]
        x = start
        for _ in range(steps):
            x = T(x)
            values.append(x)
        return values

    orbit3 = orbit_of(3, 4)
    orbit7 = orbit_of(7, 11)
    if (
        orbit3 == [3, 5, 8, 4, 2]
        and orbit3[4] == 2
        and all(v >= 3 for v in orbit3[:4])
        and orbit7[7] == 5
        and all(v >= 7 for v in orbit7[:7])
        and orbit7[11] == 1
        and (3 - 1).bit_length() == 2
        and (7 - 1).bit_length() == 3
    ):
        out.append("PASS 3 et 7 dépassent ceil(log2 m)")
    else:
        out.append("FAIL témoins 3 et 7")

    # m=2, k=2, X=1 : le mot est pair puis impair, 10 < 12,
    # et l'orbite est 2, 1, 2. La première descente est au rang 1.
    orbit2 = orbit_of(2, 2)
    odds2 = (orbit2[0] & 1) + (orbit2[1] & 1)
    if (
        orbit2 == [2, 1, 2]
        and odds2 == 1
        and 10**odds2 < 4 * 3**odds2
        and orbit2[1] < 2
        and orbit2[2] == 2
    ):
        out.append("PASS le critère au rang 2 laisse T^2(2) = 2")
    else:
        out.append("FAIL le critère de 2")

    # m=5 est dans l'ensemble de B31 : sigma = 2 <= 3, et 1 arrive au rang 4.
    orbit5 = orbit_of(5, 4)
    if (
        orbit5 == [5, 8, 4, 2, 1]
        and orbit5[1] >= 5
        and orbit5[2] < 5
        and orbit5[4] == 1
        and (5 - 1).bit_length() == 3
    ):
        out.append("PASS 5 est couvert et atteint 1 au rang 4")
    else:
        out.append("FAIL témoin 5")

    evens = all(T(2 * n) == n < 2 * n for n in range(1, 201))
    class_two = True
    for a in range(1, 201):
        n = 4 * a + 1
        first = T(n)
        second = T(first)
        if first < n or second != 3 * a + 1 or second >= n:
            class_two = False
            break
    if evens and class_two:
        out.append("PASS les pairs descendent en un pas et 4a+1 en deux")
    else:
        out.append("FAIL descentes élémentaires")

    # 2^7 * 3^4 > 10^4, donc log2/log(10/3) > 4/7 > 1/2.
    # 4 > 10/3, donc ce logarithme est aussi > 1/2.
    if 128 * 81 > 10000 and 12 > 10 and 8 > 7:
        out.append("PASS 4/7 est sous le seuil et au-dessus de 1/2")
    else:
        out.append("FAIL comparaison du seuil")

    # k=2 : m=1 satisfait 10 < 12 et ne descend pas. Le +1 est nécessaire.
    if 10 < 4 * 3 and T(1) == 2 and T(2) == 1:
        out.append("PASS m=1 satisfait le critère au rang 2 sans descendre")
    else:
        out.append("FAIL le point 1 au rang 2")

    pairs = 0
    good_above_one = 0
    good_at_14 = 0
    implication_ok = True
    words_ok = True
    bound_ok = True
    for k in range(1, 17):
        seen: set[int] = set()
        limit = 1 << k
        above = 0
        sigma_above = 0
        for m in range(1, limit + 1):
            x = m
            word = 0
            odds = 0
            for i in range(k):
                bit = x & 1
                word |= bit << i
                odds += bit
                x = T(x)
            if word in seen:
                words_ok = False
            seen.add(word)
            strict = 10**odds < limit * 3**odds
            y = m
            dropped = False
            for _ in range(k):
                y = T(y)
                if y < m:
                    dropped = True
                    break
            if m > 1 and strict:
                above += 1
                if not dropped:
                    implication_ok = False
            if m > 1 and not dropped:
                sigma_above += 1
        if len(seen) != limit:
            words_ok = False
        if k <= 14:
            pairs += limit
            good_above_one += above
            if k == 14:
                good_at_14 = above
        if sigma_above > (49 * limit) // k:
            bound_ok = False
    if (
        words_ok
        and implication_ok
        and pairs == 32766
        and good_above_one == 24067
        and good_at_14 == 12910
    ):
        out.append("PASS mots distincts et critère jusqu'à 2^14")
    else:
        out.append("FAIL bijection ou critère")
    if bound_ok:
        out.append("PASS les exceptions jusqu'à 2^16 tiennent dans 49")
    else:
        out.append("FAIL majorant 49")

    slab_ok = True
    for big in range(1, 17):
        allowed = 1
        for k in range(1, big + 1):
            allowed += (49 * (1 << k)) // k
        found = 1  # m=1
        for m in range(2, (1 << big) + 1):
            budget = (m - 1).bit_length()
            y = m
            dropped = False
            for _ in range(budget):
                y = T(y)
                if y < m:
                    dropped = True
                    break
            if not dropped:
                found += 1
        if found > allowed:
            slab_ok = False
    if slab_ok:
        out.append("PASS les tranches jusqu'à 2^16 restent sous la somme")
    else:
        out.append("FAIL somme des tranches")

    sum_ok = True
    for big in range(1, 41):
        total = sum(Fraction(1 << k, k) for k in range(1, big + 1))
        head = Fraction((1 << big) * 4, big)
        if total <= head:
            continue
        gap = total - head
        # (K/2) * 2^{K/2} a pour carré (K^2/4) * 2^K.
        if gap * gap > Fraction(big * big * (1 << big), 4):
            sum_ok = False
    if sum_ok:
        out.append("PASS la somme dyadique tient jusqu'à K=40")
    else:
        out.append("FAIL somme dyadique")

    return out


def main() -> None:
    lines = passes()
    for line in lines:
        print(line)
    if any(line.startswith("FAIL") for line in lines):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
