# Cycle 026 — Steiner 1977 exclut un circuit qui boucle

Date : 3 décembre 2026. Axe **A**.
Branche : `research/memory`. Script : [`../checks/cycle026_steiner_scope.py`](../checks/cycle026_steiner_scope.py).

**Verdict.** La revue `6162283402` confirme B31, X71 et X72. Aucune
correction du cycle 025. Le scan de Steiner, *A theorem on the Syracuse
problem*, Congressus Numerantium 20 (1978), 553–559, est lu pour le but
du §II, le théorème 4 et la phrase finale. Ces phrases portent sur un
circuit qui revient au départ. Elles ne parlent pas d'une trajectoire
non bornée. ALREADY KNOWN pour cette portée. NO-GO pour redémontrer le
théorème 4. La carte imprimée fixe \(f(1)=1\), donc elle n'est pas la
carte \(T\) du dépôt (X73). La revue `6162397042` confirme
l'équation de fermeture d'exposant \(k\) et ce témoin. Elle propose
d'en tirer l'unicité de \((1,1,1)\) par le théorème 3(b) de
Simons–de Weger : ce renvoi direct n'est pas adopté (§8). La revue
`6162489706` le sépare de l'application du lemme 15 à la période
doublée (§9). L'affichage d'exposant \(\ell\) n'est pas cette
équation (X74).

## 0. Revue traitée et fenêtre

La revue `6162283402` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `9e0294bca52a3f3ebf33f254a06cb8509d9cc6a4`, tête de la PR #27
au moment de cette relecture. Elle confirme B31, la constante \(49\),
le terme pour \(m=1\), la somme par tranches, et la formulation « première
descente au plus tard au rang \(N\) ». Elle confirme X71 par l'orbite
\(2,1,2\) et \(10<12\). Elle confirme X72 par l'orbite \(5,8,4,2,1\).
Le cycle 025 n'est pas réécrit.

Elle propose deux précisions qui ne sont pas adoptées. La première
dirait que, sous le critère strict, les seuls couples \(m>1\) avec
\(T^N(m)\ge m\) sont \(m=2\) et \(N\) pair. La seconde dirait que, pour
\(m>1\), seules les puissances de \(2\) atteignent \(1\) en au plus
\(\lceil\log_2 m\rceil\) pas. B31 reste l'énoncé de densité déjà écrit.
Le majorant de Hoeffding n'est pas substitué à \(49\). L'atteinte
universelle de \(1\) reste l'équivalence avec Syracuse déjà enregistrée,
ouverte. Aucune trajectoire n'est exclue.

Ce cycle commence le 3 décembre 2026. Le cycle 023, commit `da8b0ba`,
est du même jour à 00:12:39 UTC. Les cycles 024 et 025 sont les deux
suivants. Celui-ci est le quatrième. La fenêtre de douze cycles ne le
bloque pas. La relecture attendue au cycle 025 est celle qui vient
d'être traitée.

## 1. Porte d'antériorité

**Candidat.** L'énoncé de Steiner (1977) qui porte sur les cycles de
Syracuse. S'il exclut seulement un cycle, ou seulement un circuit qui
revient au départ, le classer ALREADY KNOWN et ne pas le redémontrer.
S'il exclut une trajectoire non bornée, copier les hypothèses.

**Obstacle.** Une exclusion de cycle ne dit rien d'une orbite qui ne
revient pas. Le cycle 016 n'avait pas le PDF. Simons–de Weger, version
1.44, §1.4, attribue déjà à Steiner le seul \(1\)-cycle positif
\(\{1,2\}\), et le §1.2 ne considère pas les suites non bornées.

**Intérêt.** Si le texte primaire ne fait qu'exclure un circuit qui
boucle, la piste s'arrête, comme celles d'Eliahou et de Simons–de Weger.
S'il exclut une trajectoire non bornée, c'est une contrainte que ces
textes ne donnent pas.

**Résultat le plus proche.** Simons–de Weger, §§1.1–1.4, lus au cycle
016. Leur \(m\) est un nombre de minima d'une orbite périodique.

