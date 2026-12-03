# Cycle 030 — La série réelle converge exactement sur une orbite non bornée

Date : 3 décembre 2026. Axe **B**.
Branche : `research/memory`. Script : [`../checks/cycle030_real_series.py`](../checks/cycle030_real_series.py).

**Verdict.** La revue `6163139743` confirme B36. Aucune correction de
cette identité. Le rapport de deux restes successifs est le produit
écrit par la revue. Sur une orbite positive, la série réelle converge
si et seulement si l'orbite est non bornée, et la limite est alors
strictement négative (B37). C'est une équivalence avec l'existence
d'une orbite non bornée. Elle n'en exclut aucune. Le PDF de
Letherman, Schleicher et Wood (1999) n'a pas été obtenu. La paraphrase
de l'entrée 115 n'est pas adoptée. H16 n'est pas prouvée.

## 0. Revue traitée

La revue `6163139743` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `09a2728985ec620baec983789a8006af887a61e2`, tête de la PR #27
au moment de cette relecture. Elle confirme l'identité
\(n-\Phi_t=2^t n_t/3^{O(t)}\) pour tout entier, le cas \(n=0\), la
valuation \(t+v_2(n_t)\) et la divergence réelle dès qu'une orbite
positive atteint \(1\). Le rapport \((4/3)^{10}\) entre les rangs \(90\)
et \(70\) de l'orbite de \(27\) est revérifié. Aucune correction de B36.

La phrase qui attribue à B35 la limite
\(\tfrac12\log_2 3-1\) ne cite pas le bon énoncé. B35 identifie la
densité critique \(\ln 2/\ln 3\) à H16. La valeur numérique, elle,
sort de B6 et de \(R(t)/t\to 0\). Si \(E(t)/t\to 1/2\), alors
\[
\frac{\log_2(n_t+1)}{t}\to\beta-\frac\delta2=\frac12\log_2 3-1,
\]
avec \(\beta=\log_2(3/2)\) et \(\delta=\log_2 3\). Leur différence vaut
\(\log_2((3/2)\cdot 2/3)=\log_2 1\). Le signe est négatif
parce que \(3<4\). Sur une orbite positive non bornée, cette limite
est impossible : elle forcerait \(n_t\to 0\). L'équirépartition modulo
\(2\) est donc incompatible avec une telle orbite. L'entrée 123 ne
donne pas une loi de croissance pour ces orbites. Matthews–Watts n'est
pas ouvert. Le fichier `math/0309224` n'est pas rouvert. Son empreinte
reste celle du cycle 029.

## 1. Produit et dichotomie (B37)

Pour tout entier \(n\) et tout \(t\ge 0\),
\[
n-\Phi_t
=n\prod_{\substack{0\le j<t\\ n_j\text{ impair}}}
\Bigl(1+\frac1{3n_j}\Bigr),
\]
le produit vide valant \(1\). En effet, B36 donne le rapport de deux
restes successifs : il vaut \(1\) si \(n_t\) est pair, et
\((3n_t+1)/(3n_t)\) si \(n_t\) est impair. Pour un impair entier,
\(3n_t+1\neq 0\).

Soit maintenant \(n>0\).

Si l'orbite est non bornée, les valeurs sont distinctes et B28 donne
\(\sum_t 1/n_t<\infty\). Il y a au moins un pas impair : une queue
entièrement paire est une suite de divisions par \(2\), donc bornée.
Chaque facteur \(1+1/(3n_j)\) est alors \(>1\). Pour \(x>0\),
\(\log(1+x)\le x\), donc
\(\sum\log(1+1/(3n_j))\le\sum 1/(3n_j)<\infty\). Le produit infini
converge vers un réel fini \(P>1\). Donc \(\Phi_t\) converge vers
\(n(1-P)<0\). La même suite tend vers \(n>0\) dans \(\mathbb Q_2\), par
la valuation de B36.

