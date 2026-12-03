# Cycle 028 — L'annonce (14) est H16 sur les entiers positifs

Date : 3 décembre 2026. Axe **B**.
Branche : `research/memory`. Script : [`../checks/cycle028_h16_gate.py`](../checks/cycle028_h16_gate.py).

**Verdict.** La revue `6162790612` confirme B33, le résidu \(-5\) et
le temps fini \(q+1\). X75 reste la réfutation de la borne uniforme,
y compris parmi les temps finis. La finitude de \(t\) pour tout impair
\(n>1\) équivaut à l'atteinte de \(1\) (B34) et n'est pas démontrée.
La revue `6162901975` confirme B34. La comparaison \(T(3)=5\neq 4\) ne
teste pas la suite \(2^t-1\) (X76). Le théorème 1 de López–Stoll,
équation (14), lu sur le HTML v1, annonce
\(\liminf h/\ell=\ln 2/\ln 3\) pour toute trajectoire divergente de
\(Q_{\mathrm{odd}}\). Sur une orbite positive non bornée, cette
égalité est H16 (B35). La revue `6162974590` confirme cette
équivalence, X76, Dubickas et B34. (15) et (16) définissent
\(\Phi(v)\) par les résidus. La phrase qui suit (15) n'est pas
adoptée : l'inférence générale est fausse (X77) et ne réfute pas le
théorème 1. H16 reste une conséquence annoncée, à preuve non
vérifiée. Aucune preuve n'est tentée. Aucune orbite divergente n'est
exclue.

## 0. Revue traitée

La revue `6162790612` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `d7f70ca49b852685706d00c1a2cb803ce0279c9a`, tête de la PR #27
au moment de cette relecture. Elle confirme le pas
\(\varphi(x)=(9x+5)/8\), la baisse de valuation exactement égale à \(3\),
la classe \(n\equiv -5\pmod{2^{3q+1}}\) et le temps \(t(n)=q+1\) sur la
progression \(3^{2q+1}u\equiv 7\pmod{2^{q+2}}\). Le témoin \(27\) reste
dans le cylindre \(q=1\) sans satisfaire la congruence supplémentaire,
et \(t(27)=15\). Ces énoncés sont ceux du cycle 027 §7. Aucune
correction de B33 ni de X75.

Elle cite à nouveau le théorème 1.2 de Terras pour le mot \((110)^q 1\).
Ce théorème n'est pas rouvert. Le module reste celui de la valuation
\(v_2(n+5)\ge 3q+1\). Elle cite le §1.2 de Simons–de Weger pour la
décomposition en montée et descente. L'extrait déjà enregistré dit que
ce paragraphe ne considère pas les suites non bornées. Ce PDF n'est pas
rouvert, et il n'est pas une prémisse de B34.

La phrase « REFUTED — X75 » reprend la réfutation déjà écrite : pour
chaque \(q\ge 1\), la progression a le temps fini \(q+1\), donc aucun
plafond uniforme ne subsiste parmi les temps finis. Elle ne change pas
X75.

Ce cycle commence le 3 décembre 2026. Le cycle 023, commit `da8b0ba`,
est du même jour à 00:12:39 UTC. Les cycles 024 à 027 sont les quatre
suivants. Celui-ci est le sixième de la fenêtre.

## 1. Porte d'antériorité

**Candidat.** Pour toute orbite positive non bornée \((n_t)\) de \(T\),
\[
\liminf_{t\to\infty}\frac{\log_2(n_t+1)}{t}=0.
\]
C'est H16. B6 donne déjà le sens \(\ge 0\). B29 identifie l'égalité à
\(\limsup E(t)/t=\beta/\delta\) et à
\(\liminf N^*(k)/k=(\log_2 3)^{-1}\).

**Obstacle.** (2.31) est l'inégalité. Un majorant de comptage, une
densité nulle et la glose « cannot diverge too slowly » ont déjà été
séparés de l'égalité. Le risque est de prendre l'une de ces phrases
pour H16, ou de chercher une preuve alors que la phrase exacte n'a pas
été cherchée dans tout l'extrait.

