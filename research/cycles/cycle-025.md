# Cycle 025 — Le théorème 2 d'Everett est une densité

Date : 3 décembre 2026. Axe **A**.
Branche : `research/memory`. Script : [`../checks/cycle025_everett_density.py`](../checks/cycle025_everett_density.py).

**Verdict.** La revue `6161925008` confirme le correctif de formulation
du cycle 024. Aucune correction. Everett, *Adv. Math.* 25 (1977),
42–45, annonce à la page 42 qu'un itéré de presque tout entier retombe
strictement sous lui. Le théorème 2, lu sur le rapport LA-6449-MS du
même texte, dit que la densité \(A(M)/M\) tend vers \(1\). C'est un
théorème de densité déjà du type de B20 et de B23. ALREADY KNOWN.
NO-GO pour le redémontrer. L'énoncé du théorème 2 est la densité.
La revue `6162138787` retire le refus d'une borne logarithmique sur
un ensemble de densité \(1\) : B31, au §7, est la première descente
\(\sigma(m)\le\lceil\log_2 m\rceil\) hors d'un ensemble
\(O(M/\log M)\). Les témoins \(3\) et \(7\) ont un temps plus long.
Cette borne n'est pas l'atteinte de \(1\). La revue `6162233244`
confirme B31. Le critère \(10^X<2^N 3^X\) laisse \(T^N(m)\ge m\)
possible (X71). Sur l'ensemble couvert, \(5\) atteint \(1\) au rang
\(4\) (X72). Aucune trajectoire n'est exclue. H16 n'est pas rouverte.

## 0. Revue traitée et fenêtre

La revue `6161925008` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `c31fbf846538f19ac3dc287b4ca2b79ff7d42bd9`, tête de la PR #27
au moment de cette relecture. Elle confirme le sens `later > value`,
le cycle \(-5\), le témoin \((1,2,2,\ldots)\), la suite injective
\(100+2t\) puis \(2j^2+1\), l'écart \(4j+2\), le compte au plus
\(\sqrt x\), et \(T(102)=51\neq 104\). Elle confirme aussi que
l'indice \(1\) n'est pas le rang \(31\). H16 reste ouverte. B29 est
inchangé. X68 est inchangé. Aucune correction du cycle 024. Ce cycle
n'est pas réécrit pour cette confirmation.

Le compte exact des minima \(2j^2+1\le x\), pour \(x\ge 1\), est
\(\lfloor\sqrt{(x-1)/2}\rfloor\). Il est au plus \(\sqrt x\), ce que
le §7 disait déjà. Le sens du code n'est pas changé.

Ce cycle commence le 3 décembre 2026. Le cycle 023, commit `da8b0ba`,
est du même jour à 00:12:39 UTC. Le cycle 024 est le second. Celui-ci
est le troisième. Les correctifs ne sont pas des cycles. La fenêtre
de douze cycles ne bloque pas celui-ci. La relecture attendue au
cycle 024 est celle qui vient d'être traitée.

## 1. Porte d'antériorité

**Candidat.** L'énoncé de temps d'arrêt presque sûr d'Everett,
*Adv. Math.* 25 (1977), 42–45. S'il dit seulement que presque tout
entier positif a un itéré strictement plus petit, le classer comme
théorème de densité et ne pas le redémontrer. S'il donne
\(\sigma(n)=O(\log n)\) sur un ensemble de densité \(1\), ou une
contrainte sur toute trajectoire divergente, copier les hypothèses.

**Obstacle.** Un théorème de densité n'exclut pas une orbite. Le
cycle 017 attribuait déjà cette densité à Everett et à Terras, sans
avoir lu Everett. Le marquage restait [S].

**Intérêt.** Si l'énoncé ne porte que sur une densité, la piste des
temps d'arrêt presque sûrs s'arrête, comme celles de Tao et de Korec.
S'il exclut une trajectoire, c'est une contrainte que ces deux
théorèmes ne donnent pas.

