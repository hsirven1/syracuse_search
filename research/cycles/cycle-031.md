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
n'est exclue. Aucun autre coefficient n'est cherché. La revue
`6163549846` confirme B38 et X81. Le §7 enregistre B39 et retire la
phrase fausse sur \(\mathbb Q_3\) (X82). La revue `6163618686`
confirme ces énoncés. Le §9 précise la somme des coefficients, le
pas commun aux deux hauteurs, et les indices du produit 3-adique.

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

Deux autres candidats ont été écartés dans cette première rédaction.
Une fonction arbitraire du couple \((v_2(n+1),v_2(3n+1))\) voit quatre
paires distinctes sur \(\{3,5,7,9,11\}\) : \((2,1)\), \((1,4)\),
\((3,1)\) et \((1,2)\). Les trois pas \(U(3)=5\), \(U(7)=11\) et
\(U(9)=7\) ne ferment pas cette forme. Le §7 montre qu'un autre
segment la ferme (B39). La phrase qui faisait tendre le produit réel
de B37 vers \(0\) dans \(\mathbb Q_3\) est fausse (X82) : la valuation
de chaque facteur est négative. Le §7 la remplace. Cette correction
ne contraint aucune trajectoire, et elle ne modifie pas B37.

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

Sortie attendue : 14 lignes `PASS`. Les six premières couvrent B38.
Les huit suivantes couvrent le certificat de la revue, B39, le pas
commun, la famille \(9+64s\) et X82.

## 7. Correctif de la revue `6163549846`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`5614028db3363b64c19bb7c8088ccd1e4597dbcf`, tête de la PR #27 au moment
de cette relecture. Elle confirme B38 et X81. Les écarts sont
\(\Delta_7=\beta-c\), \(\Delta_3=\beta-c+3d\) et
\(\Delta_9=\log_2(4/5)+2c-d\). La combinaison
\(5\Delta_7+\Delta_3+3\Delta_9\) annule \(c\) et \(d\). Elle vaut
\(6\log_2(3/2)+3\log_2(4/5)=\log_2(3^6/5^3)=3\log_2(9/5)\).
Comme \(9^3=729>125=5^3\), cette somme est strictement positive, donc
l'un des trois écarts l'est. Si les trois étaient strictement
inférieurs à \(\log_2(9/5)/3\), la combinaison, dont les coefficients
\(5\), \(1\) et \(3\) ont pour somme \(9\), serait strictement
inférieure à \(3\log_2(9/5)\). Le
maximum vaut donc au moins \(\log_2(9/5)/3\). Pour \(d=0\) et
\(c=\log_2(15/8)/3\), les trois écarts sont égaux, car
\((3/2)/(4/5)=15/8\) et \(3\cdot 5\cdot 8=2\cdot 4\cdot 15\). La
comparaison \(9>5\) du §2 reste la preuve de B38. Le point \(1\) reste
hors de l'énoncé. Aucune correction de cette incompatibilité. La
grille du script ne la remplace pas.

B39 étend l'obstruction à toute fonction réelle du couple. Les trois
pas du §2 ne forment pas un circuit de couples : cette phrase du §1
reste vraie. Le segment d'orbite \(9\to 7\to 11\to 17\) en forme un.
Les couples sont \((1,2)\), \((3,1)\), \((2,1)\) et \((1,2)\). Toute
fonction réelle \(g\) de \((v_2(n+1),v_2(3n+1))\) prend la même valeur
aux deux extrémités. La hausse de \(\log_2(n+1)\) est
\(\log_2(18/10)=\log_2(9/5)>0\), et \(17>9\), donc \(\log_2 n+g\)
augmente aussi. L'un des trois pas augmente strictement chacune de
ces deux fonctions. Une décroissance large sur les trois pas est
impossible pour la même raison : la somme des trois écarts est
strictement positive.

