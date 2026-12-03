#!/usr/bin/env python3
"""Contrôles du cycle 028.

Les phrases déjà extraites ne sont pas l'égalité de H16. Le témoin
2^t-1 a un liminf strictement positif et un compte logarithmique.
Le lemme de circuit est contrôlé sur les impairs jusqu'à 4000 : ce
contrôle n'est pas la preuve de B34.

Usage : python3 research/checks/cycle028_h16_gate.py
"""

from __future__ import annotations

import math
from pathlib import Path


def v2(n: int) -> int:
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def T(n: int) -> int:
    if n % 2:
        return (3 * n + 1) // 2
    return n // 2


def S(n: int) -> int:
    k = v2(n + 1)
    h = (n + 1) // 2**k
    m = 3**k * h - 1
    return m // 2 ** v2(m)


def circuit(x: int) -> list[int]:
    terms = [x]
    y = x
    while y % 2 == 1:
        y = (3 * y + 1) // 2
        terms.append(y)
    while y % 2 == 0:
        y //= 2
        terms.append(y)
    return terms


def t_circuit(n: int, cap: int = 10000) -> int:
    x = n
    for step in range(1, cap + 1):
        x = S(x)
        if x < n:
            return step
    return cap + 1


def passes() -> list[str]:
    out: list[str] = []
    root = Path(__file__).resolve().parents[1]
    text = (root / "prior_art.md").read_text(encoding="utf-8")

    required = [
        "Ces équations n'énoncent pas",
        r"\liminf\log_2(n_t+1)/t=0",
        "ne nomme pas",
        "cannot diverge too slowly",
        "ne contiennent pas",
        r"\ln 2/\ln 3\le\liminf\kappa_n/n",
        r"\liminf \kappa_n/n\ge\ln2/\ln3",
        "L'énoncé général reste non vérifié",
        r"$p(L)>1{,}70951129\,L$",
        "Le §1.2 ne considère pas les suites non bornées",
        "le corps n'est pas obtenu",
    ]
    missing = [s for s in required if s not in text]
    if not missing:
        out.append(
            "PASS extraits : (2.31) est une inégalité, la glose ne nomme pas le rapport, le texte de 2003 ne contient pas l'égalité"
        )
    else:
        out.append("FAIL extraits manquants : " + " | ".join(missing))

    # Aucune phrase extraite n'attribue l'égalité à un théorème lu.
    forbidden = [
        "théorème de H16",
        "H16 est prouvée",
        "prouve l'égalité",
        r"établit \(\liminf\log_2(n_t+1)/t=0\)",
    ]
    hit = [s for s in forbidden if s in text]
    if not hit:
        out.append("PASS aucun extrait n'attribue l'égalité de H16 à un théorème lu")
    else:
        out.append("FAIL attribution : " + " | ".join(hit))

    inv = 1 / math.log2(3)
    ratio = math.log(2) / math.log(3)
    if abs(inv - ratio) < 1e-15 and abs(inv - 0.6309297535714574) < 1e-12:
        out.append("PASS (log2 3)^{-1} = ln2/ln3")
    else:
        out.append(f"FAIL constante {inv} {ratio}")

    slope = 1 / math.log2(1.5)
    if 1.709511 < slope < 1.709512 and abs(slope - inv) > 1:
        out.append(
            "PASS pente de Dubickas : 1/log2(3/2) vaut "
            f"{slope:.8f}, distincte de (log2 3)^{{-1}}"
        )
    else:
        out.append(f"FAIL pente {slope}")

    # 2^t-1 croît exponentiellement et reste de compte logarithmique.
    witness_ok = True
    for t in range(1, 41):
        a = 2**t - 1
        if a + 1 != 2**t:
            witness_ok = False
    count_ok = True
    for k in range(1, 31):
        x = 2**k
        terms = [2**t - 1 for t in range(1, 80) if 2**t - 1 <= x]
        if terms != [2**t - 1 for t in range(1, k + 1)]:
            count_ok = False
    if witness_ok and count_ok and T(3) == 5 and T(3) != 4:
        out.append(
            "PASS 2^t-1 : log2(a_t+1)/t=1, compte logarithmique, et T(3)=5 n'est pas 4"
        )
    else:
        out.append("FAIL témoin 2^t-1")

    # Identité de montée et lemme de circuit, pour chaque impair jusqu'à 4000.
    lemma_ok = True
    ascent_ok = True
    for n in range(1, 4001, 2):
        k = v2(n + 1)
        for i in range(k + 1):
            if 3**i * (n + 1) != (3**i * (n + 1) // 2**i) * 2**i:
                ascent_ok = False
                break
        if not ascent_ok:
            break
        x = n
        dropped = False
        for _ in range(10000):
            terms = circuit(x)
            if terms[-1] != S(x) or terms[-1] % 2 == 0:
                lemma_ok = False
                break
            first_even = next(i for i, term in enumerate(terms) if term % 2 == 0)
            ascent = terms[:first_even]
            if any(term < x for term in ascent):
                ascent_ok = False
                break
            if any(term < n for term in terms[1:]):
                if x < n or any(term < n for term in ascent) or terms[-1] >= n:
                    lemma_ok = False
                dropped = True
                break
            x = terms[-1]
        if n > 1 and not dropped:
            lemma_ok = False
        if n == 1 and dropped:
            lemma_ok = False
        if not lemma_ok or not ascent_ok:
            break
    if lemma_ok and ascent_ok and S(1) == 1 and T(1) == 2 and T(2) == 1:
        out.append(
            "PASS lemme : pour chaque impair n≤4000, la montée reste ≥ son départ, et la première valeur < n force l'extrémité impaire < n"
        )
        out.append("PASS S(1)=1, T(1)=2, T(2)=1, et 1 ne passe pas sous 1")
    else:
        out.append("FAIL lemme de circuit")

    witnesses = {11: 2, 123: 3, 75: 2, 27: 15}
    if all(t_circuit(n) == expected for n, expected in witnesses.items()):
        out.append("PASS t(11), t(123), t(75), t(27) = 2, 3, 2, 15")
    else:
        got = {n: t_circuit(n) for n in witnesses}
        out.append(f"FAIL témoins {got}")

    # Sur la progression de X75, le temps fini q+1 reste celui du cycle 027.
    # q=1, u=5 : 3^3*5=135≡7 mod 8, n=16*5-5=75.
    if (3**3 * 5) % 8 == 7 and 2**4 * 5 - 5 == 75 and t_circuit(75) == 2:
        out.append("PASS q=1 : u=5 donne n=75 et t=2")
    else:
        out.append("FAIL progression q=1")

    return out


def main() -> None:
    for line in passes():
        print(line)


if __name__ == "__main__":
    main()
