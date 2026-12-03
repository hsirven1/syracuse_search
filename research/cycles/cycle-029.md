# Cycle 029 — La bibliographie de 1999 n'énonce pas H16

Date : 3 décembre 2026. Axe **B**.
Branche : `research/memory`. Script : [`../checks/cycle029_bibliography_gate.py`](../checks/cycle029_bibliography_gate.py).

**Verdict.** La revue `6163035843` confirme B35, les congruences (15)–(16)
et X77. Aucune correction de ces énoncés. L'identité finie qu'elle
écrit est vraie pour tout entier (B36) : la somme 2-adique du mot de
parité d'un entier positif est cet entier. Elle est rationnelle. Cette
identité ne prouve pas H16. Le PDF arXiv `math/0309224`, empreinte
`99fd33f3fd78f24da07df625f32cdfb0edefd7c33b663fef20ff565cfd077c71`,
74 pages, est relu pour les annotations qui parlent d'une trajectoire
divergente ou de \(\log_2(n_t+1)/t\). Aucune n'énonce l'égalité pour
toute orbite positive divergente. H16 reste la conséquence annoncée
de (14), à preuve non vérifiée. Aucune preuve n'est tentée. Aucune
orbite divergente n'est exclue.

## 0. Revue traitée

La revue `6163035843` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `0f0040add2f726673cd340175067887fb7952b60`, tête de la PR #27
au moment de cette relecture. Elle confirme B35 sur les entiers positifs
non bornés, la divisibilité de la queue par \(2^\ell\), et le résidu
\(-65/27\equiv 45\pmod{64}\). Elle confirme X77 : l'écart réel de
\(b_j\) vers \(-\sqrt 2\) est strictement décroissant, le dénominateur
est impair, et la limite 2-adique est \(0\). Aucune correction de B35
ni de X77. Le §6 de López–Stoll n'est pas adopté. Le théorème 1 n'est
pas réfuté.

Le contrôle des résidus du cycle 028 calcule les sommes partielles,
puis teste la valuation du terme ajouté et la parité du dénominateur.
Il ne compare pas deux sommes successives. La phrase `PASS` décrit
cette valuation, pas l'assemblage. L'assemblage est vérifié ici : pour
les \(510\) mots de longueur \(1\) à \(8\), le résidu modulo \(2^\ell\)
redonne le mot par \(T\) ; pour les \(1020\) prolongements par \(0\) ou
\(1\), la différence est nulle ou de valuation exacte \(\ell\).

Le script du cycle 028, relancé, donne encore \(14\) lignes `PASS`.

## 1. Identité finie (B36)

Pour tout entier \(n\) et tout \(t\ge 0\), soit \(n_t=T^t(n)\), soit
\(O(t)\) le nombre d'indices \(j\) avec \(0\le j<t\) et \(n_j\) impair,
et soit \(\Phi_t\) la somme des termes \(-2^{d_i}/3^{i+1}\) dont la
position \(d_i\) est strictement inférieure à \(t\). Alors
\[
n-\Phi_t=\frac{2^t n_t}{3^{O(t)}}.
\]
La récurrence part de \(t=0\), où les deux membres valent \(n\). Si
\(n_t\) est impair, \(n_{t+1}=(3n_t+1)/2\) et le nouveau terme est
\(-2^t/3^{O(t)+1}\). L'ajout de \(2^t/3^{O(t)+1}\) au membre de gauche
donne \(2^t(3n_t+1)/3^{O(t)+1}\). Si \(n_t\) est pair, \(n_{t+1}=n_t/2\),
aucun terme n'est ajouté, et le facteur \(2\) compense la division.
Si \(n_t\neq 0\), le dénominateur est une puissance de \(3\), donc la
valuation 2-adique du membre de droite est exactement \(t+v_2(n_t)\).

Pour une orbite d'entier positif, \(n_t\ge 1\). La valuation tend vers
l'infini, donc \(\Phi_t\) tend vers \(n\) dans \(\mathbb Q_2\). La somme
2-adique du mot de parité est l'entier de départ. Elle est rationnelle.
Les congruences modulo \(2^t\) identifient cette somme à \(n\). Elles
n'identifient pas la limite réelle des mêmes sommes, lorsque cette
limite existe, à cet entier. Le témoin X77 reste hors des mots de
parité.

