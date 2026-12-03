#!/usr/bin/env python3
"""Contrôles du cycle 031 et du correctif de la revue 6163549846.

Aucun couple réel (c, d) ne fait décroître
V(n)=log2(n+1)+c v_2(n+1)+d v_2(3n+1)
à chaque pas de U sur tout impair n>1. Les trois pas
U(3)=5, U(7)=11 et U(9)=7 suffisent, et 9>5 ferme
la contradiction. La grille rationnelle ne remplace pas
cette comparaison.

Le correctif vérifie le segment 9→7→11→17, la famille
9+128s, l'échec de 9+64s, et la valuation 3-adique du
produit de B37. La revue 6163618686 précise que les
coefficients 5, 1 et 3 ont pour somme 9, que les deux
hauteurs partagent un pas sur 9+128s, et que la somme
3-adique porte sur les états impairs. La revue
6163681321 confirme ces énoncés. Le compte 8065 porte
sur les couples (n, t) qui suivent un pas impair, au total
par signe, sur 128 départs, et non sur 8065 départs ni sur
8065 couples pour un seul départ. Chaque départ en compte
64-v_2(|n|), entre 57 et 64. La revue 6163715494 retire
cette seconde lecture.
Les fenêtres finies ne remplacent pas les identités.

Usage : python3 research/checks/cycle031_two_valuations.py
"""

from __future__ import annotations


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def U(n: int) -> int:
    x = 3 * n + 1
    return x >> v2(x)


def v3(n: int) -> int:
    n = abs(n)
    if n == 0:
        raise ValueError("v3(0)")
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e


def T(n: int) -> int:
    if n % 2 == 0:
        return n // 2
    return (3 * n + 1) // 2