La famille \(n=9+128s\), \(s\ge 0\), donne la même obstruction hors
de tout ensemble fini. Alors
\[
3n+1=4(7+96s),\qquad
3(7+96s)+1=2(11+144s),\qquad
3(11+144s)+1=2(17+216s).
\]
Les trois quotients \(7+96s\), \(11+144s\) et \(17+216s\) sont
impairs, donc les exposants de \(U\) sont \(2,1,1\), et
\(U^3(n)=17+216s\). Les couples, dans l'ordre, sont \((1,2)\),
\((3,1)\), \((2,1)\) et \((1,2)\) :
\(n+1=2(5+64s)\), \(U(n)+1=8(1+12s)\),
\(U^2(n)+1=4\cdot 3(1+12s)\) et \(U^3(n)+1=2\cdot 9(1+12s)\),
avec \(1+12s\) impair, et \(3U^3(n)+1=4(13+162s)\) avec
\(13+162s\) impair. Ainsi \(g\) s'annule entre les extrémités.
L'identité \(16(U^3(n)+1)=27n+45\) se lit sur les coefficients :
\(16\cdot 18=288=27\cdot 9+45\) et \(16\cdot 216=3456=27\cdot 128\).
L'écart \(16(U^3(n)+1)-27(n+1)\) vaut \(18\). Donc
\[
\frac{U^3(n)+1}{n+1}=\frac{27n+45}{16(n+1)}>\frac{27}{16}.
\]
La hausse de \(\log_2(n+1)+g\) dépasse \(\log_2(27/16)\), et l'un
des trois pas augmente de plus de \(\log_2(27/16)/3\). Comme
\(U^3(n)-n=8+88s>0\), la même annulation augmente \(\log_2 n+g\).
Le §9 montre qu'un même pas porte cette borne pour les deux
hauteurs. Les départs \(9+128s\) sont impairs et supérieurs à \(1\),
et il y en a une infinité. Retirer un ensemble fini de départs en
laisse. La progression \(9+64s\) ne convient pas pour tout \(s\).
Sa troisième image est \(17+108s\), et le couple terminal est
\((1,2)\) exactement lorsque \(s\) est pair. Pour \(s=1\), \(n=73\)
et \(U^3(73)=125\), ce couple est \((1,3)\). Les termes pairs sont
la famille \(9+128s\) déjà retenue.

B39 est cette obstruction. Le résultat le plus proche est B17, qui
ferme la seule valuation \(v_2(n+1)\), puis B38, qui ferme le cas
linéaire des deux valuations. L'écart est la fonction réelle
arbitraire du couple. Le théorème 3.1 de Chang, déjà lu, corrige
\(n\bmod 2^k\) pour un \(k\) fixé, et le §4(2), déjà lu, ne contient
qu'une valuation. Ces pages ne sont pas rouvertes. Elles ne disent
pas B39. L'antériorité de cette phrase, au-delà de ces pages, reste
PRIOR ART UNVERIFIED : la recherche du cycle 031 n'épuisait pas la
littérature, et elle n'est pas refaite ici. Aucune nouveauté n'est
revendiquée. La signification est celle de B17. Aucune trajectoire
n'est exclue, et ce n'est pas une preuve de Syracuse. PROUVÉ, par
les identités ci-dessus. Le contrôle \(0\le s\le 255\) ne remplace
pas ces identités.

X82 retire la phrase du §1 sur \(\mathbb Q_3\). Soit
\[
P_t=\prod_{\substack{0\le j<t\\ n_j\text{ impair}}}
\frac{3n_j+1}{3n_j},
\]
le produit vide valant \(1\), de sorte que \(nP_t=n-\Phi_t\). Pour
tout entier \(n_j\), \(3n_j+1\equiv 1\pmod 3\), donc
\(v_3(3n_j+1)=0\) et
\(v_3((3n_j+1)/(3n_j))=-1-v_3(n_j)\le -1\). Ainsi
\(v_3(P_t)=-O(t)-\sum v_3(n_j)\le -O(t)\), la somme portant sur les
indices \(0\le j<t\) tels que \(n_j\) est impair. Le §9 montre que,
pour \(n\neq 0\) et \(O(t)\ge 1\), cette somme vaut \(v_3(n)\), donc
\(v_3(P_t)=-O(t)-v_3(n)\) et \(v_3(nP_t)=-O(t)\). Toute orbite
entière non nulle a une infinité de pas impairs, donc
\(|P_t|_3\to\infty\). C'est \(P_t^{-1}\) qui tend vers \(0\) dans
\(\mathbb Q_3\). Le témoin le plus court est \(n=1\) : l'orbite
alterne \(1,2\), chaque facteur impair vaut \(4/3\), et
\(P_{2s}=(4/3)^s\), de valuation \(-s\). La congruence
\(3n+1\equiv 1\pmod 3\) rend le numérateur unité. Elle rend la
valuation du facteur négative.

