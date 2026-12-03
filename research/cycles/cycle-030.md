# Cycle 030 — La série réelle positive converge exactement sur une orbite non bornée

Date : 3 décembre 2026. Axe **B**.
Branche : `research/memory`. Script : [`../checks/cycle030_real_series.py`](../checks/cycle030_real_series.py).

**Verdict.** La revue `6163388037` confirme B37 pour \(n>0\) et la
récurrence signée. Deux portées sont corrigées. Pour tout entier
\(n\le 0\), la série réelle converge (X80). À \(n=-1\),
\(A_t=-(2/3)^t\) et l'orbite est bornée. À \(n=0\), la série est
nulle. Sur \(\{1,2\}\), \(R(t)/t\) tend vers \(\tfrac12\log_2(4/3)\),
et cette contribution annule exactement \(\tfrac12\log_2 3-1\) (X78).
Le rapport de croissance tend vers \(0\). La comparaison
\(4^5>2\cdot 3^5\) ne donne que \(R(10m)>m\). B37 reste l'équivalence
avec l'existence d'une orbite positive non bornée. Elle n'en exclut
aucune. Le corps des pages 241–251 n'est pas lu. L'équivalence
conditionnelle proposée pour un domaine de Fatou n'est pas adoptée.
H16 n'est pas prouvée.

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
densité critique \(\ln 2/\ln 3\) à H16. La valeur numérique sort de
B6. Si \(E(t)/t\to 1/2\) et \(R(t)/t\to 0\), alors
\[
\frac{\log_2(n_t+1)}{t}\to\beta-\frac\delta2=\frac12\log_2 3-1,
\]
avec \(\beta=\log_2(3/2)\) et \(\delta=\log_2 3\). Leur différence vaut
\(\log_2((3/2)\cdot 2/3)=\log_2 1\). Le signe est négatif
parce que \(3<4\). Sur une orbite positive, \(n_t\ge 1\), donc
\(\log_2(n_t+1)\ge 1\) et le rapport est au moins \(1/t>0\). Une
limite strictement négative est impossible : elle forcerait
\(n_t+1\to 0\), donc \(n_t\to -1\), et non \(n_t\to 0\) (X78). La
suite constante \(0\) donne le rapport \(0\). Le cycle \(\{1,2\}\)
satisfait \(E(t)/t\to 1/2\) et \(R(t)/t\not\to 0\), donc il ne réalise
pas les deux hypothèses. L'équirépartition modulo \(2\) jointe à
\(R(t)/t\to 0\) est incompatible avec une orbite positive. L'entrée
123 ne donne pas une loi de croissance pour ces orbites.
Matthews–Watts n'est pas ouvert. Le fichier `math/0309224` n'est pas
rouvert. Son empreinte reste celle du cycle 029.

## 1. Produit et dichotomie (B37)

Pour tout entier \(n\) et tout \(t\ge 0\),
\[
n-\Phi_t
=n\prod_{\substack{0\le j<t\\ n_j\text{ impair}}}
\Bigl(1+\frac1{3n_j}\Bigr),
\]
le produit vide valant \(1\). On pose \(A_t=n-\Phi_t\). La récurrence
est multiplicative : \(A_0=n\), \(A_{t+1}=A_t\) si \(n_t\) est pair, et
\(A_{t+1}=A_t(3n_t+1)/(3n_t)\) si \(n_t\) est impair. Un entier impair
n'est pas nul, donc ce dénominateur ne s'annule pas. Pour \(n=0\),
\(T(0)=0\), donc \(A_t=0\) pour tout \(t\), et le rapport
\(A_{t+1}/A_t\) n'est pas défini (X79). Le produit avec le facteur
initial \(n\) reste valable : les deux membres sont nuls. Si \(n\neq 0\),
aucun itéré entier n'est nul. En effet, \(n/2=0\) force \(n=0\), et
\((3n+1)/2=0\) ne donne pas un entier. Donc \(A_t\neq 0\), et le
rapport vaut alors le facteur du pas.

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
le rapport \(2^p/3^o\) est \(>1\). Ce signe utilise \(R_{t_0}>0\). Il
ne s'étend pas à \(n<0\) (X80, §7). Le long du cycle, chaque décalage
intérieur à la période multiplie le reste par un rationnel positif
pris dans un ensemble fini. Le reste tend donc vers \(+\infty\), et
\(\Phi_t\) vers \(-\infty\). La série réelle diverge.

