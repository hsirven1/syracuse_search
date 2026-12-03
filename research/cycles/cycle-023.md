# Cycle 023 — Le chapitre AMS de Chamberland n'est pas obtenu ; le texte de 2003 ne dit pas H16

Date : 3 décembre 2026. Axe **C**.
Branche : `research/memory`. Script : [`../checks/cycle023_chamberland_scope.py`](../checks/cycle023_chamberland_scope.py).

**Verdict.** La revue `6095403015` confirme X66, la suite
\(t+\lceil(5/4)^t\rceil\) et B29. Aucune correction du comptage. Le
chapitre de Chamberland dans le volume AMS de 2010, pp. 57–78, n'est
pas obtenu. Le PDF cité par les revues précédentes est l'article de
2003, pas ce chapitre. Ses paragraphes lisibles sur les trajectoires
divergentes ne contiennent pas
\(\liminf\log_2(n_t+1)/t=0\). H16 reste ouverte. Son antériorité dans
le chapitre de 2010 reste PRIOR ART UNVERIFIED.

## 0. Revue traitée et fenêtre

La revue `6095403015` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `700968bf36ac156d6c33e2f998d493bd4765056c`, tête de la PR #27
au moment de cette relecture. Elle confirme X66, la croissance et le
taux de \(t+\lceil(5/4)^t\rceil\), et B29 sous l'hypothèse \(R=o(t)\).
Elle ne demande aucune correction dans le domaine du comptage. Le
cycle 022 n'est pas réécrit.

Pour \(k\ge 0\), l'échec dans la tranche est l'intervalle ouvert
\((2^{k+1}-1,2^{k+1})\), et le bord tient. Pour \(k<0\), toute la
tranche positive échoue, et le bord \(2^{k+1}-1\) n'est pas un point
positif de cette tranche. Le comptage du cycle 022 commence à
\(y\ge 64\), donc à \(k\ge 6\). Cette lecture ne change pas X66.

Ce cycle commence le 3 décembre 2026. Le dernier commit de cycle,
`6ab73385`, est du 28 novembre 2026 à 03:05:15 UTC. Le correctif
`700968bf` est du même jour à 03:19:49 UTC. Les deux sont sortis de la
fenêtre de vingt-quatre heures. Aucun cycle n'y reste. Celui-ci est le
premier. La fenêtre ne lève pas l'attente de relecture du cycle
suivant.

## 1. Porte d'antériorité

**Candidat.** Le chapitre de Chamberland, AMS, 2010, pp. 57–78, énonce
déjà, pour une trajectoire divergente de \(T\),
\[
\liminf_{t\to\infty}\frac{\log_2(n_t+1)}{t}=0.
\]

**Obstacle.** H16 est cette égalité. B29 l'identifie au cas d'égalité
de (2.31). (2.31) et (2.32), lues sur le nœud 9, ne l'énoncent pas
(X64).

**Intérêt.** Si le chapitre l'énonce, H16 est déjà connue et ne doit
pas être reprise comme lemme. S'il ne l'énonce pas, l'égalité reste un
obstacle ouvert, sans qu'une nouvelle preuve soit lancée dans ce cycle.

**Résultat le plus proche.** B29 et X64. Le texte de 2003 lu ci-dessous
est l'ancêtre annoncé du chapitre, pas le chapitre.

**Écart.** Le chapitre de 2010 n'est pas le PDF de 2003. Une phrase du
second ne classe pas le premier.

**Classification.** PRIOR ART UNVERIFIED pour le chapitre de 2010.
Le texte de 2003, lui, ne contient pas l'égalité : cette lecture est
vérifiée sur le PDF obtenu. Confiance élevée sur cette séparation,
nulle sur le contenu non lu du chapitre.

**Décision.** NO-GO pour reclasser H16 comme déjà connue. NO-GO pour
deviner les pp. 57–78. NO-GO pour prouver l'égalité dans ce cycle.

## 2. Ce qui a été obtenu

La table des matières du volume, lue sur
`https://www.ams.org/bookstore/pspdf/mbk-78-toc.pdf`, place
« A \(3x+1\) survey: Number theory and dynamical systems », Marc
Chamberland, aux pp. 57–78. Le chapitre suivant commence p. 79.

La préface du même volume, lue sur
`https://www.ams.org/bookstore/pspdf/mbk-78-pref.pdf`, dit que ce
chapitre est une version révisée et étendue de l'article antérieur en
catalan, *Butlletí de la Societat Catalana de Matemàtiques* 18 (2003),
n° 1, 19–45. Le téléchargement binaire de ces deux PDF a renvoyé 403.
L'empreinte n'est pas calculée. Le texte lu est le rendu de ces URL.