Avec le facteur initial, B36 donne \(nP_t=2^t n_t/3^{O(t)}\).
L'image d'un impair par \(T\) est \((3n+1)/2\). Ce numérateur n'est
pas divisible par \(3\), donc l'image est une unité de
\(\mathbb Z_3\). Les deux branches conservent cette propriété :
diviser par \(2\) ne change pas la valuation, et un pas impair
partant d'une unité a encore un numérateur congru à \(1\) modulo
\(3\). Pour \(n>0\), écrivons \(n=2^v m\) avec \(m\) impair. Alors
\(v_3(m)=v_3(n)\), et \(m\) est le premier état impair du produit.
Tout état ultérieur descend de \(T(m)\), donc a une valuation nulle.
Dès que \(O(t)\ge 1\), la somme des valuations des états impairs du
produit vaut \(v_3(n)\), l'état \(n_t\) est une unité, et
\(v_3(nP_t)=-O(t)\). Le facteur initial non nul ne ramène pas \(P_t\)
vers \(0\).

L'énoncé réel de B37 est inchangé. Si une orbite positive est non
bornée, ce produit réel tend vers une limite finie strictement
supérieure à \(1\), tandis que \(|P_t|_3\) tend vers l'infini. Cette
comparaison ne décide pas si une telle orbite existe, et elle
n'exclut aucune trajectoire. Bell–Lagarias, équation
(1.1), est cité par la revue et n'est pas ouvert. Le rectangle
\(1\le n\le 128\), \(1\le t\le 64\), compte \(8065\) états après un
premier pas impair. Il ne remplace pas la congruence.

Le script donne \(14\) lignes `PASS`. Le cycle 032 n'est pas ouvert.

## 8. Prochaine question, inchangée

Axe **C**, cycle 032, non entamé. La question reste celle du §4 :
lire seulement l'énoncé de Matthews et Watts, *Acta Arith.* 43
(1984). Si, pour la carte du dépôt, il ne donne que l'incompatibilité
déjà écrite en B6, classer ALREADY KNOWN et ne pas le redémontrer.
Si le PDF n'est pas obtenu, écrire PRIOR ART UNVERIFIED et ne pas
deviner. Ne pas rouvrir l'entrée 123 du fichier déjà empreinté.
Ne pas ajouter un coefficient de valuation, ni une fonction du
couple déjà fermée par B39. Ne pas rouvrir B17, B18, B19, Chang,
H16, le §6, `math/0309224` pour la même phrase, le PDF de 1999,
Terras, Tao, Korec, Everett, Steiner, Chamberland, Garcia–Tal, ni
la série réelle de B37. Ne pas lire X82 comme une contrainte.
Ne pas ouvrir le cycle 032 avant la relecture indépendante du
correctif de la revue `6163618686`.

## 9. Correctif de la revue `6163618686`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`d6cd705f334afadacf05a836a9422279a89211ed`, tête de la PR #27 au moment
de cette relecture. Elle confirme B38, X81, B39 et la correction X82.
Aucune de ces conclusions n'est retirée. Chang, théorème 3.1 et §4(2),
déjà lus, ne sont pas rouverts : ils ne fournissent pas de prémisse de
B39. L'antériorité de B39 au-delà de ces pages reste PRIOR ART
UNVERIFIED. Bell–Lagarias, équation (1.1), est cité et n'est pas
ouvert. Aucune trajectoire n'est exclue.

Les coefficients de \(5\Delta_7+\Delta_3+3\Delta_9\) sont \(5\), \(1\)
et \(3\). Leur somme est \(9\). Si les trois écarts étaient
strictement inférieurs à \(\log_2(9/5)/3\), la combinaison serait
strictement inférieure à \(9\cdot\log_2(9/5)/3=3\log_2(9/5)\). Le §7
disait que ces coefficients « valent \(9\) ». Cette lecture en ferait
trois coefficients égaux à \(9\), et le facteur \(3\) de la comparaison
ne suivrait plus. La phrase dit maintenant que leur somme est \(9\).
L'égalité des trois écarts, pour \(d=0\) et \(c=\log_2(15/8)/3\), est
inchangée : elle réalise exactement \(\log_2(9/5)/3\). La comparaison
\(9>5\) reste la preuve de B38.