Les deux cas couvrent toute orbite positive. Pour \(n>0\), la série
réelle converge si et seulement si l'orbite est non bornée.
Lorsqu'elle converge, sa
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

B36 est confirmé. B37 est l'équivalence réelle pour \(n>0\). La revue
`6163388037` confirme cette équivalence et la récurrence signée. Pour
\(n\le 0\), la série converge (X80). Sur \(\{1,2\}\), la limite de
\(R(t)/t\) annule exactement la constante négative (X78). H16 reste
une conséquence annoncée de (14), à preuve non vérifiée. Le §6 de
López–Stoll n'est pas adopté. La phrase de 1999 sur \(f_0\) reste non
lue. L'équivalence conditionnelle de domaine errant n'est pas
adoptée. Aucune orbite divergente n'est exclue.

Le script donne \(8\) lignes `PASS`. Le cycle 031 n'est pas ouvert.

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
031 avant la relecture indépendante du correctif de la revue
`6163388037`. Ne pas étendre B37 aux entiers négatifs, et ne pas
remplacer la limite exacte de \(R(t)/t\) sur \(\{1,2\}\) par la
minoration \(4^5>2\cdot 3^5\).

## 6. Correctif de la revue `6163338099`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`e6f5bccf772749c652c92aa592914bdb9943b581`, tête de la PR #27 au moment
de cette relecture. Elle confirme le produit et la dichotomie. Le
produit croisé du script, y compris en \(n=0\), vérifie la récurrence
multiplicative, pas un quotient. Aucune correction de l'énoncé de B37
sur les orbites positives. La dépendance de la sommabilité à B28 est
confirmée par la revue, qui dit avoir lu la proposition 1, la preuve
du théorème 1, (6) et le corollaire 1 de Garcia–Tal. Ce PDF n'est pas
rouvert ici. Le rectangle du script n'est pas la preuve.

X79 retire la phrase qui donnait le rapport \(A_{t+1}/A_t\) pour tout
entier. À \(n=0\), ce rapport n'existe pas. La récurrence et le
produit restent.

X78 retire la phrase qui faisait tendre \(n_t\) vers \(0\). Pour
\(1\le t\le 40\), \(a_t=2^{-t}-1\) vérifie \(a_t+1=2^{-t}\), donc
\(\log_2(a_t+1)/t=-1\), et \(a_t-(-1)=2^{-t}\). Pour \(t\ge 2\),
\(2^t\lvert a_t\rvert=2^t-1>1\), donc \(a_t\) ne tend pas vers \(0\).
La suite constante \(0\) donne \(\log_2(1)/t=0\). Sur une orbite
positive, \(n_t\ge 1\) et le rapport est au moins \(1/t\).

Le cycle \(\{1,2\}\) sépare les deux hypothèses de la limite. Depuis
\(1\), deux pas ramènent à \(1\). Sur \(t=2s\) pas, il y a \(s\) pas
pairs, tous issus de \(2\), et le produit des facteurs
\(1+1/(n+1)\) vaut \((4/3)^s\). Comme \(4^5=1024>486=2\cdot 3^5\),
\((4/3)^{5m}>2^m\). Pour \(t=10m\), la somme \(R(t)\) dépasse \(t/10\).
Donc \(E(t)/t=1/2\) et \(R(t)/t\not\to 0\). La hauteur reste \(1\) ou
\(\log_2 3\), et son rapport à \(t\) tend vers \(0\), pas vers la
constante négative.

La revue lit le résumé du DOI
`10.1080/10586458.1999.10504402`. Elle propose une équivalence
conditionnelle : si l'implication annoncée vaut pour la fonction
considérée, un entier positif non ultimement périodique est dans un
domaine errant, et une orbite entière bornée répète un point. Le
corps des pages 241–251 et l'application à \(f_0\) restent non lus.
Cette équivalence n'est pas adoptée. L'entrée 115 ne l'est pas non
plus. Le PDF n'est pas redemandé.

Le script donnait alors \(7\) lignes `PASS`. La revue suivante
remplace la minoration \(4^5>2\cdot 3^5\) par la limite exacte de
\(R(t)/t\), et sépare les départs négatifs. Voir §7.

## 7. Correctif de la revue `6163388037`