**Intérêt.** L'égalité contraindrait la croissance de toute orbite
positive divergente. Son absence dans les extraits empêche de la
classer comme déjà connue.

**Résultat le plus proche.** (2.31), lue : 
\(\liminf N^*(k)/k\ge(\log_2 3)^{-1}\). La glose qui suit (2.32) ne
nomme pas le rapport. Le texte de Chamberland 2003, phrases nettes,
donne \(\ln 2/\ln 3\le\liminf\kappa_n/n\) pour un point divergent de
\(Q_{\mathrm{odd}}\). Monks–Yazinski, théorème 2.7(b), donne la même
inégalité pour une orbite rationnelle divergente. López–Stoll
annoncent l'égalité de cette densité avec \(\ln 2/\ln 3\) ; l'énoncé
général reste non vérifié, et le dernier pas du §6 n'est pas accepté.

**Écart.** Aucune phrase extraite n'écrit le symbole
\(\liminf\log_2(n_t+1)/t=0\). L'annonce de López–Stoll est une densité
de parité. La revue `6162901975` montre que cette séparation de
formulation est insuffisante : le §7 identifie (14) à H16 sur les
orbites positives non bornées. La preuve du §6 n'est pas adoptée. Le
chapitre de Chamberland 2010, pp. 57–78, n'est toujours pas obtenu. La
bibliographie annotée arXiv `math/0309224` n'est lue que pour
l'entrée 53.

**Classification.** Conséquence annoncée, preuve non vérifiée.
Confiance haute pour l'équivalence B35 et pour le refus du pas
(15)–(16). Confiance moyenne pour l'absence d'une autre preuve
publiée : une recherche incomplète n'est pas une preuve de nouveauté.

**Décision.** NO-GO pour une preuve de H16. Les cycles 024 à 027 ont
lu des énoncés connus ou un corollaire élémentaire, sans exclure
d'orbite divergente. Cette direction de lecture s'arrête. Le seul acte
de ce cycle est la comparaison des extraits à la phrase exacte.

## 2. Inventaire

Les contrôles retrouvent dans `prior_art.md` les phrases suivantes, sans
rouvrir les PDF.

- Le §2.7 et le nœud Organics donnent (2.31) avec \(\ge\). Le fichier
  dit que ces équations n'énoncent pas l'égalité, et que la glose ne
  nomme pas \(\log_2(n_t+1)/t\).
- Les phrases nettes du PDF de 2003 ne contiennent pas l'égalité. La
  glose « cannot diverge too slowly » suit un majorant du nombre
  d'entiers de temps d'arrêt infini. Pour \(Q_{\mathrm{odd}}\),
  l'extrait donne l'inégalité sur \(\kappa_n\).
- Monks–Yazinski, théorème 2.7(b), est l'inégalité
  \(\liminf\kappa_n/n\ge\ln 2/\ln 3\).
- López–Stoll annoncent l'égalité de cette densité. Le §7 lit (14) :
  le liminf vaut \(\ln 2/\ln 3\). L'énoncé général reste non vérifié.
- Dubickas, théorème 5, est lu au §7. Pour la carte raccourcie, si la
  suite positive tend vers l'infini, la complexité des facteurs du mot
  de parités satisfait \(P(X,n)>1{,}70951129\,n\) pour tout \(n\) assez
  grand. La constante imprimée est une troncature inférieure de
  \(1/\log_2(3/2)\). Ce n'est pas l'égalité de H16.
- Garcia–Tal, corollaire 1, est la densité de Banach nulle de chaque
  orbite. Le PDF n'écrit pas le rapport logarithmique. B28 sépare déjà
  la somme des réciproques de la limite de \(E(t)/t\).
- Tao, théorème 1.3, est une densité logarithmique. Il ne dit pas que
  toute orbite divergente a l'égalité.