**Résultat le plus proche.** B23 : pour \(c>\log_4 3\), l'ensemble des
\(y\) qui ont un itéré \(<y^c\) a la densité naturelle \(1\). Korec
attribue à Everett et à Terras le cas d'un itéré \(<y\). B20 est la
densité logarithmique de Tao. X40 donne, pour \(U\), la descente en
un pas de tout \(n>1\) congru à \(1\pmod 4\).

**Écart.** Le texte primaire d'Everett n'avait pas été lu. Le cas
\(c=1\) de Korec n'est pas une citation de son théorème 2.

**Classification.** ALREADY KNOWN pour l'énoncé lu au §3. Confiance
élevée sur le rapport et sur la page 42 du journal. Les pages 43–45
du journal ne sont pas obtenues séparément : le rapport en est le
manuscrit, et son ouverture coïncide avec cette page. PRIOR ART
UNVERIFIED seulement pour une variante qui serait propre à ces pages
non vues. Rien, dans les pages lues, n'indique une telle variante.

**Décision.** NO-GO pour redémontrer le théorème 2. NO-GO pour une
descente en \(O(\log n)\) valable pour tout \(m>1\), et pour rouvrir
Terras au-delà du théorème 1.2. Le refus d'enregistrer la première
descente sur un ensemble de densité \(1\) est retiré au §7.

## 2. Ce qui a été obtenu

Le PDF du journal, DOI `10.1016/0001-8708(77)90087-1`, n'a pas été
obtenu : ScienceDirect répond 403. La page imprimée 42 a été lue sur
une image du même article, 917 sur 1353 pixels, SHA-256
`60db31f2f3d70702f3fa274c1e8867a70685df81bf82296e9dbd877ecb5202ed`,
58 203 octets, non redistribuée. L'en-tête est « Advances in
Mathematics 25, 42–45 (1977) ». Le titre, l'auteur et l'équation (1)
sont ceux du rapport. La phrase lue est : presque tout entier \(m\) a
un itéré \(f^k(m)<m\). L'orbite imprimée de \(7\) est
\(7,11,17,26,13,20,10,5,8,4,2,1,2,1,2,\ldots\), avec \(f^{11}(7)=1\).
Les pages 43 à 45 de cette image ne sont pas obtenues.

Le rapport du même titre est obtenu : LA-6449-MS, juillet 1976,
DOI `10.2172/7357908`, URL
`https://www.osti.gov/servlets/purl/7357908`. PDF 1.6, 8 pages,
377 546 octets, SHA-256
`78a1a7c0689884739a29be658c37987be62496d6c4b314ffb0274dff46523ad0`,
producteur ABBYY, non redistribué. L'ouverture, l'équation (1) et
l'orbite de \(7\) sont celles de la page 42. Le théorème 2 est lu sur
ce rapport. La couche texte écrit `<` là où le glyphe de la définition
de \(A(M)\) est \(\le\). Le glyphe a été lu. La couche texte n'est pas
la source de ce signe.

## 3. L'énoncé

La fonction (1) est
\[
f(m)=\begin{cases}m/2 & \text{si }m\text{ est pair},\\ (3m+1)/2 & \text{si }m\text{ est impair.}\end{cases}
\]
C'est la carte raccourcie \(T\) du dépôt. Le titre
\(f(2n)=n\), \(f(2n+1)=3n+2\) est la même fonction.

La section III définit \(A(M)\) comme le nombre d'entiers positifs
\(m\le M\) qui ont un itéré \(f^k(m)<m\). L'objet annoncé est
\(A(M)/M\to 1\). Le théorème 2, lu, dit : pour la fonction \(f\)
définie en (1), presque tout entier \(m\) a un itéré
\(m_k=f^k(m)<m\), au sens où la densité \(A(M)/M\) de ces entiers tend
vers \(1\).

La démonstration n'est pas adoptée. Elle n'est pas recopiée. La
référence à Uspensky, page 209, n'est pas ouverte. Les constantes de
l'inégalité de probabilité ne sont pas vérifiées. Le théorème 1, qui
est le codage des parités, n'est pas rouvert : le théorème 1.2 de
Terras, déjà lu, est l'équivalence utilisée dans le dépôt.