def pair(n: int) -> tuple[int, int]:
    return (v2(n + 1), v2(3 * n + 1))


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

    # 5(β−c)+(β−c+3d)+3(log2(4/5)+2c−d) = 3 log2(9/5).
    # (3/2)^6 * (4/5)^3 = 3^6/5^3 = 9^3/5^3.
    # L'égalité des trois écarts tient pour d=0 et 3c=log2(15/8),
    # car (3/2)/(4/5)=15/8.
    if (
        5 + 1 + 3 == 9
        and 3**6 == 9**3
        and 5**3 == 125
        and 9**3 > 5**3
        and 3 * 5 * 8 == 2 * 4 * 15
    ):
        out.append(
            "PASS combinaison : coefficients de somme 9, "
            "5Δ7+Δ3+3Δ9 = 3 log2(9/5), et (3/2)/(4/5)=15/8"
        )
    else:
        out.append("FAIL combinaison des trois écarts")
        return out

    chain = (9, U(9), U(U(9)), U(U(U(9))))
    pairs = tuple(pair(x) for x in chain)
    if chain == (9, 7, 11, 17) and pairs[0] == pairs[3] == (1, 2):
        if (17 + 1) * 5 == (9 + 1) * 9 and 17 > 9:
            out.append(
                "PASS segment : 9→7→11→17, couples (1,2) aux bouts, "
                "18/10=9/5 et 17>9"
            )
        else:
            out.append("FAIL hausse du segment 9→17")
            return out
    else:
        out.append(f"FAIL segment {chain} {pairs}")
        return out

    # 16(U^3+1)=27n+45 et U^3−n=8+88s pour n=9+128s.
    if 16 * 18 != 27 * 9 + 45 or 16 * 216 != 27 * 128:
        out.append("FAIL identité 16(U^3+1)=27n+45")
        return out
    family_ok = True
    for s in range(256):
        n = 9 + 128 * s
        a = U(n)
        b = U(a)
        c = U(b)
        if (a, b, c) != (7 + 96 * s, 11 + 144 * s, 17 + 216 * s):
            family_ok = False
            break
        if (v2(3 * n + 1), v2(3 * a + 1), v2(3 * b + 1)) != (2, 1, 1):
            family_ok = False
            break
        if (pair(n), pair(a), pair(b), pair(c)) != ((1, 2), (3, 1), (2, 1), (1, 2)):
            family_ok = False
            break
        if 16 * (c + 1) != 27 * n + 45 or c <= n:
            family_ok = False
            break
    if family_ok:
        out.append(
            "PASS famille 9+128s : exposants 2,1,1, couples "
            "(1,2),(3,1),(2,1),(1,2), et 16(U^3+1)=27n+45>27(n+1)"
        )
    else:
        out.append(f"FAIL famille 128 en s={s}, n={n}")
        return out

    # Minima des deux hauteurs sur 9+128s.
    # 4a−3n=1, (a+1)/(n+1)>a/n, puis les deux rapports décalés valent 3/2
    # et les rapports non décalés les dépassent de 1 au numérateur croisé.
    # 144a−108n=36, donc (9/4)(a/n)>27/16.
    same_step = (
        4 * 7 - 3 * 9 == 1
        and 4 * 96 - 3 * 128 == 0
        and 9 - 7 == 2
        and 128 - 96 == 32
        and 2 * 12 == 3 * 8
        and 2 * 144 == 3 * 96
        and 2 * 11 - 3 * 7 == 1
        and 2 * 144 - 3 * 96 == 0
        and 2 * 18 == 3 * 12
        and 2 * 216 == 3 * 144
        and 2 * 17 - 3 * 11 == 1
        and 2 * 216 - 3 * 144 == 0
        and 144 * 7 - 108 * 9 == 36
        and 144 * 96 - 108 * 128 == 0
    )
    for s in range(1024):
        n = 9 + 128 * s
        a = U(n)
        b = U(a)
        c = U(b)
        if (a, b, c) != (7 + 96 * s, 11 + 144 * s, 17 + 216 * s):
            same_step = False
            break
        if 4 * a - 3 * n != 1 or (a + 1) * n - a * (n + 1) != n - a:
            same_step = False
            break
        if 2 * (b + 1) != 3 * (a + 1) or 2 * b - 3 * a != 1:
            same_step = False
            break
        if 2 * (c + 1) != 3 * (b + 1) or 2 * c - 3 * b != 1:
            same_step = False
            break
        if pair(n) != (1, 2) or pair(c) != (1, 2):
            same_step = False
            break
    if same_step:
        out.append(
            "PASS même pas : sur 9+128s, le produit des trois minima "
            "dépasse 27/16, et les couples des extrémités coïncident"
        )
    else:
        out.append(f"FAIL même pas en s={s}")
        return out

    failures = []
    family64_ok = True
    for s in range(256):
        n = 9 + 64 * s
        a = U(n)
        b = U(a)
        c = U(b)
        if (a, b, c) != (7 + 48 * s, 11 + 72 * s, 17 + 108 * s):
            family64_ok = False
            break
        if v2(c + 1) != 1:
            family64_ok = False
            break
        terminal = pair(c)
        if s % 2 == 0:
            if terminal != (1, 2):
                family64_ok = False
                break
        else:
            if terminal[0] != 1 or terminal[1] < 3:
                family64_ok = False
                break
            failures.append(s)
    if (
        family64_ok
        and failures == list(range(1, 256, 2))
        and U(U(U(73))) == 125
        and pair(125) == (1, 3)
    ):
        out.append(
            "PASS famille 9+64s : le couple terminal est (1,2) "
            "exactement pour s pair ; 73→125 a le couple (1,3)"
        )
    else:
        out.append(
            f"FAIL famille 64 : ok={family64_ok}, "
            f"{len(failures)} échecs, premier {failures[:1]}"
        )
        return out

    # n=1 : les pas impairs partent de 1, facteur 4/3, et v3((4/3)^s)=-s.
    product_ok = True
    state = 1
    num = 1
    den = 1
    for s in range(1, 41):
        # Deux pas : impair depuis 1, puis pair depuis 2.
        if state != 1 or (3 * state + 1) != 4 * state:
            product_ok = False
            break
        num *= 3 * state + 1
        den *= 3 * state
        state = T(state)
        if state != 2:
            product_ok = False
            break
        state = T(state)
        if state != 1 or v3(num) != 0 or v3(den) != s or num != 4**s or den != 3**s:
            product_ok = False
            break
    if product_ok:
        out.append("PASS n=1 : P_(2s)=(4/3)^s et v3=-s pour 1≤s≤40")
    else:
        out.append(f"FAIL produit n=1 au rang s={s}")
        return out

    # n=3, t=1 : l'unique indice est j=0, pair, et l'état est impair.
    # n=0 : aucun pas impair, le produit vide vaut 1.
    if (
        0 % 2 == 0
        and T(0) == 0
        and (3 * 3 + 1) == 10
        and v3(10) == 0
        and v3(9) == 2
        and all(T(n) != 0 for n in range(-1000, 1001) if n != 0)
        and T(0) == 0
    ):
        out.append(
            "PASS indice : n=3, t=1, j=0, P=10/9, v3=-2 ; "
            "n=0, produit vide 1 ; T(n)=0 seulement en 0 sur |n|≤1000"
        )
    else:
        out.append("FAIL indice du produit ou image nulle")
        return out

    # Après le premier pas impair, v3(n_t)=0 et la somme des v3
    # des états impairs égale v3(n), pour n≠0. Donc v3(P_t)=-O-v3(n)
    # et v3(n P_t)=-O. La fenêtre ne remplace pas l'argument :
    # une queue exclusivement paire forcerait son premier état à 0.
    # Il y a 128 départs de chaque signe. Le compteur suit les
    # temps t qui ont déjà vu un pas impair. Pour |n|≤128, la
    # longueur du préfixe pair est v2(n)≤7. Leur somme vaut
    # ∑_{k≥1} ⌊128/2^k⌋=127, donc 128×64−127=8065 couples.
    seen_pos = 0
    seen_neg = 0
    starts_pos = 0
    starts_neg = 0
    prefix_pos = 0
    prefix_neg = 0
    valuation_ok = True
    per_start_ok = True
    count_one = None
    count_minus_one = None
    count_128 = None
    count_minus_128 = None
    n0 = 0
    t = 0
    for n0 in list(range(-128, 0)) + list(range(1, 129)):
        k = v2(n0)
        if n0 > 0:
            starts_pos += 1
            prefix_pos += k
        else:
            starts_neg += 1
            prefix_neg += k
        state = n0
        odds = 0
        odd_valuation = 0
        count_n = 0
        for t in range(1, 65):
            if state % 2 == 1:
                if (3 * state + 1) % 3 != 1 or v3(3 * state + 1) != 0:
                    valuation_ok = False
                    break
                odd_valuation += v3(state)
                odds += 1
            # O(t) compte les transitions 0..t-1. Le préfixe pair
            # a la longueur k=v_2(|n|), donc O(t)≥1 équivaut à t≥k+1.
            if (odds >= 1) != (t >= k + 1):
                valuation_ok = False
                break
            state = T(state)
            if odds >= 1:
                count_n += 1
                if n0 > 0:
                    seen_pos += 1
                else:
                    seen_neg += 1
                if (
                    v3(state) != 0
                    or (state << t) % 3 == 0
                    or v3(n0) - odd_valuation != 0
                ):
                    valuation_ok = False
                    break
        else:
            if count_n != 64 - k:
                per_start_ok = False
                valuation_ok = False
        if n0 == 1:
            count_one = count_n
        elif n0 == -1:
            count_minus_one = count_n
        elif n0 == 128:
            count_128 = count_n
        elif n0 == -128:
            count_minus_128 = count_n
        if not valuation_ok:
            break
    prefix_closed = sum(128 // (1 << k) for k in range(1, 8))
    pair_count = 128 * 64 - prefix_closed
    if (
        valuation_ok
        and per_start_ok
        and starts_pos == 128
        and starts_neg == 128
        and prefix_pos == prefix_closed
        and prefix_neg == prefix_closed
        and prefix_closed == 127
        and pair_count == 8065
        and seen_pos == pair_count
        and seen_neg == pair_count
        and count_one == 64
        and count_minus_one == 64
        and count_128 == 57
        and count_minus_128 == 57
    ):
        out.append(
            "PASS valuation : 8065 couples (n,t) au total par signe, "
            "sur 128 départs ; chaque départ en compte 64-v2(|n|), "
            "de 57 à 64 ; v3(P_t)=-O(t)-v3(n) et v3(n P_t)=-O(t)"
        )
    else:
        out.append(
            f"FAIL valuation pos={seen_pos} neg={seen_neg} "
            f"starts={starts_pos},{starts_neg} "
            f"prefix={prefix_pos},{prefix_neg} "
            f"ok={valuation_ok} n={n0} t={t}"
        )
    return out


if __name__ == "__main__":
    lines = passes()
    for line in lines:
        print(line)
    if any(line.startswith("FAIL") for line in lines):
        raise SystemExit(1)