- Le §1.2 de Simons–de Weger ne considère pas les suites non bornées.
- Le corps de Chamberland 2010 n'est pas obtenu.

\((\log_2 3)^{-1}=\ln 2/\ln 3\). Les inégalités copiées sont le sens
déjà contenu dans B6, via B29. Elles ne sont pas le sens manquant.

## 3. Un compte logarithmique n'est pas l'égalité

La suite \(a_t=2^t-1\), \(t\ge 1\), vérifie \(\log_2(a_t+1)/t=1\). Pour
tout entier \(x\ge 1\), les termes \(\le x\) sont
\(t=1,\ldots,\lfloor\log_2(x+1)\rfloor\). Le compte est exactement
\(\lfloor\log_2(x+1)\rfloor\), donc logarithmique, et aussi
\(O(\sqrt x)\). On a \(a_2=3\) et \(a_3=7\). Comme \(T(3)=5\neq 7\),
cette suite n'est pas une orbite. La comparaison à \(4\) ne teste pas
ce successeur (X76). C'est le témoin de X64 pour cette suite. Il sépare
un majorant de comptage, du type de (2.32) ou de la glose de 2003, de
l'égalité sur une orbite. Il ne réfute pas H16.

## 4. Équivalence (B34)

La revue propose de remplacer « reste ouverte » par l'identification
avec Syracuse. Cette identification est prouvée ici. Elle ne prouve
ni la finitude de \(t\), ni l'atteinte de \(1\).

La carte est celle du dépôt : \(T(2m)=m\) et \(T(2m+1)=3m+2\). Pour un
impair \(x\), \(k=v_2(x+1)\), \(h=(x+1)/2^k\) et
\(S(x)=(3^k h-1)/2^{v_2(3^k h-1)}\).

Posons \(y_0=x\) et \(y_{i+1}=(3y_i+1)/2\). Alors
\(y_i+1=3^i(x+1)/2^i\) pour \(0\le i\le k\). Le quotient est entier :
c'est vrai au rang \(0\), et le pas multiplie par \(3/2\). Pour
\(i<k\), la puissance de \(2\) qui reste est au moins \(1\) et le
cofacteur \(3^i h\) est impair, donc \(y_i\) est impair. Au rang \(k\),
\(y_k=3^k h-1\) est pair et \(y_k>x\), car
\((y_k+1)/(x+1)=(3/2)^k>1\). Pour \(1\le i\le k\), le même quotient
donne \(y_i>x\). La descente part de \(y_k\) et divise par \(2\)
jusqu'au premier impair. Elle est strictement décroissante, et son
dernier terme est \(S(x)\).

Ainsi, si le départ \(x\) d'un circuit vérifie \(x\ge n\) et si un
terme ultérieur de ce circuit est \(<n\), ce terme est dans la
descente, et \(S(x)<n\).

Partons de l'impair \(n\). Tant que l'extrémité d'un circuit reste
\(\ge n\), tous les termes de ce circuit sont \(\ge n\), et le départ
suivant aussi. Le premier terme \(<n\), s'il existe, tombe donc dans
une descente dont le départ est \(\ge n\). L'extrémité impaire de ce
circuit est \(<n\). Réciproquement, une telle extrémité est un itéré
de \(T\). Pour tout impair \(n\ge 1\), un itéré de \(T\) est strictement
inférieur à \(n\) si et seulement si \(t(n)<\infty\).

Pour \(n=1\), \(S(1)=1\) et l'orbite est \(1,2,1\). Aucun terme n'est
\(<1\), donc \(t(1)=\infty\).

Les deux phrases suivantes sont équivalentes.

1. Tout impair \(n>1\) satisfait \(t(n)<\infty\).
2. Tout entier positif atteint \(1\) sous \(T\).