## 4. Portée

Le théorème 2 ne dit pas que tout entier positif a un itéré plus
petit. Pour \(m=1\), l'orbite est \(1,2,1,2,\ldots\) : aucun terme
n'est strictement inférieur à \(1\). Donc \(A(1)=0\). Pour \(M=2\),
seul \(2\) est compté, et \(A(2)=1\).

Il ne dit pas que l'itéré plus petit est \(1\). Le cycle
\(-5\to-7\to-10\to-5\) a \(-7<-5\), et il ne contient pas \(1\) (X69).
Le prédicat est un temps d'arrêt fini, pas l'atteinte de \(1\).

Son énoncé est la densité, pas la borne \(\sigma(n)=O(\log n)\).
L'argument dyadique de la section III obtient la limite aux puissances
de \(2\) par une première descente au plus tard au rang \(N\). Cette
borne n'est pas le théorème 2. Elle avait été lue et laissée de côté.
Le §7 l'adopte comme première descente sur un ensemble de densité
\(1\). Le seuil qui y figure,
\((1/2)^{N-X}(5/3)^X<1\), équivaut à \(10^X<2^N 3^X\), donc à
\(X/N<\log 2/\log(10/3)\). Cette équivalence n'est pas la densité.
Le critère laisse \(T^N(m)\ge m\) possible. Pour \(m=2\), \(N=2\) et
\(X=1\), on a \(10<12\), et l'orbite est \(2,1,2\) (X71).

Il ne contraint aucune trajectoire. Une orbite positive non bornée a
déjà une infinité de minima stricts de queues (cycle 024 §6). Ces
minima sont des entiers de temps d'arrêt infini. Le théorème 2 dit
que l'ensemble de tous ces entiers a la densité \(0\). Une orbite en
a déjà la densité nulle, par B28. La conjonction n'exclut pas
l'orbite. Un temps d'arrêt fini en un point n'empêche pas ce point de
figurer sur une orbite qui tend vers \(+\infty\), dès qu'un terme
ultérieur redescend sous lui puis que la suite repart plus haut.

Le partage suivant est élémentaire, et c'est le transport de X40 de
\(U\) vers deux pas de \(T\). Si \(n\ge 2\) est pair, \(T(n)=n/2<n\).
Si \(n=4k+1\) et \(k\ge 1\), alors \(T^2(n)=3k+1<n\). Le point \(1\)
reste l'exception. L'ensemble de temps d'arrêt infini est donc contenu
dans \(\{1\}\cup\{n\equiv 3\pmod 4\}\). Ce n'est pas le théorème 2.
La classe \(3\pmod 4\) n'est pas toute exceptionnelle : \(T^4(3)=2<3\).
Comme une classe de raison \(m\) a la densité \(1/m\), elle ne peut
pas être contenue dans un ensemble de densité \(0\). Cette phrase est
le même corollaire que B23. X34 reste : un ensemble de densité nulle
peut couper chaque classe infiniment souvent. Le théorème ne dit pas
que la classe entière a un temps d'arrêt fini.

## 5. Statut

B30 est la lecture du théorème 2. PROVED VIA PUBLISHED THEOREM. La
preuve publiée n'est pas reproduite. La classification de nouveauté
est ALREADY KNOWN. Aucune trajectoire divergente n'est exclue.
L'atteinte de \(1\) n'est pas prouvée. H16, B29, X68 et le domaine de
(2.32) restent inchangés. Terras n'est pas rouvert.

Le script donne 18 lignes `PASS`. Il ne lit pas les PDF.

## 6. Question suivante

La piste qui lirait le théorème 2 comme une exclusion de trajectoire
s'arrête. Tao, Korec et Everett restent des théorèmes de densité.
B31 précise la première descente déjà présente dans l'argument. Elle
reste de densité. Terras n'est pas rouvert au-delà du théorème 1.2,
et le théorème 2 n'est pas redémontré.

