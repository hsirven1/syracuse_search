# Cycle 028 — Les phrases déjà extraites n'énoncent pas H16

Date : 3 décembre 2026. Axe **B**.
Branche : `research/memory`. Script : [`../checks/cycle028_h16_gate.py`](../checks/cycle028_h16_gate.py).

**Verdict.** La revue `6162790612` confirme B33, le résidu \(-5\) et
le temps fini \(q+1\). X75 reste la réfutation de la borne uniforme,
y compris parmi les temps finis. La finitude de \(t\) pour tout impair
\(n>1\) équivaut à l'atteinte de \(1\) (B34) et n'est pas démontrée.
Aucune phrase déjà extraite dans `prior_art.md` n'énonce
\(\liminf\log_2(n_t+1)/t=0\) pour toute orbite positive divergente.
H16 reste PRIOR ART UNVERIFIED. Aucune preuve de cette égalité n'est
tentée. Aucune orbite divergente n'est exclue.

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

**Écart.** Aucune de ces phrases n'est
\(\liminf\log_2(n_t+1)/t=0\) pour toute orbite positive entière
divergente de \(T\). L'annonce de López–Stoll porte sur une densité de
parité, et sa preuve n'est pas adoptée. Le chapitre de Chamberland
2010, pp. 57–78, n'est toujours pas obtenu. La bibliographie annotée
arXiv `math/0309224` n'est lue que pour l'entrée 53.

**Classification.** PRIOR ART UNVERIFIED. Confiance haute pour le
constat sur les phrases extraites. Confiance moyenne pour l'absence
d'un théorème publié hors de ces phrases : une recherche incomplète
n'est pas une preuve de nouveauté.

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
- López–Stoll annoncent l'égalité de cette densité. Le fichier dit que
  l'énoncé général reste non vérifié.
- Dubickas, théorème 5, est copié comme
  \(p(L)>1{,}70951129\,L\) pour une trajectoire positive qui tend vers
  l'infini. Le PDF n'est pas rouvert. La constante copiée est
  \(1/\log_2(3/2)\), la pente déjà notée pour C1, pas l'égalité de H16.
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

La suite \(a_t=2^t-1\) vérifie \(\log_2(a_t+1)/t=1\). Pour \(x=2^k\),
les termes \(\le x\) sont exactement \(t=1,\ldots,k\). Le compte est
logarithmique, donc aussi \(O(\sqrt x)\). \(T(3)=5\neq 4\), donc cette
suite n'est pas une orbite. C'est le témoin de X64, revérifié. Il
sépare à nouveau un majorant de comptage, du type de (2.32) ou de la
glose de 2003, de l'égalité sur une orbite.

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

H16 reste INCONCLUSIVE et PRIOR ART UNVERIFIED hors des phrases
extraites. B29, B6 et X64 sont inchangés. B33 est inchangé dans son
énoncé de non-bornitude. La phrase résiduelle sur la finitude est
désormais B34. Les cycles 024 à 027 ne sont pas réécrits.

Le script donne 9 lignes `PASS`.

## 6. Prochaine question

Axe **B**, cycle 029, non entamée. Le PDF de Lagarias, arXiv
`math/0309224`, empreinte
`99fd33f3fd78f24da07df625f32cdfb0edefd7c33b663fef20ff565cfd077c71`,
74 pages, est lu pour l'entrée 53 seulement. Lire seulement les
annotations de ce fichier qui parlent d'une trajectoire divergente ou
de \(\log_2(n_t+1)/t\). Si l'une d'elles énonce l'égalité pour toute
orbite positive divergente, classer H16 ALREADY KNOWN. Sinon,
enregistrer que ce fichier ne l'énonce pas et laisser H16 PRIOR ART
UNVERIFIED. Si le fichier obtenu n'a pas cette empreinte, le consigner
et ne pas deviner. Ne pas tenter de preuve. Ne pas rouvrir le
fac-similé du Monthly, Chamberland, Tao, Korec, Everett, Steiner,
Terras, ni le cylindre du cycle 027. Ne pas ouvrir le cycle 029 avant
la relecture indépendante de ce cycle.