**Écart.** Le PDF primaire n'avait pas été lu. Une attribution
secondaire ne remplaçait pas l'énoncé imprimé.

**Classification.** ALREADY KNOWN pour la portée lue au §3. Confiance
élevée sur le but, le théorème 4 et la phrase finale, lus sur le scan.
Le lemme de Baker, la table des quotients et la preuve ne sont pas
relus comme une démonstration à adopter. PRIOR ART UNVERIFIED pour
toute phrase du corps qui n'est pas citée ici.

**Décision.** NO-GO pour redémontrer le théorème 4. NO-GO pour réparer
l'exposant affiché. NO-GO pour traiter la phrase finale comme un énoncé
sur la carte \(T\) du dépôt.

## 2. Ce qui a été obtenu

Le fichier `https://www.di.ens.fr/~stern/data/St77.pdf` reste un autre
document, comme au cycle 016. Le scan lu est un prêt entre bibliothèques.
PDF 1.6, 7 pages, 1 887 676 octets, SHA-256
`3e7a0474984d33700a63f96e15b3d09866da935d4f0645768cccf8ea0ee4eec7`,
titre de métadonnées « Fernleihe », producteur PDF::API2, non
redistribué. Le pied de la première page porte « Proc. Seventh Manitoba
Conference on Numerical Math. and Computing, 1977, pp. 553–559 ». Les
pages imprimées 554, 555, 557, 558 et 559 ont été vues. La couche texte
ne contient que des annotations. Le corps est une copie dactylographiée.
Des notes oranges, d'une autre main, ne font pas partie de l'article et
ne corrigent pas l'énoncé adopté.

L'introduction décrit le procédé : partant d'un impair \(n\), poser
\(m=3n+1\), puis diviser par la plus haute puissance de \(2\) contenue
dans \(m\). Elle dit que le problème reste ouvert. Le §II définit une
fonction \(f\) à trois cas, dont le cas \(f(1)=1\). Une note orange dit
que le cas impair devrait être \((3n+1)/2\). Le glyphe discuté n'est pas
adopté au-delà de ce qui suit. Les théorèmes 1 et 2 sont attribués à
Davison et ne sont pas repris.

## 3. L'énoncé lu

Un circuit est l'application \(T\) qui envoie un impair positif \(n\) sur
l'impair \(n^*\) obtenu après la montée de longueur \(k=v_2(n+1)\) et la
descente qui suit. Le but imprimé est : montrer qu'aucun circuit sous
\(f\) ne peut être un cycle.

Le théorème 3, cité de Davison, p. 158, dit qu'il existe \(n\) avec
\(T(n)=n\) si et seulement s'il existe des entiers positifs \(k,\ell,h\)
satisfaisant l'équation (2). Dans l'affichage de (2), l'exposant du
\(3\) est \(\ell\). La note orange dit qu'il devrait être \(k\). La preuve
écrit, elle,
\[
(2^{k+\ell}-3^k)h=2^\ell-1,
\]
puis pose, en sens inverse, \(n=2^k h-1\) et \(m=3^k h-1\). Cette
différence d'exposant est enregistrée. Elle n'est pas réparée. Au point
\(k=\ell=h=1\), les deux exposants coïncident, \(n=1\) et \(m=2\).
Cette coïncidence n'identifie pas les deux formules (X74, §8).

Le théorème 4 dit : la seule solution de l'équation (2) en entiers
positifs est \(k=\ell=h=1\).

L'inégalité (3), plus loin, est
\[
0<2^{k+\ell}-3^k\le 2^\ell-1.
\]
Elle utilise l'exposant \(k\). Au point \((1,1,1)\), le membre de droite
est une égalité : \(4-3=1\).

La phrase finale, page imprimée 557, dit : le plus grand quotient
partiel de la table est \(2436\), donc (3) n'a pas de solution en
entiers positifs autre que \((1,1,1)\), et il en est de même de (2).
Ainsi, aucun circuit sous \(f\) n'est un cycle. La table elle-même, le
lemme de Baker et le calcul jusqu'à \(10^{199}\) ne sont pas adoptés.
Le nombre \(2436\) n'est cité que comme partie de cette phrase.