Si la première est vraie, on procède par induction forte sur les
impairs. Le point \(1\) est atteint. Pour un impair \(m>1\), le lemme
donne un impair \(s=S^{t(m)}(m)\) avec \(1\le s<m\). L'orbite de \(s\)
atteint \(1\), donc celle de \(m\) aussi. Un entier pair atteint un
impair après un nombre fini de divisions par \(2\).

Si la seconde est vraie et si \(n>1\) est impair, le terme \(1\) est un
itéré strictement inférieur à \(n\). Le lemme donne \(t(n)<\infty\).

Le premier \(1\) est bien une extrémité de circuit : \(T(x)=1\) n'a pas
de solution impaire entière, et \(T(2)=1\). Cette lecture n'est pas
nécessaire à l'équivalence. Elle ne cite pas le §1.2.

B34 est cette équivalence. Elle est un corollaire direct des
définitions de \(T\) et de \(S\). Elle n'exclut aucune orbite. La
finitude universelle de \(t\) n'est pas un lemme plus faible que
Syracuse : c'est la même question. DIRECT COROLLARY. Ne pas tenter de
la démontrer comme étape intermédiaire.

Le contrôle jusqu'à \(4000\) vérifie l'identité de montée, le signe de
la montée et la conclusion du lemme. Il ne prouve pas B34. Les temps
\(t(11)=2\), \(t(123)=3\), \(t(75)=2\) et \(t(27)=15\) restent ceux du
cycle 027. Pour \(q=1\), \(u=5\) donne \(n=75\).

## 5. Statut

H16 reste ouverte. Sur les orbites positives non bornées, elle est
l'égalité annoncée par (14), et la preuve de cette annonce n'est pas
vérifiée (B35). B29, B6 et X64 sont inchangés dans leur énoncé. B33 est
inchangé dans son énoncé de non-bornitude. B34 est confirmé par la
revue `6162901975`. Les cycles 024 à 027 ne sont pas réécrits.

Le script, avant la revue `6162974590`, donnait 11 lignes `PASS`.
Le compte actuel est au §8.

## 6. Prochaine question

Axe **B**, cycle 029, non entamée. Le PDF de Lagarias, arXiv
`math/0309224`, empreinte
`99fd33f3fd78f24da07df625f32cdfb0edefd7c33b663fef20ff565cfd077c71`,
74 pages, est lu pour l'entrée 53 seulement. Lire seulement les
annotations de ce fichier qui parlent d'une trajectoire divergente ou
de \(\log_2(n_t+1)/t\). Si l'une d'elles énonce l'égalité pour toute
orbite positive divergente, classer H16 ALREADY KNOWN. Sinon,
enregistrer que ce fichier ne l'énonce pas. H16 reste la conséquence
annoncée de (14), à preuve non vérifiée, que le fichier le dise ou
non. Si le fichier obtenu n'a pas cette empreinte, le consigner et ne
pas deviner. Ne pas tenter de preuve. Ne pas adopter le §6 de
López–Stoll. Ne pas rouvrir le fac-similé du Monthly, Chamberland,
Tao, Korec, Everett, Steiner, Terras, ni le cylindre du cycle 027. Ne
pas ouvrir le cycle 029 avant la relecture indépendante du §8.

## 7. Revue `6162901975`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`d7f1111a221c9a6f0467433bac76882c6b4acf52`, tête de la PR #27 au moment
de cette relecture. Elle confirme B34. Pour un circuit issu d'un impair
\(x\), la montée reste \(\ge x\) et la descente est strictement
décroissante jusqu'à \(S(x)\), donc le minimum du circuit est le
minimum de ses deux extrémités. La restriction \(n>1\) reste
nécessaire : \(S(1)=1\) et \(t(1)=\infty\). Aucune correction de
l'énoncé. Le contrôle ancien ne vérifiait que la divisibilité de
\(3^i(n+1)\) par \(2^i\). Il compare maintenant l'état parcouru :
\(2^i(y_i+1)=3^i(x+1)\) à chaque rang de la montée.

### Successeur (X76)

