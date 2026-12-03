#!/usr/bin/env python3
"""Contrôles du cycle 027.

La borne uniforme sur le nombre de circuits est fausse, y compris
parmi les temps finis. Ces contrôles ne sont pas la preuve. Ils
vérifient le pas 11 mod 16, le résidu -5, la progression de temps
q+1, le mot de parités, le temps t=1 sur 1 mod 4, et t=1 sur A3.

Usage : python3 research/checks/cycle027_circuit_count.py
"""

from __future__ import annotations


def v2(n: int) -> int:
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def S(n: int) -> int:
    k = v2(n + 1)
    h = (n + 1) // 2**k
    m = 3**k * h - 1
    return m // 2 ** v2(m)


def t_circuit(n: int, cap: int = 10000) -> int:
    x = n
    for step in range(1, cap + 1):
        x = S(x)
        if x < n:
            return step
    return cap + 1


def passes() -> list[str]:
    out: list[str] = []

    # Pas direct : n ≡ 11 (mod 16) monte, avec k=2 et ℓ=1.
    direct_ok = True
    for t in range(0, 5000):
        n = 16 * t + 11
        k = v2(n + 1)
        h = (n + 1) // 4
        m = 9 * h - 1
        if k != 2 or v2(m) != 1 or S(n) != 18 * t + 13 or S(n) <= n:
            direct_ok = False
            break
        if (9 * n + 5) // 8 != S(n):
            direct_ok = False
            break
    if direct_ok and S(11) == 13 and t_circuit(11) == 2:
        out.append("PASS n≡11 mod 16 : k=2, ℓ=1, S=(9n+5)/8>n ; t(11)=2")

    # 1 mod 4, n>1 : un seul circuit, et il descend.
    mod4_ok = all(t_circuit(n) == 1 for n in range(5, 20001, 4))
    if mod4_ok and v2(5 + 1) == 1 and S(5) == 1:
        out.append("PASS n≡1 mod 4, 5≤n≤19997 : t(n)=1")

    # Relèvement : q circuits de type (2,1), donc t≥q+1.
    a = 11
    modulus = 16
    lift_ok = True
    samples: list[tuple[int, int, int]] = []
    for q in range(1, 13):
        if a % modulus != a or S(a) <= a:
            lift_ok = False
            break
        x = a
        for j in range(q):
            if x % 16 != 11:
                lift_ok = False
                break
            nxt = (9 * x + 5) // 8
            if nxt != S(x) or nxt <= x:
                lift_ok = False
                break
            x = nxt
        if not lift_ok:
            break
        got = t_circuit(a)
        if got < q + 1:
            lift_ok = False
            break
        samples.append((q, a, got))
        if q <= 6:
            for extra in range(1, 4):
                other = a + modulus * extra
                y = other
                for _ in range(q):
                    if y % 16 != 11 or S(y) <= y:
                        lift_ok = False
                        break
                    y = S(y)
                if t_circuit(other) < q + 1:
                    lift_ok = False
                if not lift_ok:
                    break
        if not lift_ok:
            break
        # Prolonger d'un cran : S^q(a) ≡ 11 (mod 16).
        image = a
        for _ in range(q):
            image = (9 * image + 5) // 8
        delta = (11 - image) % 16
        if delta % 2:
            lift_ok = False
            break
        s = (delta // 2) % 8
        a = a + modulus * s
        modulus *= 8
        if a % 16 != 11:
            lift_ok = False
            break
    if lift_ok and samples[0] == (1, 11, 2) and samples[1] == (2, 123, 3):
        out.append(
            "PASS relèvement jusqu'à q=12 : la classe porte t≥q+1, et a_2=123"
        )

    # A3 : un seul run, donc t=1, malgré τ_U=m.
    def a3(m: int) -> int:
        mod = 1 << (m + 1)
        target = 1 + (1 << m)
        q = target * pow(3**m, -1, mod) % mod
        while (4**m - 3**m) * q <= (1 << m) - 1:
            q += mod
        return (1 << m) * q - 1

    a3_ok = True
    a3_ns = []
    for m in range(1, 9):
        n = a3(m)
        if v2(n + 1) != m or t_circuit(n) != 1:
            a3_ok = False
            break
        a3_ns.append(n)
    if a3_ok and a3_ns[:5] == [9, 19, 87, 15, 863]:
        out.append("PASS A3, 1≤m≤8 : un run, t=1, exemples 9,19,87,15,863")

    # B15 ne fournit pas la famille : le premier circuit sort au-dessus,
    # mais le temps de circuits reste petit sur ce segment.
    b15_above = True
    b15_t = []
    b15_val = True
    for k in range(1, 31):
        if v2(5 * 3**k - 1) != (1 if k % 2 else 2):
            b15_val = False
            break
    for k in range(3, 12):
        n = 5 * 2**k - 1
        if S(n) <= n:
            b15_above = False
            break
        b15_t.append(t_circuit(n))
    if (
        b15_above
        and b15_val
        and max(b15_t) < 12
        and b15_t[2] == t_circuit(159)
    ):
        out.append(
            "PASS 5·2^k-1, 3≤k≤11 : S(n)>n et t reste ≤"
            f"{max(b15_t)} ; v_2(5·3^k-1) vaut 1 ou 2 pour 1≤k≤30"
        )

    # Le témoin 27 est dans la classe, et sa première descente de circuit
    # n'est pas le premier pas accéléré.
    if 27 % 16 == 11 and S(27) == 31 and t_circuit(27) == 15:
        out.append("PASS 27≡11 mod 16, S(27)=31, t(27)=15")

    # Le résidu du relèvement est -5. Le représentant positif construit
    # par le script coïncide avec 2^{3q+1}-5.
    residue_ok = True
    residue = 11
    residue_mod = 16
    for q in range(1, 13):
        if residue != residue_mod - 5 or v2(residue + 5) != 3 * q + 1:
            residue_ok = False
            break
        image = residue
        for _ in range(q):
            image = (9 * image + 5) // 8
        delta = (11 - image) % 16
        if delta % 2:
            residue_ok = False
            break
        step = (delta // 2) % 8
        residue = residue + residue_mod * step
        residue_mod *= 8
    if residue_ok and (2 ** 7 - 5) == 123:
        out.append(
            "PASS résidu : pour 1≤q≤12, le représentant vaut 2^{3q+1}-5"
        )

    # Temps fini exact q+1 sur la progression de la revue 6162683641.
    finite_ok = True
    finite_seen = []
    for q in range(1, 33):
        mod_u = 2 ** (q + 2)
        unit = pow(3, 2 * q + 1, mod_u)
        u0 = (7 * pow(unit, -1, mod_u)) % mod_u
        if u0 % 2 == 0:
            finite_ok = False
            break
        for extra in range(4):
            u = u0 + extra * mod_u
            n = 2 ** (3 * q + 1) * u - 5
            x = n
            for _ in range(q):
                if x % 16 != 11:
                    finite_ok = False
                    break
                nxt = (9 * x + 5) // 8
                if nxt != S(x) or nxt <= n:
                    finite_ok = False
                    break
                x = nxt
            if not finite_ok:
                break
            if x % 4 != 1 or S(x) >= n or t_circuit(n) != q + 1:
                finite_ok = False
                break
            if S(x) * 2 ** (q + 3) >= 6 * 9**q * u:
                finite_ok = False
                break
        if not finite_ok:
            break
        if q in (1, 2, 8):
            finite_seen.append((q, 2 ** (3 * q + 1) * u0 - 5))
    if finite_ok and finite_seen[0] == (1, 75) and t_circuit(75) == 2:
        out.append(
            "PASS progression : 1≤q≤32, quatre départs, t(n)=q+1 ; t(75)=2"
        )

    # Un seul résidu impair réalise les q départs 11 mod 16.
    unique_ok = True
    for q in range(1, 7):
        modulus = 2 ** (3 * q + 1)
        found = []
        for r in range(1, modulus, 2):
            x = r
            good = True
            for _ in range(q):
                if x % 16 != 11:
                    good = False
                    break
                x = S(x)
            if good:
                found.append(r)
        if found != [modulus - 5]:
            unique_ok = False
            break
    if unique_ok:
        out.append(
            "PASS unicité : pour 1≤q≤6, le seul résidu impair est -5"
        )

    # Mot de parités (110)^q 1, lu sur T, pour le premier départ de chaque q.
    def T(n: int) -> int:
        if n % 2 == 0:
            return n // 2
        return (3 * n + 1) // 2

    word_ok = True
    for q in range(1, 9):
        mod_u = 2 ** (q + 2)
        u0 = (7 * pow(pow(3, 2 * q + 1, mod_u), -1, mod_u)) % mod_u
        n = 2 ** (3 * q + 1) * u0 - 5
        bits = []
        x = n
        for _ in range(3 * q + 1):
            bits.append(1 if x % 2 else 0)
            x = T(x)
        if bits != [1, 1, 0] * q + [1]:
            word_ok = False
            break
    if word_ok:
        out.append(
            "PASS mot (110)^q 1 de longueur 3q+1, pour 1≤q≤8, lu sur T"
        )

    return out


def main() -> None:
    rows = passes()
    for row in rows:
        print(row)
    if len(rows) != 10 or any(not row.startswith("PASS") for row in rows):
        raise SystemExit(f"attendu 10 PASS, obtenu {rows}")


if __name__ == "__main__":
    main()