## 4. Portée

Ces phrases parlent d'un circuit qui revient au point de départ. Une
trajectoire non bornée n'est pas un cycle, et le texte lu ne la mentionne
pas. La classification est ALREADY KNOWN. La preuve n'est pas reproduite.
PROVED VIA PUBLISHED THEOREM pour cette lecture, pas pour une exclusion
nouvelle.

La carte du dépôt envoie \(1\) sur \(2\), puis \(2\) sur \(1\). La carte
imprimée fixe \(f(1)=1\). La phrase finale ne se transporte donc pas
telle quelle à \(T\) (X73). Le point \((1,1,1)\) donne bien \(n=1\) et
\(m=2\), mais ce transport n'est pas une nouvelle démonstration.

Le circuit de \(7\), calculé avec les formules de la preuve, vaut \(13\).
Il monte et ne boucle pas. Il ne réfute pas le théorème 4. Il montre
seulement que l'exclusion d'un cycle ne force pas la descente.

Simons–de Weger, déjà lus, disaient que le seul \(1\)-cycle positif est
\(\{1,2\}\). Le scan confirme que l'objet est un circuit qui boucle, et
il précise que la phrase finale est écrite pour \(f\), avec \(f(1)=1\).
Le §8 relit le §2.1 et les lemmes 15, 17 et 18(a). Le §9 rouvre le
§1.1, le §1.2, les corollaires 5 et 11 et la preuve du lemme 15, pour
la période doublée seulement. Les lemmes 7, 10, 12 et 14 ne sont pas
refaits.

## 5. Statut

B32 est cette lecture. Aucune trajectoire divergente n'est exclue.
H16, B29, B30, B31, X71 et X72 restent inchangés. \(P(2)\) et les
conjectures 4.11 à 4.14 ne sont pas rouverts. Le lemme de Baker n'est
pas une prémisse.

Le script donne 15 lignes `PASS`. Il ne lit pas le scan. Sept lignes
reprennent la première rédaction. La ligne \(T(1)=2\) y ajoute
\(S(1)=1\). Cinq lignes sont celles du §8, et deux celles du §9.
La recherche jusqu'à \(2048\) n'est pas une preuve d'unicité.

## 6. Mises à jour de la mémoire

- `proved.md` : B32, lecture seulement.
- `hypotheses.md` : H18, fermé pour la portée.
- `counterexamples.md` : X73, la phrase finale n'est pas un énoncé sur \(T\).
- `prior_art.md` : le scan, pour les seules phrases du §3.
- `abandoned.md` : ne pas redémontrer le théorème 4.
- `agenda.md` : question suivante, axe B.
- `reviews.md` : revue `6162283402`.

## 7. Prochaine question

Axe **B**, non entamée. Les cycles 023 à 026 séparent des théorèmes de
densité ou de cycle d'une trajectoire divergente. Cette série s'arrête.

Pour la carte circuit définie par les formules de la preuve, sans
redémontrer le théorème 4 : \(k=v_2(n+1)\), \(h=(n+1)/2^k\),
\(m=3^k h-1\) et \(S(n)=m/2^{v_2(m)}\), sur les impairs \(n>1\). Le temps
\[
t(n)=\min\{t\ge 1:S^t(n)<n\}
\]
est-il borné ? Chercher d'abord une famille fermée où \(t(n)\) est
arbitrairement grand. Si elle est déjà le glissement des \(n\equiv 3\pmod 4\),
ou une famille déjà dans B15 ou A3, classer la borne uniforme comme
corollaire ou comme réfutation élémentaire, et ne pas écrire de formule.
Ne pas rouvrir le théorème 4, le lemme de Baker, la table, \(P(2)\),
les densités, H16, ni le §2.7.

Ne pas ouvrir ce cycle avant la relecture indépendante du présent texte.

## 8. Revue `6162397042`