Prochaine question, axe **A**, non entamée. Steiner (1977) est encore
non obtenu. Lire seulement l'énoncé du théorème qui porte sur les
cycles de Syracuse. S'il exclut seulement un cycle, le classer comme
contrainte sur les cycles, ALREADY KNOWN pour cette portée, NO-GO, et
ne pas le redémontrer. S'il exclut une trajectoire non bornée, copier
les hypothèses. Si le PDF n'est pas obtenu, le consigner et ne pas
deviner. Ne pas rouvrir \(P(2)\), les conjectures 4.11–4.14,
Simons–de Weger, Eliahou, la densité d'Everett, Terras, Tao, Korec,
H16, ni le §2.7.

Ne pas ouvrir ce cycle avant la relecture indépendante du §7.

## 7. Revue `6162138787`

La revue `6162138787` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `aaab978ce547802d0b6b6cf5db4dfce00d90c05c`, tête de la PR #27
au moment de cette relecture. Elle confirme B30. Pour \(T(2n)=n\),
\(T(2n+1)=3n+2\) et
\(\sigma(m)=\inf\{j\ge 1:T^j(m)<m\}\), l'ensemble des entiers positifs
de temps d'arrêt fini a la densité naturelle \(1\). L'énoncé imprimé
ne donne aucune borne en fonction de \(m\). Les valeurs concordent :
\(\sigma(1)=\infty\), \(\sigma(m)=1\) si \(m\) est pair et positif,
\(\sigma(4a+1)=2\) pour \(a\ge 1\), et \(\sigma(3)=4\).

Elle réfute le NO-GO là où il excluait une borne logarithmique sur un
ensemble de densité \(1\). La section III du rapport LA-6449-MS,
relue sur le même PDF
`78a1a7c0689884739a29be658c37987be62496d6c4b314ffb0274dff46523ad0`,
majore déjà par Tchebychev la proportion des \(m\le 2^N\) dont la
première descente n'a pas eu lieu au plus tard au rang \(N\). Le
cycle avait lu cette descente et ne l'avait pas adoptée. Le PDF du journal reste non obtenu. L'URL tierce
citée par la revue n'est pas utilisée. Uspensky, p. 209, n'est pas
ouverte.

**B31 — Première descente logarithmique presque sûre** (PROVED,
corollaire direct de l'argument d'Everett et du même type que A4).
Soit \(M\ge 2\) et \(K=\lceil\log_2 M\rceil\). Le nombre d'entiers
\(m\) avec \(1\le m\le M\) et \(\sigma(m)>\lceil\log_2 m\rceil\) est
au plus
\[
1+49\sum_{k=1}^{K}\frac{2^k}{k}.
\]
Cette somme est \(O(2^K/K)\), donc le nombre d'exceptions est
\(O(M/\log M)\). L'ensemble où \(\sigma(m)\le\lceil\log_2 m\rceil\) a
la densité naturelle \(1\).

La borne compte la première descente. Elle est fausse pour tout
\(m>1\) : \(\sigma(3)=4>2=\lceil\log_2 3\rceil\) et
\(\sigma(7)=7>3=\lceil\log_2 7\rceil\) (X70). Le témoin \(7\) sépare
les deux temps, \(T^7(7)=5\) et \(T^{11}(7)=1\), et il est hors de
l'ensemble couvert. Sur cet ensemble, le même plafond laisse le temps
d'atteinte de \(1\) plus long : \(\sigma(5)=2\le 3=\lceil\log_2 5\rceil\),
et le premier \(1\) est au rang \(4\) (X72). L'orbite est
\(5,8,4,2,1\).
L'assertion « pour tout entier positif, un temps d'arrêt fini
implique qu'un itéré vaut \(1\) » équivaut à la conjecture de
Syracuse : tout pair \(2n\) vérifie \(T(2n)=n\), donc le temps
d'arrêt vaut \(1\), et l'assertion entraîne que \(n\) atteint \(1\).
La réciproque est la même conjecture, puisque \(T^2(1)=1\). Cette
équivalence n'est pas une preuve. Le cycle \(-5\to-7\to-10\) a un
itéré plus petit et ne contient pas \(1\) ; il est hors du domaine du
théorème 2.