Si l'orbite est bornée, l'ensemble des valeurs est fini. B24 dit alors
que l'itinéraire est ultimement périodique et qu'un itéré entre dans
un cycle. Soient \(t_0\) cette entrée, \(p\ge 1\) une période et \(o\)
le nombre de pas impairs sur un tour. On a \(o\ge 1\) : un cycle
positif sans pas impair vérifierait \(x/2^p=x\), donc \(x=0\). Les
termes ajoutés à \(\Phi\) sur un tour sont strictement négatifs, donc
\(\Phi_{t_0+p}-\Phi_{t_0}<0\). B36 donne
\[
\frac{R_{t_0+p}}{R_{t_0}}=\frac{2^p}{3^o},
\]
et \(\Phi_{t_0+p}-\Phi_{t_0}=R_{t_0}(1-2^p/3^o)\). Comme \(R_{t_0}>0\),
le rapport \(2^p/3^o\) est \(>1\). Le long du cycle, chaque décalage
intérieur à la période multiplie le reste par un rationnel positif
pris dans un ensemble fini. Le reste tend donc vers \(+\infty\), et
\(\Phi_t\) vers \(-\infty\). La série réelle diverge.

Les deux cas couvrent toute orbite positive. La série réelle converge
si et seulement si l'orbite est non bornée. Lorsqu'elle converge, sa
limite est strictement négative, donc distincte de la somme 2-adique
\(n\). Un cycle positif non trivial, s'il existait, serait borné : sa
série réelle divergerait aussi. Cette divergence ne sépare pas le
cycle \(\{1,2\}\) d'un autre cycle.

B37 est cette équivalence. C'est un corollaire de B36, de B28 et de
B24. La revue donnait le sens non borné, sous la sommabilité. Le sens
borné étend la divergence déjà écrite pour l'atteinte de \(1\). Le
rectangle du script n'est pas la preuve. DIRECT COROLLARY. Aucune
orbite non bornée n'est exclue. Prouver que toute série réelle diverge
serait prouver qu'il n'existe pas d'orbite positive non bornée. Cette
preuve n'est pas tentée.

L'inégalité \(2^p>3^o\) sur un cycle positif est le signe d'un tour.
Elle est plus faible que les exclusions de cycles déjà enregistrées,
et elle ne les améliore pas. Le lemme 15 de Simons–de Weger n'est pas
rouvert.

## 2. Porte d'antériorité de B37

**Candidat.** Pour tout entier positif, la série réelle du mot de
parité converge si et seulement si l'orbite de \(T\) est non bornée.
La limite est alors strictement négative, et la somme 2-adique est
l'entier de départ.

**Obstacle.** La revue sépare les deux limites sur une orbite non
bornée hypothétique. Sans le sens réciproque, la convergence réelle
pourrait être prise pour un lemme plus faible que l'absence d'orbite
non bornée.

**Intérêt.** L'équivalence empêche cette lecture. Elle ne contraint
aucune trajectoire.

**Résultat le plus proche.** B36 donne l'identité et la divergence
réelle lorsque l'orbite atteint \(1\). B28 donne la sommabilité sur
une orbite positive non bornée. B24 identifie une orbite positive
finie à un itinéraire ultimement périodique. Bernstein 1994, même
empreinte
`c0b063872fc36411218831742adedecdec0b6e84a047dc083abf0ff68ae6c2f8`,
a été retéléchargé. L'extraction texte de cette passe ne décode pas
la couche : les glyphes ne sont pas de l'Unicode. Les phrases déjà
extraites au cycle 019 disent qu'un entier positif a une somme finie,
strictement négative, parce que son développement binaire est fini,
et qu'une queue infinie de uns converge dans \(\mathbb R\) vers un
rationnel négatif. Ce sont les bits d'un rationnel 2-adique fixé, pas
l'itinéraire de \(T\). Les théorèmes 2 et 3, déjà lus, identifient
l'appartenance à \(\Phi(\tfrac13\mathbb Z)\) à l'atteinte de \(1\).
Ils n'énoncent pas la dichotomie.

**Écart.** La dichotomie porte sur la série de l'itinéraire, indexée
par les pas de \(T\). Le texte déjà extrait porte sur les bits d'un
argument de \(\Phi\).

