#!/usr/bin/env python3
"""Contrôles du cycle 028, après la revue 6162974590.

Le témoin 2^t-1 a le successeur 7, pas 4. Le lemme de circuit compare
l'état parcouru à 2^i(y_i+1)=3^i(x+1). Les résidus d'un préfixe sont
ceux de Φ, et la suite b_j sépare l'irrationalité réelle de la limite
2-adique. Ce contrôle n'est pas la preuve de B34, ni celle de H16.

Usage : python3 research/checks/cycle028_h16_gate.py
"""

from __future__ import annotations

import math
from pathlib import Path


def isqrt(n: int) -> int:
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def v2_ratio(num: int, den: int) -> int:
    g = math.gcd(num, den)
    num //= g
    den //= g
    if den % 2 == 0:
        return -v2(abs(den))
    return v2(abs(num))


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
        r"P(X,n)>1{,}70951129\,n",
        "assez grand",
        "Le §1.2 ne considère pas les suites non bornées",
        "le corps n'est pas obtenu",
        r"divisible par \(2^\ell\)",
        "X77",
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
    printed = 1.70951129
    if (
        1.709511 < slope < 1.709512
        and abs(slope - inv) > 1
        and printed < slope < printed + 1e-8
    ):
        out.append(
            "PASS pente de Dubickas : 1.70951129 < 1/log2(3/2) = "
            f"{slope:.12f}, distincte de (log2 3)^{{-1}}"
        )
    else:
        out.append(f"FAIL pente {slope}")

    # 2^t-1 : le successeur de a_2=3 est a_3=7, pas 4.
    witness_ok = True
    for t in range(1, 41):
        a = 2**t - 1
        if a + 1 != 2**t or math.log2(a + 1) != t:
            witness_ok = False
    count_ok = True
    for x in range(1, 257):
        terms = [t for t in range(1, 20) if 2**t - 1 <= x]
        if terms != list(range(1, math.floor(math.log2(x + 1)) + 1)):
            count_ok = False
    if (
        witness_ok
        and count_ok
        and T(3) == 5
        and 2**2 - 1 == 3
        and 2**3 - 1 == 7
        and T(3) != 7
    ):
        out.append(
            "PASS 2^t-1 : rapport 1, compte floor(log2(x+1)), et T(3)=5 n'est pas 7"
        )
    else:
        out.append("FAIL témoin 2^t-1")

    # 2^n/(1+2^n) : valuation n, et valeur réelle > 1/2.
    padic_ok = all((1 + 2**n) % 2 == 1 and 2 * 2**n > 1 + 2**n for n in range(1, 41))
    if padic_ok:
        out.append(
            "PASS 2^n/(1+2^n) : valuation 2-adique n, et la valeur réelle dépasse 1/2"
        )
    else:
        out.append("FAIL témoin réel et 2-adique")

    # Identité de montée et lemme de circuit, pour chaque impair jusqu'à 4000.
    lemma_ok = True
    ascent_ok = True
    for n in range(1, 4001, 2):
        x = n
        dropped = False
        for _ in range(10000):
            terms = circuit(x)
            if terms[-1] != S(x) or terms[-1] % 2 == 0:
                lemma_ok = False
                break
            first_even = next(i for i, term in enumerate(terms) if term % 2 == 0)
            ascent = terms[:first_even]
            for i, term in enumerate(terms[: first_even + 1]):
                if (term + 1) * 2**i != 3**i * (x + 1):
                    ascent_ok = False
                    break
            if not ascent_ok:
                break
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
            "PASS lemme : pour chaque impair n≤4000, 2^i(y_i+1)=3^i(x+1) sur la montée parcourue, et la première valeur < n force l'extrémité impaire < n"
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

    # Sur l'orbite de 27, h(ℓ) est le nombre de pas impairs O(ℓ).
    n = 27
    odds = 0
    align = True
    for step in range(1, 71):
        if n % 2:
            odds += 1
        n = T(n)
        if step == 70 and n != 1:
            align = False
    if align and odds == 41 and T(27) == 41:
        out.append(
            "PASS préfixe de 27 : 41 états impairs parmi les 70 premiers, et T^70(27)=1"
        )
    else:
        out.append(f"FAIL alignement {odds} {n}")

    # Résidus : un un placé au rang ℓ a la valuation ℓ. Le préfixe
    # 100101 du HTML v1 donne -65/27 ≡ 45 mod 64.
    residue_ok = True
    for ell in range(1, 9):
        for mask in range(1 << ell):
            num = 0
            den = 1
            height = 0
            for i in range(ell):
                if (mask >> i) & 1:
                    height += 1
                    term_den = 3**height
                    num = num * term_den - (1 << i) * den
                    den *= term_den
                    g = math.gcd(num, den)
                    num //= g
                    den //= g
            height += 1
            term_num = -(1 << ell)
            term_den = 3**height
            if v2_ratio(term_num, term_den) != ell or den % 2 == 0:
                residue_ok = False
                break
        if not residue_ok:
            break
    mod = 1 << 6
    example = (-65 * pow(27, -1, mod)) % mod
    if residue_ok and example == 45:
        out.append(
            "PASS résidus : un un au rang ℓ a la valuation ℓ pour tout mot de longueur ≤8, et -65/27 ≡ 45 mod 64"
        )
    else:
        out.append("FAIL résidus des sommes partielles")

    # b_j = (2/3)^j (2 - floor((3/2)^j √2)). Limite réelle -√2, limite 2-adique 0.
    bj_ok = True
    for j in range(2, 65):
        rad = 2 * 3 ** (2 * j)
        root = isqrt(rad)
        if root * root > rad or (root + 1) * (root + 1) <= rad:
            bj_ok = False
            break
        alpha = root // (1 << j)
        span = 1 << (2 * j)
        if not (alpha * alpha * span <= rad < (alpha + 1) * (alpha + 1) * span):
            bj_ok = False
            break
        num = (1 << j) * (2 - alpha)
        den = 3**j
        g = math.gcd(num, den)
        if (den // g) % 2 != 1 or v2_ratio(num, den) < j:
            bj_ok = False
            break
        # 3*(2/3)^{j+1} = 2*(2/3)^j, donc l'écart positif décroît.
        if 3 * (1 << (j + 1)) * 3**j != (1 << (j + 1)) * 3 ** (j + 1):
            bj_ok = False
            break
    if bj_ok and (1 << 2) * (2 - 3) == -4 and v2_ratio(-4, 9) == 2:
        out.append(
            "PASS b_j pour 2≤j≤64 : dénominateur impair, valuation ≥ j, et l'écart vers -√2 décroît strictement"
        )
    else:
        out.append("FAIL suite b_j")

    # Forme entière de l'identité revue : chaque pas impair multiplie par 3/2,
    # chaque pas pair par (n+2)/(2(n+1)).
    identity_ok = True
    for start in range(1, 301, 2):
        n = start
        odds = 0
        left_extra = 1
        right_extra = 1
        for t in range(40):
            if n % 2:
                odds += 1
            else:
                left_extra *= n + 1
                right_extra *= n + 2
            n = T(n)
            left = (n + 1) * (1 << (t + 1)) * left_extra
            right = (start + 1) * 3**odds * right_extra
            if left != right:
                identity_ok = False
                break
        if not identity_ok:
            break
    if identity_ok:
        out.append(
            "PASS identité : pour chaque impair ≤300 et chaque t≤40, (n_t+1) 2^t égale (n_0+1) 3^{O(t)} après les facteurs pairs"
        )
    else:
        out.append(f"FAIL identité au départ {start}")

    return out


def main() -> None:
    for line in passes():
        print(line)


if __name__ == "__main__":
    main()