Aucune trajectoire n'est exclue. Un ensemble \(O(M/\log M)\) a la
densité nulle, et une orbite en a déjà une par B28. A4, sur `main`,
borne par Hoeffding la proportion de non-descente au temps \(k\). B31
n'améliore pas cette piste : la constante \(49\) majore seulement la
constante de Tchebychev du rapport. La classification est ALREADY
KNOWN. H16, B29, B30 et X69 restent inchangés.

### Preuve

La fonction (1) est \(T\). Pour un mot de parité fixé de longueur
\(k\) et de poids \(X\), la composée est affine :
\(T^k(m)=(3^X m+C)/2^k\), où \(C\) ne dépend que du mot. Deux entiers
qui ont le même mot ont donc une différence d'images
\(3^X(m-m')/2^k\). Cette différence est entière, et \(3^X\) est
impair, donc \(2^k\) divise \(m-m'\). Sur \(1\le m\le 2^k\), les
résidus modulo \(2^k\) sont tous présents une fois. Les \(2^k\) mots
le sont aussi.

Si \(m>1\) et \(10^X<2^k 3^X\), alors \(\sigma(m)\le k\). En effet,
si aucune descente n'a eu lieu avant ou au rang \(k\), alors
\(T^j(m)\ge m>1\) pour \(1\le j\le k\), donc aucun de ces termes n'est
\(1\), et chaque terme impair du bloc est au moins \(3\). Un pas
impair sur un tel terme multiplie par au plus \(5/3\), avec égalité
en \(3\) : \((3n+1)/2\le(5/3)n\) équivaut à \(n\ge 3\). Un pas pair
multiplie par \(1/2\). D'où
\(T^k(m)\le m(5/3)^X(1/2)^{k-X}\). L'hypothèse est
\((5/3)^X(1/2)^{k-X}<1\), car elle se récrit \(10^X<2^k 3^X\). Donc
\(T^k(m)<m\). Cette comparaison vaut dans le cas sans descente
antérieure. Le critère lui-même laisse \(T^k(m)\ge m\) possible.
Pour \(m=2\), \(k=2\) et \(X=1\), \(10<12\), l'orbite est \(2,1,2\),
et \(\sigma(2)=1\) (X71).

Le rapport note \(L=\log 2/\log(10/3)\). Alors \(L>1/2\), car
\(4>10/3\). Et \(L>4/7\), car \(2^7\cdot 3^4=10368>10000=10^4\). Donc
\(L-1/2>1/14\), et
\[
\frac{1}{4(L-1/2)^2}<49.
\]
Le poids \(X\) est équiréparti sur les \(2^k\) mots. Sa moyenne est
\(k/2\). Le carré moyen d'une coordonnée centrée vaut \(1/4\), et le
produit de deux coordonnées centrées distinctes est nul : chaque
couple de bits occupe exactement un quart des mots. La variance de
la somme est donc la somme des \(k\) variances, soit \(k/4\).
Tchebychev donne, pour l'écart \(k/14\), au plus
\(2^k\cdot(k/4)/(k/14)^2=49\cdot 2^k/k\)
mots tels que \(X\ge(4/7)k\). L'ensemble \(X\ge Lk\) est contenu dans
celui-ci. Les \(m>1\) avec \(\sigma(m)>k\) sont dans cet ensemble.

Pour \(m\) dans la tranche \(2^{k-1}<m\le 2^k\),
\(\lceil\log_2 m\rceil=k\). Les exceptions de la tranche sont donc au
plus \(49\cdot 2^k/k\). Pour \(M\ge 2\), ces tranches jusqu'à \(K\)
couvrent \(2,\ldots,2^K\), et \(M\le 2^K\). En ajoutant \(m=1\), le
nombre d'exceptions jusqu'à \(M\) est au plus
\(1+49\sum_{k=1}^K 2^k/k\).

La somme se coupe à \(j\le K/2\) dans l'écriture
\(2^{K-j}/(K-j)=(2^K/K)\cdot(K/(K-j))\cdot 2^{-j}\). Pour ces \(j\),
\(K/(K-j)\le 2\), et la série géométrique vaut au plus \(2\). Cette
moitié est donc au plus \(4\cdot 2^K/K\). L'autre moitié a au plus
\(K/2\) termes, chacun au plus \(2^{K/2}\). D'où
\[
\sum_{k=1}^K\frac{2^k}{k}
\le\frac{4\cdot 2^K}{K}+\frac{K}{2}\cdot 2^{K/2}.
\]
Comme \(2^{K-1}<M\), on a \(2^K<2M\) et \(K\ge\log_2 M\). Le premier
terme est \(O(M/\log M)\). Le second est \(O(\sqrt M\log M)\). Le
nombre d'exceptions est \(O(M/\log M)\), et la densité vaut \(1\).

Le contrôle jusqu'à \(k=14\) retrouve \(32\,766\) couples, \(24\,067\)
départs \(m>1\) qui satisfont le critère strict, et \(12\,910\) à
\(k=14\). Tous ces départs ont une première descente au plus tard au
pas \(k\). Le contrôle enregistre un itéré strictement plus petit dans
ces \(k\) pas. Au rang \(2\), \(m=1\) satisfait \(10<12\) et ne
descend pas : le terme \(1\) de la borne est nécessaire. Pour \(m=2\)
et \(k=2\), le même critère tient et \(T^2(2)=2\). Le majorant \(49\)
tient sur \(1\le k\le 16\), et la somme écrite tient pour
\(1\le K\le 40\). Ces plages ne sont pas la preuve.

Le script donne 18 lignes `PASS`. Le cycle 026 n'est pas ouvert.

## 8. Revue `6162233244`

La revue `6162233244` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `22c848a022a32ee03569c976752c41df9fe69a15`, tête de la PR #27
au moment de cette relecture. Elle confirme B31, la constante \(49\),
le terme \(1\) pour \(m=1\), la somme dyadique et l'équivalence entre
l'assertion universelle et la conjecture de Syracuse. La preuve du §7
reste celle du cas sans descente antérieure. Le PDF du journal reste
non obtenu. L'URL tierce citée par la revue n'est pas utilisée.

Elle réfute deux lectures plus fortes. Les résumés des §§4 et 7
disaient une descente au pas \(N\). Le critère \(10^X<2^N 3^X\) laisse
\(T^N(m)\ge m\) possible. Pour \(m=2\), \(N=2\) et \(X=1\), \(10<12\)
et l'orbite est \(2,1,2\), donc \(T^2(2)=2\). La première descente est
au rang \(1\) (X71). Ces résumés disent maintenant une première
descente au plus tard au rang \(N\).

X70 reste la réfutation du plafond pour tout \(m>1\), par \(3\) et par
\(7\). Le témoin \(7\) sépare les deux temps et reste hors de
l'ensemble de B31, puisque \(\sigma(7)=7>3\). Sur cet ensemble, le
même plafond laisse l'atteinte de \(1\) plus tardive. Pour \(m=5\),
l'orbite est \(5,8,4,2,1\), donc \(\sigma(5)=2\le 3=\lceil\log_2 5\rceil\),
et le premier \(1\) est au rang \(4\) (X72).

La revue énonce aussi, sur le bloc complet, un majorant de Hoeffding
\(2^k e^{-k/98}\) à l'écart \(1/14\). Ce majorant n'est pas substitué
à la constante \(49\). A4 reste le texte de `main` sur les préfixes
fixés. B30, B31, H16, B29 et X69 sont inchangés dans leur énoncé.
Aucune trajectoire n'est exclue. Le cycle 026 n'est pas ouvert.