Le §3 comparait \(T(3)=5\) à \(4\). Pour \(a_t=2^t-1\), on a \(a_2=3\)
et \(a_3=7\). La valeur \(4\) n'est pas le terme suivant, donc cette
inégalité ne montre pas que la suite quitte l'orbite de \(T\). Le bon
témoin est \(T(3)=5\neq 7\). Pour tout entier \(x\ge 1\), le nombre de
termes \(\le x\) est \(\lfloor\log_2(x+1)\rfloor\), et le rapport
étudié vaut \(1\). Ce compte réfute l'inférence qui lirait un majorant
de comptage comme l'égalité, pour une suite quelconque. Il ne réfute
pas H16, qui demande une orbite de \(T\). X64 séparait déjà \(7\) et
\(4\) pour les deux suites ; la phrase fausse était locale à ce cycle.

### Dubickas, théorème 5

Le PDF Cambridge, DOI `10.1017/S0017089508004655`, SHA-256
`69d2adbc28a61873bfc95b15d57916329ac243da492ae166a454ddc63acb03bf`,
10 pages, n'est pas redistribué. Le théorème 5 est lu, pas redémontré.
La carte est \(U(x)=x/2\) si \(x\) est pair et \((3x+1)/2\) si \(x\) est
impair, donc \(T\). Si \(x_n\to\infty\), et si \(X_n=x_n\bmod 2\), alors
la complexité des facteurs \(P(X,n)\) du mot \(X\) vérifie
\(P(X,n)>1{,}70951129\,n\) pour tout \(n\) assez grand. La preuve
compare cette borne à \(\log 2/\log(3/2)\). La constante imprimée est
strictement inférieure à \(1/\log_2(3/2)\), d'environ \(1{,}35\cdot
10^{-9}\). Le corollaire 4 porte la même forme de borne sur l'autre
carte \(x\mapsto\lceil 3x/2\rceil\), elle aussi pour les grands \(n\).
Ce théorème ne nomme pas \(\log_2(n_t+1)/t\).

### Équivalence (B35)

Dans López–Stoll, arXiv:2101.12747v1, le HTML
`https://arxiv.org/html/2101.12747v1` est lu pour le théorème 1, les
affichages (14), (15) et (16), et la dernière phrase du §6. Le PDF de
la même version, SHA-256
`e4c5bccec262d8fdb001d7970dee56c347c03d789796c165e79a18dc2d584b9a`,
51 pages, n'est pas redistribué ; sa couche texte n'a pas été extraite
au-delà de la page 18. Le théorème 1 dit : si \(\zeta\in Q_{\mathrm{odd}}\)
a une orbite infinie, alors
\(\liminf_{\ell\to\infty}h/\ell=\ln 2/\ln 3\), où \(h\) est le nombre
de chiffres \(1\) parmi les \(\ell\) premiers chiffres du vecteur de
parité. Le HTML écrit ce liminf avec un trait sous le symbole. La
carte du texte est celle du dépôt.

Sur une orbite positive, les \(\ell\) premiers chiffres sont les
parités de \(n_0,\ldots,n_{\ell-1}\). Leur nombre de uns est \(O(\ell)\),
le nombre de pas impairs du cycle 022 §3. Donc
\(\liminf h/\ell=\liminf O(t)/t=\liminf N^*(k)/k\). B29 dit que cette
limite inférieure vaut \((\log_2 3)^{-1}=\ln 2/\ln 3\) si et seulement
si \(\liminf\log_2(n_t+1)/t=0\). L'identité écrite par la revue est
celle de ce paragraphe :
\(\log_2(n_t+1)=\log_2(n_0+1)+\beta t-\delta E(t)+R(t)\). Elle n'est
pas refaite. Sur le domaine des orbites positives non bornées,
l'égalité (14) est donc H16, et réciproquement. Hors de ce domaine,
(14) parle aussi des rationnels de dénominateur impair : B35 ne
l'étend pas.

