#!/usr/bin/env python3
"""Contrôles du cycle 024.

Le fac-similé de 1985 n'est pas dans le dépôt. Ces contrôles ne le
relisent pas. Ils vérifient que (log2 3)^{-1} est dans (1/2, 2/3),
que (2.1) est la carte raccourcie T, que le test signé de U_D est
vide sur une suite qui tend vers -l'infini et sur le cycle -5, que
l'indice de l'inversion de (2.32) est l'ordre des minima et non leur
rang, et que les orbites de 1 à 64 qui atteignent 1 ont U_D vide.
Une borne inférieure par un réel de (1/2, 2/3) n'est pas l'égalité
de H16. L'ensemble vide ne borne pas une trajectoire qui tend vers
-l'infini.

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

    # Suite a_t = -t. Le successeur est déjà strictement plus petit,
    # donc aucun terme n'est un minimum strict de sa queue.
    if all(-(t + 1) < -t for t in range(1, 101)):
        out.append("PASS U vide si la suite tend vers -infini")
    else:
        out.append("FAIL suite negative")

    # Le successeur peut monter alors qu'un terme ultérieur descend.
    # a = (-5, -4, -10, -11, -12, ...). -4 > -5, mais -10 < -5.
    if -4 > -5 and -10 < -5 and all(-t < -5 for t in range(10, 40)):
        out.append("PASS un iteré ultérieur, pas forcément le suivant")
    else:
        out.append("FAIL quantificateur ultérieur")

    # Cycle -5 -> -7 -> -10 -> -5. Aucun terme ne majore strictement sa queue.
    cycle = [-5, -7, -10]
    if [T(n) for n in cycle] == [-7, -10, -5] and not _has_strict_future_min(cycle, 0):
        out.append("PASS cycle -5 a U vide")
    else:
        out.append("FAIL cycle -5")

    # a_t = 100 pour t <= 30, a_31 = 3, a_t = t pour t >= 32.
    # Le premier minimum strict de queue vaut 3, au rang 31, donc à l'ordre 1.
    # Pour c_1 = 1 et eta = 0, l'inversion demande u >= j, pas u >= rang.
    if (
        _first_strict_minimum() == (3, 31)
        and 3 >= 1
        and 3 < 31
    ):
        out.append("PASS l'indice de l'inversion est l'ordre, pas le temps")
    else:
        out.append("FAIL indice")

    # Toute orbite positive qui atteint 1 a U vide : 1 -> 2 -> 1.
    if _positive_orbits_that_reach_one_have_empty_u(64):
        out.append("PASS les orbites 1..64 qui atteignent 1 ont U vide")
    else:
        out.append("FAIL orbites positives")

    return out


def _has_strict_future_min(seq: list[int], cycle_at: int) -> bool:
    """Vrai si un terme de seq majore strictement toute sa queue infinie.

    La queue après le dernier terme reprend au rang cycle_at.
    """
    cycle = seq[cycle_at:]
    extended = seq + cycle
    for i, value in enumerate(seq):
        if all(later > value for later in extended[i + 1 :]):
            return True
    return False


def _first_strict_minimum() -> tuple[int, int]:
    def value(t: int) -> int:
        if t <= 30:
            return 100
        if t == 31:
            return 3
        return t

    for t in range(1, 31):
        if value(31) >= value(t):
            raise RuntimeError(t)
    for s in range(32, 80):
        if value(s) <= 3:
            raise RuntimeError(s)
    # Pour t >= 32, a_s = s > t = a_t dès que s > t.
    return (3, 31)


def _positive_orbits_that_reach_one_have_empty_u(limit: int) -> bool:
    for start in range(1, limit + 1):
        seq, cycle_at = _orbit_until_repeat(start)
        if 1 not in seq:
            return False
        if _has_strict_future_min(seq, cycle_at):
            return False
    return True


def _orbit_until_repeat(start: int) -> tuple[list[int], int]:
    seen: dict[int, int] = {}
    seq: list[int] = []
    n = start
    for _ in range(100000):
        if n in seen:
            return seq, seen[n]
        seen[n] = len(seq)
        seq.append(n)
        n = T(n)
    raise RuntimeError(start)


def main() -> None:
    lines = passes()
    print("\n".join(lines))
    if any(line.startswith("FAIL") for line in lines):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