Si l'orbite atteint \(1\) au rang \(t_0\), alors \(T^{t_0+2s}(n)=1\) et
\(O(t_0+2s)=O(t_0)+s\). Le membre de droite au rang \(t_0+2s\) vaut
\[
\frac{2^{t_0}}{3^{O(t_0)}}\Bigl(\frac43\Bigr)^s.
\]
Il tend vers l'infini. La série réelle du mot de parité diverge pour
toute orbite positive qui atteint \(1\). L'orbite de \(27\) atteint
\(1\) au rang \(70\), et la valeur absolue du membre de droite est plus
grande au rang \(90\).

La phrase de la revue qui demanderait d'exclure la rationalité de
\(\Phi(v)\) ne s'applique pas à la somme 2-adique d'une orbite entière :
cette somme est l'entier de départ. La limite réelle est un autre
objet. L'exclure, ou l'identifier au développement 2-adique, reste le
pas du §6, qui n'est pas adopté. B36 ne ferme pas ce pas et ne prouve
pas H16.

B36 est cette identité et la conséquence 2-adique. C'est un corollaire
des définitions de \(T\) et de \(\Phi\). La revue l'écrit pour les
préfixes d'une orbite positive. Le rectangle \(-40\le n\le 256\), avec
\(t\le 64\) si \(n>0\) et \(t\le 24\) sinon, a été comparé terme à
terme. Ce rectangle n'est pas la preuve. ÉLÉMENTAIRE. Aucune orbite
divergente n'est exclue.

## 2. Porte d'antériorité

**Candidat.** Le fichier arXiv `math/0309224`, à l'empreinte déjà
enregistrée, contient une annotation qui énonce
\(\liminf_t\log_2(n_t+1)/t=0\) pour toute orbite positive divergente.

**Obstacle.** H16 est cette égalité. (14) l'annonce sous la forme de
la densité de parité, et la preuve n'est pas vérifiée. Le risque est
de prendre une densité, un temps d'arrêt, ou une limite géométrique
conditionnelle pour cette égalité.

**Intérêt.** Si le fichier énonce l'égalité, c'est une autre annonce.
S'il ne l'énonce pas, la recherche de cette phrase dans les
bibliographies déjà ouvertes s'arrête.

**Résultat le plus proche dans ce fichier.** L'entrée 123, Matthews et
Watts, *Acta Arith.* 43 (1984), dit que si une orbite de
\(T(x)=(m_i x-r_i)/d\) est non bornée et équirépartie modulo \(d\),
alors \(m_1\cdots m_d>d^d\) et
\[
\lim_{k\to\infty}\lvert T^{(k)}(m)\rvert^{1/k}
=\frac1d(m_1\cdots m_d)^{1/d}.
\]
C'est une limite géométrique sous une hypothèse d'équirépartition.
Pour la carte \(T\) du dépôt, les pentes sont \(1\) et \(3\), et
\(d=2\). Le produit vaut \(3\), strictement inférieur à \(4\). Cette
annotation n'affirme donc pas la limite géométrique pour \(T\). Elle
n'est pas adoptée comme théorème : l'article de 1984 n'est pas ouvert.

**Écart.** Aucune annotation lue n'écrit
\(\liminf\log_2(n_t+1)/t=0\) pour toute orbite positive divergente.
La limite de l'entrée 123 est conditionnelle, et elle ne vaut pas
\(0\). Le temps d'arrêt total mis à l'échelle, dans la section de
terminologie, est défini à partir de \(\sigma_\infty(m)\) et de
\(\log m\). Il mesure le temps pour atteindre \(1\). La couche texte
place ces deux facteurs l'un à côté de l'autre ; elle ne contient pas
le symbole de H16.

**Classement.** Le fichier ne contient pas l'égalité. Confiance haute
sur la couche texte extraite des 74 pages, pas sur l'absence de
l'égalité dans toute la littérature. H16 reste une conséquence
annoncée de (14), à preuve non vérifiée. PRIOR ART UNVERIFIED pour
une démonstration. Ce n'est pas une nouveauté.

**Décision.** NO-GO pour une preuve de H16. NO-GO pour relire une
autre bibliographie à la recherche de la même phrase. Les cycles 023,
024 et 028 ont déjà séparé les inégalités, les densités et l'annonce
(14). B36 montre que la rationalité de la somme 2-adique est
automatique sur une orbite entière : ce n'est pas le pas manquant.

## 3. Annotations lues

La couche texte des 74 pages a été extraite. Les annotations qui
contiennent une trajectoire divergente ou non bornée ont été lues, ainsi
que la section de terminologie, l'entrée 107 et l'entrée 123. Les
logarithmes de \(3\) qui servent de fractions continues ne sont pas
reprouvés. L'entrée 53 reste celle du cycle 018 : elle borne un cycle.
Elle n'est pas rouverte.