La preuve du §6 n'est pas adoptée. Le premier texte de ce paragraphe
disait que la convergence des mêmes termes ne justifie pas
l'identification des résidus modulo \(2^\ell\) à la somme 2-adique.
La revue `6162974590` corrige ce point au §8 : ces résidus définissent
\(\Phi(v)\). Le pas non justifié est la phrase qui suit (15). Pour
\(n\ge 1\), \(2^n/(1+2^n)\) dépasse \(1/2\) dans \(\mathbb R\), et sa
valuation 2-adique vaut \(n\), car \(1+2^n\) est impair. Ce témoin
sépare les deux limites. Il ne porte pas sur les résidus d'un mot.
H16 n'est pas prouvée.

Le contrôle des chaînes de `prior_art.md` vérifie la rédaction du
fichier. Il ne voit pas qu'une densité de parité déjà extraite est
H16. B35 est cette identification. Elle est un corollaire de B29.
DIRECT COROLLARY. Aucune orbite divergente n'est exclue.

Le script donnait alors 11 lignes `PASS`. Le cycle 029 n'est pas ouvert.

## 8. Revue `6162974590`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`bf17b3e6db65436f2db266632183279b7bc99159`, tête de la PR #27 au moment
de cette relecture. Elle confirme B35 sur le domaine des entiers
positifs non bornés. Le \(h\) de (14) compte les uns aux indices
\(0,\ldots,\ell-1\), donc \(h=O(\ell)\). La définition lue au cycle 022
est \(N^*(k)=O(k+1)\), qui compte aussi l'indice \(k\). L'écart
\(N^*(k)-O(k)\) vaut donc \(0\) ou \(1\), et
\[
\frac{N^*(k)}{k}=\frac{O(k+1)}{k+1}\cdot\frac{k+1}{k}.
\]
Les deux limites inférieures coïncident. L'identité du cycle 022 §3
s'écrit aussi, pour chaque pas,
\[
\frac{n_{j+1}+1}{n_j+1}=\frac32
\]
si \(n_j\) est impair, et
\[
\frac{n_{j+1}+1}{n_j+1}=\frac12\Bigl(1+\frac1{n_j+1}\Bigr)
\]
si \(n_j\) est pair. Le produit donne
\[
\frac{\log_2(n_t+1)}{t}
=\log_2(3)\frac{O(t)}{t}-1
+\frac{\log_2(n_0+1)+\sum_{j<t,\ n_j\text{ pair}}\log_2(1+1/(n_j+1))}{t}.
\]
Sur une orbite entière positive non bornée, aucun état ne se répète,
sinon la suite serait périodique et bornée. Elle tend donc vers
\(+\infty\). Le terme logarithmique tend vers \(0\), et sa moyenne
aussi. Ainsi \(\liminf\log_2(n_t+1)/t=0\) si et seulement si
\(\liminf O(t)/t=\ln 2/\ln 3\). C'est B35, restreinte à ce domaine.
(14) parle aussi des rationnels de dénominateur impair : l'équivalence
ne les couvre pas. Aucune correction de B35.

X76 est confirmé : \(a_2=3\), \(a_3=7\) et \(T(3)=5\neq 7\). Le
théorème 5 de Dubickas, déjà lu, borne la complexité des facteurs
pour tout \(n\) assez grand. Cette hypothèse vaut sur le domaine de
B35, et la conclusion n'est pas H16. B34 est confirmé : le minimum
d'un circuit est le minimum de ses deux extrémités. Aucune correction
de ces énoncés.

### Le pas (15)–(16)