Sur \(n=9+128s\), notons \(a=7+96s\), \(b=11+144s\) et \(c=17+216s\).
Le premier rapport non décalé est le plus petit des deux hauteurs :
\(4a-3n=1\), donc \(a/n>3/4\), et
\((a+1)n-a(n+1)=n-a=2+32s>0\), donc \((a+1)/(n+1)>a/n\). Aux deux pas
suivants, le rapport décalé vaut \(3/2\) :
\(2(b+1)=3(a+1)\) et \(2(c+1)=3(b+1)\). Les rapports non décalés sont
strictement plus grands : \(2b-3a=1\) et \(2c-3b=1\). Le produit des
trois minima est \((9/4)\,a/n\). Comme \(144a-108n=36\),
\[
\frac{9}{4}\cdot\frac{a}{n}
=\frac{27}{16}\left(1+\frac{36}{108n}\right)
>\frac{27}{16}.
\]
Les corrections \(g\) se télescopent, car les extrémités ont le même
couple. La somme des trois minima corrigés dépasse donc
\(\log_2(27/16)\). Un même pas augmente les deux hauteurs, avec le
même \(g\), de plus de \(\log_2(27/16)/3\). Les trois départs du
segment tendent vers l'infini avec \(s\), donc tout ensemble fini
d'exceptions est évité. Le contrôle \(0\le s\le 1023\) ne remplace pas
ces identités.

Pour \(n=9+64s\), les trois images sont \(7+48s\), \(11+72s\) et
\(17+108s\). Alors \(U^3(n)+1=18+108s=2\cdot 9(1+6s)\) avec \(1+6s\)
impair, donc \(v_2(U^3(n)+1)=1\). Et \(3U^3(n)+1=4(13+81s)\). L'entier
\(13+81s\) est impair exactement lorsque \(s\) est pair, donc le couple
terminal est \((1,2)\) exactement dans ce cas. Pour \(s\) impair, la
valuation de \(3U^3(n)+1\) est au moins \(3\). Le témoin \(s=1\) donne
\(73\mapsto 125\) et le couple \((1,3)\). Sur \(0\le s\le 255\), les
\(128\) échecs sont exactement les \(s\) impairs. Les \(s\) pairs sont
la famille \(9+128s\).

Dans le produit \(P_t\), l'indice peut être pair. Pour \(n=3\)
et \(t=1\), le seul indice est \(j=0\), l'état \(n_0=3\) est impair, et
\(P_1=10/9\) a la valuation \(-2=-1-v_3(3)\). À \(n=0\), aucun pas
n'est impair, \(P_t=1\) et \(nP_t=0\).

Pour \(n\neq 0\), écrivons \(n=2^v m\) avec \(m\) impair. Diviser par
\(2\) conserve \(v_3\), donc \(v_3(m)=v_3(n)\). Dès que \(O(t)\ge 1\),
\(m\) figure dans le produit. L'image d'un impair par \(T\) a un
numérateur congru à \(1\) modulo \(3\), et les deux branches conservent
la valuation nulle. La somme des \(v_3(n_j)\) sur les états impairs
\(j<t\) vaut donc \(v_3(n)\). Il suit
\(v_3(P_t)=-O(t)-v_3(n)\) et \(v_3(nP_t)=-O(t)\). Le cas \(n>0\) du §7
est cette égalité. Elle vaut aussi pour \(n<0\).

Une queue exclusivement paire, partant d'un entier non nul, exigerait
que cet entier soit divisible par toute puissance de \(2\). Or
\(T(n)=0\) seulement pour \(n=0\) : si \(n\) est pair, \(n/2=0\) force
\(n=0\) ; si \(n\) est impair, \(3n+1=0\) n'a pas de solution entière.
L'orbite d'un entier non nul ne rencontre donc pas \(0\), et elle a
une infinité de pas impairs. Ainsi \(|P_t|_3\to\infty\), et
\(P_t^{-1}\to 0\) dans \(\mathbb Q_3\). L'hypothèse séparée
\(O(t)\to\infty\) est automatique sur ces orbites. L'énoncé réel de
B37 est inchangé : une limite réelle finie, strictement supérieure à
\(1\), reste conditionnée à une orbite positive non bornée et à la
sommabilité de B28. Cette valuation n'exclut aucune trajectoire.

Le rectangle \(|n|\le 128\), \(1\le t\le 64\), compte \(8065\) états
après un premier pas impair de chaque côté du signe. Il ne remplace
pas la congruence. Le script donne \(14\) lignes `PASS`. Le cycle 032
n'est pas ouvert.

