# Cycle 031 — Deux coefficients de valuation ne donnent pas une descente stricte

Date : 3 décembre 2026. Axe **A**.
Branche : `research/memory`. Script : [`../checks/cycle031_two_valuations.py`](../checks/cycle031_two_valuations.py).

**Verdict.** La revue `6163458428` confirme B37, X78, X79 et X80.
Aucune correction de ces énoncés. La précision qu'elle ajoute sur
les départs négatifs n'est pas adoptée. Pour tous réels \(c,d\),
\[
V(n)=\log_2(n+1)+c\,v_2(n+1)+d\,v_2(3n+1)
\]
ne vérifie pas \(V(U(n))<V(n)\) pour tout impair \(n>1\) (B38).
Les trois pas \(U(3)=5\), \(U(7)=11\) et \(U(9)=7\) suffisent, et
l'incompatibilité est \(9>5\). C'est l'obstruction de B17, avec un
second coefficient qui s'annule sur \(7\to 11\). Aucune trajectoire
n'est exclue. Aucun autre coefficient n'est cherché.

## 0. Revue traitée

La revue `6163458428` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `841fdc84a07d2bb416edf634fe117aa17396fe4a`, tête de la PR #27
au moment de cette relecture. Elle confirme B37 pour \(n>0\), le
quotient indéfini seulement en \(n=0\) (X79), et la convergence pour
\(n\le 0\) (X80). Les facteurs impairs sur \(n<0\) restent dans
\([2/3,1)\). À \(n=-1\), \(\Phi_t=-1+(2/3)^t\). Sur
\(-5\to-7\to-10\), \(p=3\), \(o=2\) et \(8<9\). Elle confirme aussi
X78 : depuis \(1\), \(R(t)/t\to\tfrac12\log_2(4/3)\) annule exactement
\(\tfrac12\log_2 3-1\), et \(a_t=2^{-t}-1\) tend vers \(-1\). Aucune
de ces phrases n'est reprise comme correction.

La revue ajoute une caractérisation : pour \(n<0\), la limite réelle
vaudrait \(n\) si et seulement si l'orbite est bornée. Cette phrase
n'est pas adoptée. Le sens borné, un produit de période dans \((0,1)\),
n'est pas écrit comme lemme. Le sens non borné cite l'estimation (6)
de Garcia–Tal pour la carte réfléchie \(y\mapsto(3y-1)/2\). Ce PDF
n'est pas rouvert. La phrase ne décide pas si une orbite négative non
bornée existe, et elle n'étend pas B37. L'abandon du cycle 030 reste :
ne pas étendre la série réelle aux entiers négatifs. Le domaine errant
de \(f_0\) reste non lu. L'entrée 115 n'est pas adoptée.

## 1. Porte d'antériorité

**Candidat.** Pour tous réels \(c,d\), il n'existe pas de descente
stricte de \(V\) à chaque pas de \(U\) sur tout impair \(n>1\).

**Obstacle.** B17 exclut toute fonction de la seule valuation
\(v_2(n+1)\). Le terme \(d\,v_2(3n+1)\) peut, sur un pas où cette
valuation change, compenser la hausse logarithmique. Sans les trois
pas, ce terme pourrait sembler réparer le cas \(c>\beta\).

**Intérêt.** Une fonction de Lyapunov stricte, propre et minorée,
prouverait la conjecture. Réfuter cette forme retire une famille
explicite. Elle ne contraint aucune trajectoire.

**Résultat le plus proche.** B17, cycle 012, avec les mêmes trois
entiers. Le théorème 3.1 de Chang, déjà lu, exclut
\(\log_2 n+g(n\bmod 2^k)\) pour \(k\) fixé. Le §4(2), déjà lu, laisse
au lecteur \(\log_2 n+h(v_2(n+1))\), sans second coefficient. Le PDF
n'est pas rouvert. Une recherche ciblée sur la forme
\(\log_2(n+1)+c\,v_2(n+1)+d\,v_2(3n+1)\) n'a pas produit d'énoncé qui
dise que tout couple \((c,d)\) échoue. Chang rappelle que son théorème
ne couvre pas une fonction de \(v_2(n+1)\). Cette recherche n'épuise
pas la littérature.

**Écart.** B17 n'a pas de terme \(d\,v_2(3n+1)\). Sur \(7\to 11\),
cette valuation vaut \(1\) aux deux bouts, donc le coefficient
s'annule et l'écart redevient \(\beta-c\). Ce calcul n'est pas une
citation de B17.

**Classement.** Même obstruction que B17. La phrase à deux
coefficients n'a pas été trouvée écrite. POTENTIELLEMENT NOUVEAU
comme phrase, confiance modérée, signification faible.

**Décision.** GO pour enregistrer la réfutation demandée par
l'agenda. NO-GO pour en chercher d'autres coefficients, pour en faire
une descente, et pour rouvrir Chang au-delà du théorème 3.1 et du
§4(2) déjà lus.