Le HTML v1, déjà ouvert au §7, est relu pour (15), (16), la phrase
qui suit (15) et le dernier paragraphe du §6. Le PDF n'est pas
rouvert. La série est
\(\Phi(v)=-\sum_{i\ge 0}2^{d_i}/3^{i+1}\), avec \(0\le d_0<d_1<\cdots\).
Pour un préfixe de longueur \(\ell\), les termes retenus sont ceux
dont l'indice \(d_i\) est \(<\ell\). Chaque terme ultérieur a
\(d_i\ge\ell\), et \(3^{i+1}\) est impair, donc sa valuation 2-adique
vaut au moins \(\ell\). La queue est divisible par \(2^\ell\) dans
\(\mathbb Z_2\). Les sommes partielles sont des rationnels de
dénominateur une puissance de \(3\), donc leurs résidus modulo
\(2^\ell\) sont définis. Ils sont exactement les chiffres de
\(\Phi(v)\). Les affichages (15) et (16) énoncent cette égalité. Elle
est justifiée, que la série réelle converge ou non. Le préfixe
\(100101\) du HTML donne \(-65/27\), et \(-65/27\equiv 45\pmod{64}\).

La phrase qui suit (15) dit que, si la limite réelle est irrationnelle,
alors cette limite inverse est un entier 2-adique apériodique, parce
qu'un irrationnel n'admet pas de développement 2-adique ultimement
périodique. Le dernier paragraphe du §6 reprend ce pas : lorsque le
liminf dépasse \(\ln 2/\ln 3\), la limite réelle existe et n'est pas
dans \(Q_{\mathrm{odd}}\), puis « (15) et (16) entraînent que le
\(\Phi\) 2-adique est apériodique ». La congruence modulo \(2^\ell\)
identifie \(\Phi(v)\) aux résidus. Elle n'identifie pas ces résidus au
développement 2-adique de la limite réelle. Le témoin
\(2^n/(1+2^n)\) séparait déjà les deux limites. Il ne montrait pas que
les résidus échouent à définir \(\Phi(v)\).

### Inférence générale (X77)

Pour \(j\ge 2\), poser
\[
b_j=\Bigl(\frac23\Bigr)^j\Bigl(2-\Bigl\lfloor\Bigl(\frac32\Bigr)^j\sqrt 2\Bigr\rfloor\Bigr).
\]
L'entier \(\alpha_j\) de cette partie entière est le quotient de la
racine carrée entière de \(2\cdot 3^{2j}\) par \(2^j\). Alors
\(b_j=2^j(2-\alpha_j)/3^j\). Le dénominateur réduit est une puissance
de \(3\), donc impair, et la valuation 2-adique est au moins \(j\).
La suite tend vers \(0\) dans \(\mathbb Q_2\). L'entier \(0\) est
périodique. L'encadrement de la partie entière donne
\[
2\Bigl(\frac23\Bigr)^j\le b_j+\sqrt 2<3\Bigl(\frac23\Bigr)^j.
\]
Le bord supérieur au rang \(j+1\) égale le bord inférieur au rang
\(j\), car \(3(2/3)^{j+1}=2(2/3)^j\). L'écart positif décroît donc
strictement et tend vers \(0\), d'où \(b_j\to-\sqrt 2\) dans
\(\mathbb R\). Ce nombre est irrationnel : si \(\sqrt 2=p/q\) en
termes premiers entre eux, alors \(p^2=2q^2\). Le carré d'un impair
est impair, donc \(p=2r\), puis \(2r^2=q^2\), donc \(q\) est pair. Pour \(j=2\), \(\alpha_2=3\) et
\(b_2=-4/9\), de valuation \(2\).

Cette suite réfute l'inférence générale qui lirait, dans la seule
convergence des mêmes termes, le caractère apériodique de la limite
2-adique à partir de l'irrationalité réelle. Elle n'est pas une suite
de sommes partielles d'un mot de parité. Elle ne réfute pas le
théorème 1, ni H16. Le §6 n'est pas adopté. Aucune preuve de H16
n'est tentée.

Le contrôle des chaînes de `prior_art.md` vérifie la rédaction. Il
exige maintenant la divisibilité par \(2^\ell\) et le témoin X77.
B35 reste le corollaire de B29. DIRECT COROLLARY. Aucune orbite
divergente n'est exclue.

Le script donne 14 lignes `PASS`. Le cycle 029 n'est pas ouvert.