La revue porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW` et le SHA
`6ad2bfb13209d63dd5dbe8c00644de093fe985fc`, tête de la PR #27 au moment
de cette relecture. Elle confirme le produit, la récurrence signée et
la dichotomie pour \(n>0\). Le quotient \(A_{t+1}/A_t\) reste défini
dès que \(n\neq 0\), et indéfini en \(n=0\) (X79). Aucune correction
de l'énoncé positif de B37. Garcia–Tal et Bernstein 1994 sont cités
par la revue et ne sont pas rouverts. Le rectangle du script n'est pas
la preuve.

X80 retire la lecture sans restriction de signe. La divergence sur une
orbite bornée, et l'inégalité \(2^p/3^o>1\) sur un cycle, utilisent
\(R_{t_0}>0\). Pour \(n<0\), la carte garde le signe : si \(n\le -2\)
est pair, \(T(n)=n/2\le -1\) ; si \(n\le -1\) est impair, \(3n+1\le -2\)
est pair et \(T(n)=(3n+1)/2\le -1\). Un pas pair laisse \(A_t\)
inchangé. Un pas impair le multiplie par \(1+1/(3n_t)\). Comme
\(n_t\le -1\), on a \(3n_t\le -3\), donc \(-1/3\le 1/(3n_t)<0\) et le
facteur appartient à \([2/3,1)\). Multiplier un
nombre négatif par un facteur de \((0,1]\) l'augmente et ne change pas
son signe. Partant de \(A_0=n<0\), la suite \(A_t\) est donc
croissante au sens large et reste dans \([n,0]\). Elle converge, et
\(\Phi_t=n-A_t\) aussi : cette série est décroissante au sens large et
reste dans \([n,0]\). L'orbite peut être bornée ou non. Le point fixe
\(n=-1\) donne \(A_t=-(2/3)^t\) et
\(\Phi_t=-1+(2/3)^t\). Ici \(p=o=1\) et \(2/3<1\). L'orbite est
bornée, et la série converge vers \(-1\). Sur le cycle
\(-5\to-7\to-10\), trois pas contiennent deux pas impairs et
\(2^3<3^2\). À \(n=0\), \(T(0)=0\) et \(\Phi_t=0\).

X78 garde les deux réfutations, avec la valeur exacte sur le cycle.
Pour \(a_t=2^{-t}-1\), le rapport vaut \(-1\) et \(a_t\to -1\). Depuis
\(1\), les états alternent \(1,2\). On a \(E(2s)=s\), et les \(s\) pas
pairs partent tous de \(2\), donc \(R(2s)=s\log_2(4/3)\). Le pas
suivant part de \(1\) et est impair : il ne change ni \(E\) ni \(R\).
Donc \(R(t)/t\to\tfrac12\log_2(4/3)\). Dans l'identité de B6, le
coefficient de \(s\) est
\[
2\log_2(3/2)-\log_2 3+\log_2(4/3)
=\log_2\bigl((9/4)\cdot(1/3)\cdot(4/3)\bigr)=\log_2 1.
\]
À chaque rang pair, l'identité se réduit à \(1=1\). Au rang
\(2s+1\), l'état est \(2\) et elle se réduit à \(\log_2 3=1+\log_2(3/2)\).
Le rapport \(\log_2(n_t+1)/t\) tend donc vers \(0\). Les deux
constantes \(\tfrac12\log_2 3-1\) et \(\tfrac12\log_2(4/3)\) ont pour
somme \(\tfrac12\log_2 4-1=0\). La comparaison \(4^5>2\cdot 3^5\) ne
donne que \(R(10m)>m\). Elle n'est pas cette limite. Le cycle réfute
la déduction de la constante négative à partir de \(E(t)/t\to 1/2\)
seul.

Sur une orbite positive non bornée, les états sont distincts, donc
\(n_t\to+\infty\), et la moyenne des corrections logarithmiques tend
vers \(0\). B28 donne déjà la convergence de \(R\), qui est plus
forte. B6 exclut déjà \(E(t)/t\to 1/2\) sur une telle orbite, puisque
\(9<12\) donne \(\beta/\delta<1/2\). Cette phrase n'est pas un lemme
nouveau. L'incompatibilité de l'équirépartition avec une orbite
positive non bornée reste celle de B6.

La revue marque l'application à \(f_0\) comme non vérifiée. Le PDF des
pages 241–251 n'est pas obtenu. Les corrections X78 et X80 n'en
dépendent pas. L'entrée 115 n'est pas adoptée. L'équivalence
conditionnelle de domaine errant n'est pas adoptée. Le PDF n'est pas
redemandé.

Le script donne \(8\) lignes `PASS`. Le cycle 031 n'est pas ouvert.