Deux autres candidats ont été écartés sans expérience supplémentaire.
Une fonction arbitraire du couple \((v_2(n+1),v_2(3n+1))\) voit quatre
paires distinctes sur \(\{3,5,7,9,11\}\) : \((2,1)\), \((1,4)\),
\((3,1)\) et \((1,2)\). Les trois pas ne ferment pas cette forme, et
l'agenda interdit d'autres coefficients. Le produit réel de B37 tend
vers \(0\) dans \(\mathbb Q_3\) dès que \(O(t)\to\infty\), parce que
\(3n+1\equiv 1\pmod 3\). Deux complétions peuvent différer. Ce n'est
pas une contrainte, et ce n'est pas développé.

## 2. Les trois pas

Soit \(\beta=\log_2(3/2)\). Pour \(n\) impair,
\(U(n)=(3n+1)/2^{v_2(3n+1)}\). Les valeurs sont \(U(3)=5\),
\(U(7)=11\) et \(U(9)=7\). Les valuations
\((v_2(n+1),v_2(3n+1))\) sont
\[
3\mapsto(2,1),\quad 5\mapsto(1,4),\quad 7\mapsto(3,1),\quad
9\mapsto(1,2),\quad 11\mapsto(2,1).
\]
Les rapports de hauteur sont exacts :
\((5+1)/(3+1)=(11+1)/(7+1)=3/2\) et \((7+1)/(9+1)=4/5\).

L'écart \(V(11)-V(7)\) vaut \(\beta-c\), car les deux termes en \(d\)
valent \(1\). La décroissance stricte exige \(c>\beta\).

L'écart \(V(5)-V(3)\) vaut \(\beta-c+3d\). La décroissance stricte
exige \(c-3d>\beta\), donc \(d<(c-\beta)/3\).

L'écart \(V(7)-V(9)\) vaut \(\log_2(4/5)+2c-d\). La décroissance
stricte exige \(d>2c+\log_2(4/5)\).

Ces trois inégalités sont incompatibles. Les deux bornes sur \(d\)
donneraient
\[
2c+\log_2(4/5)<(c-\beta)/3.
\]
En multipliant par \(3\),
\(6c+3\log_2(4/5)<c-\beta\), donc
\(5c<-\beta+3\log_2(5/4)\). Avec \(c>\beta\),
\[
6\beta<3\log_2(5/4),\qquad
2\log_2(3/2)<\log_2(5/4),\qquad
9/4<5/4.
\]
Or \(9>5\). Contradiction.

Les inégalités larges \(c\ge\beta\), \(d\ge 2c+\log_2(4/5)\) et
\(c-3d\ge\beta\) donneraient \(9\le 5\), également faux. Même une
décroissance non stricte échoue sur l'un des trois pas.

Le point \(n=1\) est hors de l'énoncé : \(U(1)=1\). La grille
rationnelle du script ne prouve pas l'incompatibilité. La comparaison
\(9>5\) la prouve.

## 3. Statut

B38 est cette incompatibilité. Elle étend la famille linéaire de B17
par un coefficient, et elle utilise les mêmes trois entiers. Ce n'est
pas une contrainte sur une orbite, ni une preuve de Syracuse. Chang
n'est pas une prémisse : son théorème 3.1 fixe le module, et le §4(2)
ne contient pas \(v_2(3n+1)\).

## 4. Prochaine question

Les cycles 025 à 030 ont lu des densités, une exclusion de cycle, un
cylindre, une annonce sans preuve, puis une équivalence avec l'existence
d'une orbite non bornée. B38 ferme le dernier ansatz linéaire nommé
dans l'agenda. On n'ajoute plus de coefficient de valuation à
\(\log_2(n+1)\). On ne rouvre ni B17, ni B18, ni B19, ni Chang, ni
H16, ni le §6, ni `math/0309224` pour la même phrase, ni le PDF de
1999, ni Terras, ni Tao, ni Korec, ni Everett, ni Steiner, ni
Chamberland, ni Garcia–Tal, ni la série réelle de B37.

Axe **C**, cycle 032, non entamé. Lire seulement l'énoncé du théorème
de Matthews et Watts, *Acta Arith.* 43 (1984), que l'entrée 123
résume par une limite géométrique sous équirépartition. Pour la carte
du dépôt, l'annotation déjà lue donne le produit des pentes \(3<4\).
Si le théorème, lu sur le PDF, ne donne pour cette carte que
l'incompatibilité déjà écrite en B6, classer cet énoncé ALREADY KNOWN
et ne pas le redémontrer. Si le PDF n'est pas obtenu, écrire PRIOR ART
UNVERIFIED et ne pas deviner. Ne pas rouvrir l'entrée 123 du fichier
déjà empreinté pour y relire la même annotation.

## 5. Mises à jour

- `proved.md` : B38.
- `counterexamples.md` : X81.
- `hypotheses.md` : H7 enregistre le second coefficient.
- `prior_art.md` : cycle 031.
- `abandoned.md` : ne plus ajouter un coefficient de valuation.
- `reviews.md` : `6163458428`.
- `agenda.md` : le blocage est levé, et la question suivante est le
  théorème de 1984.

## 6. Reproduire

```sh
python3 research/checks/cycle031_two_valuations.py
```

Sortie attendue : 6 lignes `PASS`.