La revue `6162397042` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `4a849a7bc7b25ae6cc5dc23aa4bea58b542396a2`, tête de la PR #27
au moment de cette relecture. Elle confirme l'équation de fermeture
d'exposant \(k\), le témoin \(7\) et le fait que l'exclusion d'un cycle
ne force pas la descente. Le scan n'est pas dans la PR. La revue n'a
pas revu le glyphe, la phrase finale, le nombre \(2436\) ni le lemme
de Baker. Ces pièces restent celles du §3, non adoptées au-delà de la
lecture déjà écrite. Le PDF de l'*Acta Arithmetica* cité par la revue
n'est pas ouvert.

### Identité

Soit \(n\) un impair positif. Posons \(k=v_2(n+1)\ge 1\) et
\(h=(n+1)/2^k\), de sorte que \(h\) est impair et \(n=2^k h-1\). Pour
\(1\le j\le k\),
\[
T^j(n)+1=3^j 2^{k-j}h.
\]
Le terme \(T^j(n)\) est impair pour \(j<k\) et pair pour \(j=k\). En effet,
\(T(n)=(3n+1)/2=3\cdot 2^{k-1}h-1\). Si la formule vaut au rang \(j<k\),
alors \(T^j(n)=3^j 2^{k-j}h-1\). Ce terme est impair, donc le pas est
\((3T^j(n)+1)/2\), et
\[
3T^j(n)+1=3^{j+1}2^{k-j}h-2,
\]
donc \(T^{j+1}(n)=3^{j+1}2^{k-j-1}h-1\). La puissance de \(2\) qui reste
est au moins \(2^1\) tant que \(j+1<k\), et elle disparaît au rang \(k\).
Le premier terme pair est donc \(m=3^k h-1\). Comme \(3^k h\) est impair,
\(m\) est pair. Posons \(\ell=v_2(m)\ge 1\) et \(S(n)=m/2^\ell\). C'est
le premier impair qui suit.

\(S(n)=n\) équivaut à \(3^k h-1=2^\ell(2^k h-1)\), donc à
\[
(2^{k+\ell}-3^k)h=2^\ell-1.
\]
L'exposant est \(k\). Réciproquement, si \(k,\ell,h\) sont des entiers
positifs qui satisfont cette équation, le membre de droite vaut
\(2^\ell-1\ge 1\), donc \(\ell\ge 1\) et ce membre est impair. Le
coefficient \(2^{k+\ell}-3^k\) est pair moins impair, donc impair, et
\(h\) est impair. Alors \(n=2^k h-1\) est un impair positif,
\(v_2(n+1)=k\), et \(m=3^k h-1=2^\ell n\) a la valuation \(\ell\). Ainsi
\(S(n)=n\).

Si une telle solution existe, \(d=2^{k+\ell}-3^k\) vérifie
\(0<d\le 2^\ell-1\). L'inégalité (3) est donc nécessaire. Elle ne
fournit pas \(h\) à elle seule : il faut encore que \(d\) divise
\(2^\ell-1\). Pour \(1\le k,\ell\le 1024\), la seule paire qui entre
dans (3) est \((1,1)\), et \(d=1\) divise. Cette plage ne montre pas
d'écart numérique entre (3) et l'équation, et elle ne prouve pas
l'unicité.

Pour \(n=7\), \(k=3\), \(h=1\), \(m=26\), \(\ell=1\) et \(S(7)=13>7\).
L'orbite est \(7,11,17,26,13\). Ici \(m+1=27=3^k h\), tandis que
\(3^\ell h=3\). L'exposant de la montée est \(k\). Le point
\((1,1,1)\) donne \(S(1)=1\), qui code le cycle \(1\to 2\to 1\) de \(T\).
Sur les impairs de \(1\) à \(65535\), l'identité et l'équivalence avec
l'équation sont revérifiées. Ce n'est pas la preuve.

### Les deux exposants