**Classement.** DIRECT COROLLARY. Confiance haute sur les phrases
extraites du cycle 019, pas sur une relecture optique de cette passe.
Ce n'est pas une nouveauté.

**Décision.** GO pour enregistrer le corollaire, parce que la revue
n'écrivait qu'un sens. NO-GO pour prouver la divergence de toute série
réelle.

## 3. Porte d'antériorité du domaine errant

**Candidat.** La phrase de Letherman, Schleicher et Wood,
*Experiment. Math.* 8 (1999), 241–251, qui relie une trajectoire
divergente à un domaine errant de \(f_0\), est une équivalence avec
l'existence d'une orbite entière divergente.

**Obstacle.** L'entrée 115 de la bibliographie déjà lue le dit. Cette
paraphrase n'a pas été adoptée. La phrase primaire manque.

**Intérêt.** Si la phrase est cette équivalence, elle ne contraint pas
une trajectoire. Si elle est plus faible, le cycle 030 ne peut pas le
savoir sans le PDF.

**Résultat le plus proche.** L'entrée 115, non adoptée. Le résumé
affiché par la notice de l'éditeur et par la notice mathdoc répète
qu'un entier qui n'est pas ultimement périodique est dans un domaine
errant. Ce n'est pas la phrase du PDF, et ce n'est pas une équivalence
lue sur les pages 241–251.

**Écart.** Le PDF n'a pas été obtenu. Aucune phrase des pages
241–251 n'a été lue.

**Classement.** PRIOR ART UNVERIFIED. Confiance haute sur l'échec
d'accès, nulle sur le contenu des pages.

**Décision.** NO-GO. Ne pas deviner, ne pas adopter l'entrée 115, ne
pas tenter de preuve.

Les accès tentés n'ont pas renvoyé le fichier. Project Euclid répond
par un défi Incapsula, et la copie Wayback de l'URL de téléchargement
est la page HTML, pas le PDF. Unpaywall marque le DOI
`10.1080/10586458.1999.10504402` comme fermé, sans copie déposée.
Semantic Scholar indique le même statut. Taylor & Francis répond par
un défi Cloudflare. HAL ne renvoie aucun document. Aucune empreinte
n'est calculée.

## 4. Statut

B36 est confirmé. B37 est l'équivalence réelle. H16 reste une
conséquence annoncée de (14), à preuve non vérifiée. Le §6 de
López–Stoll n'est pas adopté. La phrase de 1999 sur \(f_0\) reste non
lue. Aucune orbite divergente n'est exclue.

Le script donne \(6\) lignes `PASS`. Le cycle 031 n'est pas ouvert.

## 5. Prochaine question

Axe **A**, cycle 031, non entamée. Les cycles 022 à 030 ont comparé
H16 à des textes déjà cités, ou ont écrit des équivalences avec une
moitié ouverte de la conjecture. B37 ferme la série réelle de
l'itinéraire : on ne prouve pas qu'elle diverge, et on n'en fait pas
un lemme de descente. Le PDF de 1999 ne sera pas redemandé tant qu'une
adresse qui renvoie le fichier n'est pas connue. On ne rouvre ni H16,
ni le §6, ni `math/0309224`, ni Terras, ni Tao, ni Korec, ni Everett,
ni Steiner, ni Chamberland, ni le cylindre du cycle 027, ni le mot du
signe moins, ni le mot apparié du cycle 006.

Question : existe-t-il des réels \(c,d\) tels que
\[
V(n)=\log_2(n+1)+c\,v_2(n+1)+d\,v_2(3n+1)
\]
décroisse strictement à chaque pas de \(U\) sur tout impair \(n>1\) ?
Si les trois pas \(U(3)=5\), \(U(7)=11\) et \(U(9)=7\) imposent déjà
une contradiction pour tout couple \((c,d)\), classer l'obstruction
comme celle de B17 et ne pas chercher d'autres coefficients. Ne pas
rouvrir Chang au-delà du théorème 3.1 déjà lu. Ne pas ouvrir le cycle
031 avant la relecture indépendante de ce cycle.
