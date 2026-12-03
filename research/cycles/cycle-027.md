# Cycle 027 — Le nombre de circuits avant la première descente n'est pas borné

Date : 3 décembre 2026. Axe **A**.
Branche : `research/memory`. Script : [`../checks/cycle027_circuit_count.py`](../checks/cycle027_circuit_count.py).

**Verdict.** La revue `6162585788` confirme B32 et X74. Aucune
correction du cycle 026. L'argument qu'elle ajoute pour l'équation
d'exposant \(\ell\) n'est pas adopté. Pour un impair \(n>1\), le temps
\(t(n)\) de circuits avant la première descente n'est pas borné (B33,
X75). La famille est le glissement \(n\equiv 11\pmod{16}\), déjà du
type d'A3. DIRECT COROLLARY. Aucune formule close n'est écrite.
Aucune trajectoire arbitraire n'est exclue.

## 0. Revue traitée

La revue `6162585788` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `6687d6db4a4a9c09ef07f36e894544b81841de4c`, tête de la PR #27
au moment de cette relecture. Elle confirme l'application du lemme 15
à la période doublée et les restes \(2\) et \(5\) de X74. Le cycle 026
n'est pas réécrit.

Elle affirme aussi que l'équation affichée, d'exposant \(\ell\), n'a
que la solution positive \((1,1,1)\), par le lemme 2.2(i) de Lagarias
et un contrôle fini. Ce lemme n'est pas ouvert. L'argument n'est pas
adopté. Le lemme 15 ne décide toujours pas cette équation. Elle n'est
pas l'équation de fermeture. Barina (2025) est cité pour un contrôle
jusqu'à \(2^{71}\) et n'est pas ouvert. Le scan de Steiner n'est pas
rouvert. La borne \(5\cdot 2^{60}\) n'est pas refaite.

Ce cycle commence le 3 décembre 2026. Le cycle 023, commit `da8b0ba`,
est du même jour à 00:12:39 UTC. Les cycles 024, 025 et 026 sont les
trois suivants. Celui-ci est le cinquième de la fenêtre. La relecture
attendue au cycle 026 est celle qui vient d'être traitée.

## 1. Porte d'antériorité

**Candidat.** Pour un impair positif \(n\),
\(k=v_2(n+1)\), \(h=(n+1)/2^k\), \(m=3^k h-1\) et
\(S(n)=m/2^{v_2(m)}\). Le temps
\(t(n)=\min\{t\ge 1:S^t(n)<n\}\) vaut \(+\infty\) si l'ensemble est
vide. Existe-t-il un entier \(T\) tel que \(t(n)\le T\) pour tout
impair \(n>1\) ?

**Obstacle.** B32 exclut un circuit qui revient au départ. Une borne
uniforme sur le nombre de circuits serait un autre énoncé. Si elle
était vraie, la suite des départs de runs descendrait en un nombre
de pas indépendant de \(n\).

**Intérêt.** Montrer que la borne est fausse ferme une piste. Cela
n'exclut pas une orbite qui ne descend pas.

**Résultat le plus proche.** A3 : pour chaque \(m\), un cylindre a
\(\tau_U=m\), en un seul run. X40 : si \(n\equiv 1\pmod 4\) et
\(n>1\), alors \(U(n)<n\). Le codage est celui de Terras, déjà A1.
B15 donne un excès de pas accélérés, pas un compte de circuits.

**Écart.** A3 fait grandir \(\tau_U\) à l'intérieur d'un seul circuit,
donc \(t=1\) sur ces exemples. La borne uniforme de \(t\) n'en tombe
pas. Le glissement \(n\equiv 3\pmod 4\) peut, lui, enchaîner plusieurs
circuits courts.

**Classification.** DIRECT COROLLARY du cylindre de parité. Confiance
élevée : la preuve ci-dessous n'utilise que la définition de \(S\) et
un relèvement modulo une puissance de \(2\).

**Décision.** GO pour la seule réfutation élémentaire. NO-GO pour une
formule close du résidu, pour un nouvel énoncé hors du cylindre, et
pour redémontrer A3 ou X40.

## 2. Deux temps

Si \(n>1\) et \(n\equiv 1\pmod 4\), alors \(n=4a+1\) avec \(a\ge 1\).
Donc \(n+1=2(2a+1)\) et \(2a+1\) est impair, si bien que \(k=1\) et
\(S(n)=U(n)\). De plus \(3n+1=4(3a+1)\), donc
\(U(n)\le(3n+1)/4=3a+1<n\). C'est X40. Ainsi \(t(n)=1\).

Si \(n\equiv 11\pmod{16}\), écrivons \(n=16t+11\). Alors
\(n+1=4(4t+3)\) avec \(4t+3\) impair, donc \(k=2\) et \(h=4t+3\).
Ensuite \(9h-1=2(18t+13)\) et \(18t+13\) est impair, donc \(\ell=1\) et
\[
S(n)=18t+13=(9n+5)/8=n+2t+2>n.
\]
Le premier circuit monte. En particulier \(t(n)\ge 2\).

## 3. Relèvement