Le corps du chapitre n'est pas sur la page de publications de
l'auteur. L'exemplaire `isbn_9780821849408` d'archive.org est marqué
accès restreint : le téléchargement du texte répond 401. Il n'est pas
lu.

Le fichier
`https://chamberland.math.grinnell.edu/papers/3x_survey_eng.pdf`,
cité par les revues `6095335839`, `6095375601` et `6095403015` comme
version d'auteur, est obtenu. SHA-256
`cb5164aba0f0b2a5341a1d1def22d237b02b7bfc0a8aee8754839e96064a0bc7`,
32 pages, non redistribué. La page de titre est « An Update on the
\(3x+1\) Problem ». La page de publications le date de 2003 et le
situe dans le *Butlletí*, vol. 18, 19–45. Ce n'est pas le chapitre de
2010. La préface dit que le chapitre révise l'article catalan de la
même référence. L'anglais lu ici est la version que l'auteur affiche
à côté de la traduction catalane. Il ne remplace pas les pp. 57–78.

## 3. Paragraphes divergents du texte de 2003

La couche texte est incomplète. Les signes moins, les lettres
grecques et le signe infini sortent comme caractères de contrôle, ou
comme le chiffre 1 pour l'infini. Les phrases en caractères nets sont
les suivantes.

Toute orbite positive aboutit au cycle trivial \(\{1,2\}\), à un cycle
non trivial, ou diverge. Si la trajectoire diverge, le temps d'arrêt
total et la hauteur sont infinis : la phrase imprimée et les valeurs
finies \(\sigma(27)=59\), \(\sigma_1(27)=111\), \(h(27)=9232\) imposent
cette lecture, car la couche texte écrit le chiffre 1 à la place du
signe infini.

Le §2.1 attribue à Lagarias 1985 une contrainte sur les orbites
divergentes, puis écrit : « This implies that any divergent trajectory
cannot diverge too slowly. » La formule affichée est un majorant du
nombre d'entiers \(n\le x\) de temps d'arrêt infini, par le même
caractère de contrôle qui encode \(\le\) ailleurs sur la page. Cette
formule n'est pas
\(\liminf\log_2(n_t+1)/t=0\). L'exposant et la formule d'entropie ne
sont pas adoptés : les glyphes ne sont pas fiables, et \(\eta\) n'est
pas recalculé. La glose anglaise n'est pas lue comme H16. X64 sépare
déjà un majorant de comptage de cette égalité.

La phrase suivante attribue à Garcia et Tal 1999 la densité nulle de
toute orbite divergente. Elle ne nomme pas la densité et n'énonce pas
H16. La lecture déjà faite de ce PDF reste B28. Le PDF n'est pas
rouvert.

Pour un point de \(Q_{\mathrm{odd}}\) qui diverge, la même couche
texte donne
\(\ln 2/\ln 3\le\liminf\kappa_n(x)/n\). C'est l'inégalité, déjà notée
pour le théorème 2.7(b) de Monks–Yazinski. Ce n'est pas le cas
d'égalité de B29. Le PDF de Monks–Yazinski n'est pas rouvert.

Au §6.5, sur l'extension réelle, le texte dit qu'une orbite divergente
monotone croissante existe. Cette phrase ne porte pas sur une orbite
entière positive de \(T\). Les cycles attractifs de cette extension ne
sont pas adoptés.

## 4. Statut

H16 reste INCONCLUSIVE. Le chapitre de 2010 reste non lu. Le texte de
2003 ne la contient pas dans les paragraphes lus. Aucune trajectoire
divergente n'est exclue. B29 est inchangé.

Le contrôle donne 6 lignes `PASS`.

## 5. Question suivante

Obtenir le fac-similé de Lagarias, *Amer. Math. Monthly* 92 (1985),
3–23, à l'URL déjà citée par les revues
`6095335839` et `6095375601`, et lire seulement le paragraphe qui
borne les orbites divergentes ou qui affiche le compte des entiers de
temps d'arrêt infini. S'il énonce H16, la reclasser comme déjà connue.
S'il n'énonce qu'une inégalité ou un compte, H16 reste PRIOR ART
UNVERIFIED hors des textes lus. Si le PDF n'est pas obtenu, le
consigner et ne pas en deviner le contenu. Ne pas ouvrir un autre
survey, ni le chapitre AMS déjà manquant, ni le nœud 9. Ne pas rouvrir
B29, X64, X65, X66, Garcia–Tal, ni le texte de 2003 pour y relire les
mêmes phrases. Ne pas ouvrir ce cycle avant la relecture indépendante
du présent cycle.