## 10. Correctif de la revue `6163681321`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`98c595e0bce4f7b9ffd07992e3e74e0ddd223601`, tête de la PR #27 au moment
de cette relecture. Elle confirme B38, X81, B39 et X82, y compris la
hausse des deux hauteurs sur un même pas et les départs négatifs de
X82. Aucune de ces conclusions n'est retirée. Chang, théorème 3.1 et
§4(2), déjà lus, ne sont pas rouverts. L'antériorité de B39 au-delà
de ces pages reste PRIOR ART UNVERIFIED. Bell–Lagarias, équation
(1.1), est cité et n'est pas ouvert. Aucune trajectoire n'est exclue.

Le message du certificat disait « \(8065\) départs » de chaque signe.
Ce compte n'est pas un nombre de départs. La fenêtre parcourt
\(n\in[-128,-1]\cup[1,128]\), soit \(128\) départs de chaque signe, et
les temps \(1\le t\le 64\). Le compteur augmente lorsque le préfixe
de longueur \(t\) a déjà contenu un pas impair. Pour \(|n|\le 128\),
ce préfixe pair a la longueur \(v_2(|n|)\le 7\). La somme de ces
longueurs est
\[
\sum_{k\ge 1}\lfloor 128/2^k\rfloor=64+32+16+8+4+2+1=127.
\]
Chaque signe a donc \(128\times 64-127=8065\) couples \((n,t)\)
admissibles. Le départ nul est hors de ce rectangle : son produit est
vide. Le §9 distinguait déjà ces états des départs. La comparaison
numérique ne remplace pas la congruence.

B38, X81, B39 et X82 sont inchangés. Le script donne \(14\) lignes
`PASS`. Le cycle 032 n'est pas ouvert.

## 11. Prochaine question, inchangée

Axe **C**, cycle 032, non entamé. Lire seulement l'énoncé de Matthews
et Watts, *Acta Arith.* 43 (1984). Si, pour la carte du dépôt, il ne
donne que l'incompatibilité déjà écrite en B6, classer ALREADY KNOWN
et ne pas le redémontrer. Si le PDF n'est pas obtenu, écrire PRIOR
ART UNVERIFIED et ne pas deviner. Ne pas rouvrir l'entrée 123 du
fichier déjà empreinté. Ne pas ajouter un coefficient de valuation,
ni une fonction du couple déjà fermée par B39. Ne pas lire X82 comme
une contrainte. Ne pas rouvrir B17, B18, B19, Chang, H16, le §6,
`math/0309224` pour la même phrase, le PDF de 1999, Terras, Tao,
Korec, Everett, Steiner, Chamberland, Garcia–Tal, ni la série réelle
de B37. Ne pas ouvrir le cycle 032 avant la relecture indépendante
du correctif de quantificateur de la revue `6163715494`.

## 12. Correctif de la revue `6163715494`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`a2fce8c7fd78c180536c9eb4a251aeccd7bec500`, tête de la PR #27 au moment
de cette relecture. Elle confirme le total. Pour un départ non nul,
soit \(k=v_2(|n|)\). Les \(k\) premières transitions divisent par
\(2\), et la transition d'indice \(k\) part d'un état impair. Comme
\(O(t)\) compte les transitions d'indices \(0,\ldots,t-1\),
\(O(t)\ge 1\) équivaut à \(t\ge k+1\). Sur \(1\le t\le 64\), ce départ
contribue \(64-k\) couples. En sommant les valuations,
\[
\sum_{m=1}^{128}v_2(m)=\sum_{k\ge 1}\lfloor 128/2^k\rfloor=127,
\]
donc chaque signe a \(128\times 64-127=8065\) couples admissibles.
Un départ impair en compte \(64\). Pour \(n=\pm 128\), \(k=7\), et
les temps vont de \(t=8\) à \(t=64\), soit \(57\) couples. Les deux
signes ont le même décompte, car les divisions par \(2\) précèdent
le premier état impair.

Le §10 écrivait déjà ce total. Le registre, lui, disait \(8065\)
couples pour chacun des \(128\) départs. Pour un départ fixé, le
nombre est compris entre \(57\) et \(64\), donc il ne vaut pas
\(8065\). La phrase du registre devient : au total par signe, sur
\(128\) départs par signe.

B38, X81, B39 et X82 sont inchangés. Chang, théorème 3.1 et §4(2),
déjà lus, ne sont pas rouverts. Bell–Lagarias, équation (1.1), est
cité et n'est pas ouvert. Aucune trajectoire n'est exclue. Le script
donne \(14\) lignes `PASS`. Le cycle 032 n'est pas ouvert.