Pour \(q\ge 1\), posons \(M_q=2^{4+3(q-1)}\). Il existe un résidu
\(a_q\) modulo \(M_q\) tel que tout entier positif
\(n\equiv a_q\pmod{M_q}\) satisfait \(S^j(n)\equiv 11\pmod{16}\) pour
\(0\le j<q\), et \(S^j(n)>n\) pour \(1\le j\le q\). Donc \(t(n)\ge q+1\).

Pour \(q=1\), \(a_1=11\) et \(M_1=16\). C'est le §2.

Supposons l'énoncé au rang \(q\). Sur cette classe, chacun des \(q\)
premiers départs de circuit est congru à \(11\) modulo \(16\), donc
chaque pas est \(\varphi(x)=(9x+5)/8\). Pour \(n=a_q+M_q s\),
\[
\varphi^q(n)=\varphi^q(a_q)+9^q M_q s/8^q.
\]
L'exposant de \(M_q/8^q\) vaut \(4+3(q-1)-3q=1\). Le second terme est
donc \(2\cdot 9^q s\). Modulo \(16\), \(9^2\equiv 1\), donc \(9^q\equiv 1\)
si \(q\) est pair et \(9^q\equiv 9\) si \(q\) est impair. Dans les deux
cas, \(2\cdot 9^q\equiv 2\pmod{16}\).

La condition \(\varphi^q(n)\equiv 11\pmod{16}\) s'écrit
\(2s\equiv 11-\varphi^q(a_q)\pmod{16}\). Le membre de droite est pair,
car \(\varphi^q(a_q)\) est impair. Elle a une solution \(s\), unique
modulo \(8\). Le nouveau module est \(8M_q=M_{q+1}\), et le nouveau
résidu reste dans l'ancienne classe.

Sur cette sous-classe, \(S^j(n)\equiv 11\pmod{16}\) pour
\(0\le j\le q\). Le pas du §2 appliqué à \(S^q(n)\) donne
\(S^{q+1}(n)>S^q(n)\). L'hypothèse de récurrence donne \(S^q(n)>n\),
donc \(S^{q+1}(n)>n\). Les pas \(1\le j\le q\) restent strictement
au-dessus de \(n\). C'est l'énoncé au rang \(q+1\), et \(t(n)\ge q+2\).

Le résidu positif \(a_q\) vérifie \(a_q\equiv 11\pmod{16}\). Pour chaque
\(q\ge 1\), il existe donc un impair \(n>1\) avec \(t(n)\ge q+1\).
Aucune borne uniforme n'existe, déjà dans la seule classe
\(11\pmod{16}\).

## 4. Ce que cette famille n'est pas

Le cylindre d'A3, \(n=2^m q-1\) avec la congruence du fichier de base,
a un seul run de longueur \(m\) et \(S(n)=U^m(n)<n\). Donc \(t(n)=1\).
Les exemples \(m=1,\ldots,5\) sont \(9,19,87,15,863\). Un temps accéléré
arbitrairement grand ne donne pas un grand nombre de circuits.

B15 montre \(S(5\cdot 2^k-1)>5\cdot 2^k-1\) pour \(k\ge 3\), donc
\(t\ge 2\). L'excès non borné de ce cycle est un nombre de pas de
\(U\). Sur \(3\le k\le 11\), le script trouve \(t\le 8\). Ce segment
n'est pas une preuve, et ce n'est pas la famille utilisée au §3.

Une forme close de \(a_q\) n'est pas écrite. La famille est le
glissement des \(n\equiv 3\pmod 4\), et l'agenda demandait de s'arrêter
à la réfutation.

## 5. Statut

B33 est cette réfutation. X75 est l'énoncé uniforme. La classification
est DIRECT COROLLARY du codage déjà enregistré en A1, A3 et X40.
Chaque \(q\) ne contraint que son cylindre. Aucune trajectoire
divergente n'est exclue. H18, H16, B29, B30, B31 et B32 sont
inchangés. L'équation d'exposant \(\ell\) reste non décidée ici.

Les cycles 024, 025 et 026 lisaient des énoncés déjà connus. Celui-ci
est un corollaire du même genre. La direction des bornes uniformes de
descente s'arrête. La lecture d'un théorème classique d'exclusion de
cycle ou de densité s'arrête aussi.

Le script donne 6 lignes `PASS`.

## 6. Prochaine question

Axe **B**, cycle 028, non entamée. H16 demande
\(\liminf\log_2(n_t+1)/t=0\) pour une orbite positive non bornée.
B6 donne l'inégalité \(\ge 0\). B29 est l'équivalence avec deux autres
limites, pas leur preuve. La prochaine porte ne cherche pas une
nouvelle enquête. Elle relit seulement les énoncés déjà extraits dans
`prior_art.md` et les PDF déjà empreintés. Si l'une de ces pages énonce
déjà la borne supérieure pour toute orbite divergente positive, classer
ALREADY KNOWN. Sinon, enregistrer PRIOR ART UNVERIFIED et ne pas
essayer de preuve. Ne pas rouvrir le fac-similé du Monthly, Chamberland,
Tao, Korec, Everett, Steiner, ni le cylindre du §3. Ne pas écrire la
formule du résidu \(a_q\).