Remplacer \(k\) par \(\ell\) dans (3) est faux (X74). Pour
\((k,\ell)=(2,3)\), \(0<2^5-3^3=5\le 7\), tandis que
\(2^5-3^2=23>7\). Pour \((3,5)\), \(0<2^8-3^5=13\le 31\), tandis que
\(2^8-3^3=229>31\). Ni \(5\) ni \(13\) ne divise le membre de droite,
donc aucune de ces paires ne résout l'équation d'exposant \(k\) ni
celle d'exposant \(\ell\). L'accord des deux puissances de \(3\) en
\((1,1,1)\) ne justifie pas la substitution.

Jusqu'à \(1024\), l'équation d'exposant \(\ell\) n'a elle aussi que la
solution \((1,1,1)\), et les seules paires de son inégalité sont
\((1,1)\), \((2,3)\) et \((3,5)\). Cette recherche ne prouve pas
l'unicité de l'équation affichée. Cette unicité ne se déduit pas de
l'équation de fermeture.

### Simons–de Weger, théorème 3(b)

La version 1.44, même PDF que le cycle 016, empreinte inchangée, emploie
la carte \(T\) du dépôt (§§1.1–1.2). Le §2.1 écrit
\(y_i=3^{k_i}a_i-1\), puis l'équation de chaîne
\(3^{k_i}a_i-1=2^{k_{i+1}+\ell_i}a_{i+1}-2^{\ell_i}\). Pour \(m=1\),
c'est l'équation d'exposant \(k\). Le texte dit que ce cas est le cœur
du résultat de Steiner, puis il prend \(m\ge 2\).

Le théorème 3(b) énonce qu'il n'y a pas de \(m\)-cycle non trivial pour
\(1\le m\le 75\). Le lemme 15 couvre \(2\le m\le 63\), le lemme 17
couvre \(2\le m\le 68\), et le lemme 18(a) couvre \(69\le m\le 75\).
La phrase de preuve qui renvoie (b) au lemme 18(a) ne couvre pas
\(m=1\). L'introduction et le §1.4 attribuent le cas \(m=1\) à Steiner.
Le théorème 3(b) n'établit donc pas, par lui-même, l'unicité de
\((1,1,1)\). Ce report de la revue n'est pas adopté. Les bornes pour
\(m\ge 2\) ne sont pas rouvertes. Le cycle 016 avait déjà enregistré
l'attribution du seul \(1\)-cycle positif \(\{1,2\}\).

### Statut

B32 reste la lecture du scan pour la phrase finale : aucun circuit sous
\(f\) n'est un cycle, avec \(f(1)=1\). Cette phrase n'est pas un énoncé
sur \(T\) (X73). L'identité ci-dessus est élémentaire et ne donne pas
l'unicité. Aucune trajectoire non bornée n'est exclue. H18 reste
fermé. H16, B29, B30 et B31 sont inchangés. Le cycle 027 n'est pas
ouvert.

À cette relecture, le script donne 13 lignes `PASS`. Le §9 en ajoute
deux.

## 9. Revue `6162489706`

La revue `6162489706` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `b295d428d39bae4c6b78d4b8256bf4645df550f6`, tête de la PR #27
au moment de cette relecture. Elle confirme l'identité
\(T^j(n)+1=3^j 2^{k-j}h\) pour \(0\le j\le k\), le premier terme pair
\(3^k h-1\), et la réciproque de
\((2^{k+\ell}-3^k)h=2^\ell-1\). Pour une paire fixée, (3) doit être
accompagnée du test de divisibilité. Le scan n'est pas revu. Le glyphe,
la table et le lemme de Baker restent non adoptés. Le PDF de l'*Acta
Arithmetica* n'est pas ouvert.

### Les deux paires

Les paires \((2,3)\) et \((3,5)\) séparent les inégalités, pas les
équations (X74). Avec l'exposant \(\ell\), \(0<2^5-3^3=5\le 7\) et
\(0<2^8-3^5=13\le 31\). Pour (3), \(23>7\) et \(229>31\). Le reste de
\(7\) par \(5\) est \(2\), et le reste de \(31\) par \(13\) est \(5\).
Les coefficients \(23\) et \(229\) dépassent le membre de droite, donc
ils ne divisent pas non plus. Aucune de ces paires ne donne un entier
\(h>0\). L'exposant de l'équation de fermeture est \(k\), parce que la
montée est \(T^j(n)+1=3^j 2^{k-j}h\). L'accord en \((1,1,1)\) ne
justifie pas la substitution.