Ces annotations ne sont pas des théorèmes adoptés.

- Entrée 2, fonctions hors de la classe de Hasse : une fonction
  auxiliaire a toutes ses orbites divergentes, sauf un nombre fini de
  départs. Ce n'est pas \(T\).
- Entrée 16, HAKMEM : le problème demande si une orbite diverge.
- Entrée 47 : un argument heuristique suggère une trajectoire
  divergente pour le problème \(qx+1\), \(q\ge 5\).
- Entrée 61, Filipponi : des faits élémentaires sur les coalescences
  et les trajectoires divergentes. Le plus petit contre-exemple, s'il
  existe, tombe dans dix classes modulo \(96\). La note signale une
  lacune au théorème 16. Pas l'égalité.
- Entrée 69, Garcia–Tal : la densité de Banach de toute trajectoire
  divergente de la carte généralisée est nulle. Déjà lue au cycle 021.
  Pas l'égalité.
- Entrée 79 : une partie non décidée du jeu de Beanstalk forcerait un
  cycle non trivial ou une trajectoire divergente.
- Entrée 110 : l'absence de trajectoire divergente pour \(T\) est citée
  comme analogue d'une conjecture sur une tente asymétrique.
- Entrée 112 : des entiers dont le temps total d'arrêt vaut environ
  \(35\log n\). Ce sont des orbites qui atteignent \(1\).
- Entrée 114, Leigh : une conjecture de fréquences de résidus le long
  d'une trajectoire divergente, si elle existe. Pas une croissance
  logarithmique.
- Entrée 115 : l'existence d'une trajectoire divergente est dite
  équivalente à un domaine errant de \(f_0\) contenant un entier. Le
  PDF n'est pas ouvert. La phrase n'est pas adoptée.
- Entrée 122 : certaines cartes sur \(\mathbb F_q[x]\) ont des
  trajectoires divergentes régulières.
- Entrée 123 : la limite géométrique conditionnelle citée au §2.
- Entrée 124 : si une moyenne de pentes dépasse \(1\), presque toutes
  les trajectoires d'une classe ergodique divergeraient. Conjecture
  du texte, pas une égalité logarithmique.
- Entrée 147 : une autre fonction, modulo \(3\), a une trajectoire
  monotone dès deux termes consécutifs non divisibles par \(3\).
- Entrée 157 : la finitude d'une somme de longueurs demande l'absence
  de trajectoire divergente.
- Entrée 162, Stolarsky : presque toutes les trajectoires d'une
  fonction de Beatty divergent. Ce n'est pas \(T\).
- Entrée 84, Heppner, et les entrées de densité : un itéré plus petit
  pour presque tout départ, ou un compte. Pas une orbite divergente
  arbitraire.

La section de terminologie définit \(\sigma(m)\), \(\sigma_\infty(m)\)
et la valeur gamma à partir du temps pour atteindre \(1\). Elle ne
parle pas d'une orbite qui ne l'atteint pas.

## 4. Statut

H16 reste ouverte. B35 et X77 sont confirmés. B36 est l'identité
finie. Le §6 n'est pas adopté. Le fichier de 1999 ne fournit pas une
autre annonce de l'égalité. B29, B6 et X64 sont inchangés. Aucune
orbite divergente n'est exclue.

Le script donne \(5\) lignes `PASS`. Le cycle 030 n'est pas ouvert.

## 5. Prochaine question

Axe **C**, cycle 030, non entamée. Les cycles 023, 024, 028 et 029
ont comparé H16 à des textes déjà cités. On n'ouvre plus de
bibliographie pour cette phrase, et on ne tente pas de prouver H16
par le §6.

Lire seulement la phrase de Letherman, Schleicher et Wood,
*Experiment. Math.* 8 (1999), 241–251, qui relie une trajectoire
divergente à un domaine errant de \(f_0\). Si cette phrase est une
équivalence avec l'existence d'une orbite entière divergente, la
classer comme équivalente à une moitié ouverte de la conjecture et ne
pas tenter de preuve. Si le PDF n'est pas obtenu, le consigner et ne
pas deviner. Ne pas adopter la paraphrase de l'entrée 115. Ne pas
rouvrir `math/0309224`, H16, le §6, Terras, Tao, Korec, Everett,
Steiner, Chamberland, ni le cylindre du cycle 027. Ne pas ouvrir le
cycle 030 avant la relecture indépendante de ce cycle.