### Période doublée

Le renvoi direct du cas \(m=1\) reste celui du §8. Le lemme 18(a)
couvre \(69\le m\le 75\), le lemme 17 couvre \(2\le m\le 68\), et la
phrase de preuve du théorème 3(b) invoque le lemme 18(a). Le §1.4 et
le §2.1 attribuent \(m=1\) à Steiner. Ce renvoi n'est pas adopté.

Le lemme 15 s'applique à une période doublée, sans le cas \(m=1\) de
l'énoncé 3(b). Soient \(k,\ell,h\ge 1\) une solution de l'équation
d'exposant \(k\). Le §8 donne un impair \(n=2^k h-1\), avec \(S(n)=n\).
La suite de \(T\) a la période \(p=k+\ell\) : \(k\) pas strictement
croissants, de l'impair \(n\) jusqu'au pair \(m=3^k h-1\), puis \(\ell\)
divisions par \(2\), strictement décroissantes, qui reviennent à \(n\).
Pour \(0\le j<k\),
\[
T^{j+1}(n)-T^j(n)=3^j 2^{k-j-1}h>0.
\]

On lit la même orbite sur un intervalle de longueur \(2p\). Les minima
locaux ont les indices \(0\) et \(p\), et la même valeur \(n\). Les
maxima ont les indices \(k\) et \(p+k\). C'est un \(2\)-cycle au sens
du §1.2 de la version 1.44, même empreinte que le cycle 016. Ce
paragraphe dit que prendre la période minimale n'est pas essentiel
pour les arguments, et il indice les minima. Les deux équations de
chaîne sont la même équation. On a \(K=2k\) et \(L=2\ell\). Le dernier
maximum est à l'indice \(2k+\ell\le 2p-1\), puisque \(\ell\ge 1\).

Le \(2\)-cycle trivial est le double de \(\{1,2\}\), soit \(1,2,1,2\).
C'est \((1,1,1)\). Toute autre solution positive a \(n\neq 1\). Comme
\(n\) est impair, \(n\ge 3\). Le §1.1 appelle non trivial un \(m\)-cycle
qui contient un entier naturel supérieur à \(2\).

Le lemme 15 énonce qu'il n'existe pas de \(m\)-cycle non trivial pour
\(2\le m\le 63\). La seule solution positive de l'équation d'exposant
\(k\) est donc \((1,1,1)\).

Cette conclusion ne relit pas le théorème 4. Elle ne décide pas
l'équation affichée, celle dont le \(3\) porte l'exposant \(\ell\).
Elle ne dit rien d'une trajectoire qui ne revient pas.

La preuve imprimée du lemme 15 compare
\(K<K_1(63)<4{,}8181\cdot 10^{15}\) au minorant
\(K>5{,}7509\cdot 10^{15}\) du corollaire 11. Pour \(2\le m\le 63\),
ce minorant est le plus faible de la liste : les lignes \(m\le 29\)
sont plus hautes. Il passe par le corollaire 5, qui utilise
\(x_{\min}\ge X_0=5\cdot 2^{60}\), borne citée au §1.3 d'après
Oliveira e Silva. Les lemmes 7, 10, 12 et 14 ne sont pas refaits.
Le parcours des entiers jusqu'à \(X_0\) n'est pas refait.

### Statut

B32 garde la phrase finale lue sur le scan et ajoute cette application.
X74 réserve le contre-exemple à l'inégalité. H18 reste fermé. H16,
B29, B30 et B31 sont inchangés. Aucune trajectoire non bornée n'est
exclue. Le cycle 027 n'est pas ouvert.

Le script donne 15 lignes `PASS`. La recherche jusqu'à \(2048\) retrouve
les mêmes paires et la seule solution \((1,1,1)\). Elle ne prouve pas
l'unicité : c'est le lemme 15 qui l'énonce pour l'exposant \(k\).
