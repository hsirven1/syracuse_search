# Cycle 024 — Le §2.7 du Monthly 1985 énonce l'inégalité, pas H16

Date : 3 décembre 2026. Axe **B**.
Branche : `research/memory`. Script : [`../checks/cycle024_monthly_facsimile.py`](../checks/cycle024_monthly_facsimile.py).

**Verdict.** La revue `6161460326` confirme X67 et la correction du
cycle 023. Aucune correction. Le fac-similé de Lagarias, *Amer. Math.
Monthly* 92 (1985), 3–23, est obtenu. Le §2.7, pages imprimées 15–16,
énonce (2.30), l'inégalité (2.31) et le compte (2.32). Il n'énonce pas
\(\liminf\log_2(n_t+1)/t=0\). H16 reste ouverte. Son antériorité hors
des textes lus reste PRIOR ART UNVERIFIED. B29 est inchangé. La revue
`6161663171` confirme cette lecture et B29. Le domaine de (2.32) est
précisé au §6 : le test signé rend \(U_D\) vide si la trajectoire tend
vers \(-\infty\) (X68). La revue `6161861879` confirme X68. Le
commentaire du script nommait la majoration ; le test est
l'infériorité stricte (§7).

## 0. Revue traitée et fenêtre

La revue `6161460326` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `8587042270bf55e7d074bd23967fc1cd2d9092b7`, tête de la PR #27
au moment de cette relecture. Elle confirme X67, les valeurs
\(59,70,4616\) pour \(T\) et \(96,111,9232\) pour \(C\), et la phrase
\(\sigma_\infty=h=\infty\). Elle confirme aussi que B29 ne fixe pas la
valeur du liminf. Elle ne demande aucune correction du cycle 023. Ce
cycle n'est pas réécrit pour cette confirmation.

La revue dit avoir consulté la p. 60 du chapitre AMS. Ce fichier n'est
pas ouvert ici. Les pp. 57–78 restent non lues. Cette suggestion ne
reclasse pas H16.

Ce cycle commence le 3 décembre 2026. Le cycle 023, commit `da8b0ba`,
est du même jour à 00:12:39 UTC. Il est le seul cycle encore dans la
fenêtre de vingt-quatre heures. Celui-ci est le second. Le correctif
`8587042` n'est pas un cycle. La fenêtre ne bloque pas ce cycle. Elle
ne lève pas l'attente de relecture du cycle suivant.

## 1. Porte d'antériorité

**Candidat.** Le paragraphe du fac-similé de 1985 qui borne les
trajectoires divergentes, ou qui affiche le compte des entiers de
temps d'arrêt infini, énonce déjà, pour une trajectoire divergente de
\(T\),
\[
\liminf_{t\to\infty}\frac{\log_2(n_t+1)}{t}=0.
\]

**Obstacle.** H16 est cette égalité. B29 l'identifie au cas d'égalité
de (2.31). Le nœud 9 et le PDF anglais de 2003 ne l'énoncent pas.

**Intérêt.** Si le fac-similé l'énonce, H16 est déjà connue. S'il
n'énonce qu'une inégalité ou un compte, l'égalité reste un obstacle
ouvert, sans qu'une preuve soit lancée dans ce cycle.

**Résultat le plus proche.** (2.31) et (2.32), déjà lues sur le texte
Organics de 1996. X64 sépare un majorant de comptage de H16.

**Écart.** Le fac-similé est l'impression de 1985. Le nœud 9 est la
version de 1996. L'un ne tient pas lieu de l'autre tant que les
formules n'ont pas été lues sur le scan.

**Classification.** Pour le §2.7 lu ci-dessous : l'inégalité et le
compte sont les mêmes énoncés que ceux du nœud 9. Ce n'est pas un
théorème nouveau. L'égalité H16 n'y figure pas. Hors des textes lus,
PRIOR ART UNVERIFIED. Confiance élevée sur le §2.7, nulle sur les
pages non lues.

**Décision.** NO-GO pour reclasser H16 comme déjà connue. NO-GO pour
prouver l'égalité dans ce cycle. NO-GO pour ouvrir un autre survey.

## 2. Ce qui a été obtenu

L'URL citée par les revues `6095335839` et `6095375601` est
`https://web.williams.edu/Mathematics/sjmiller/public_html/1/addcomments/Lagarias_3x%2B1AndItsGeneralizations.pdf`.
Un téléchargement direct a reçu une page Cloudflare, statut 403. Le
fichier a ensuite été obtenu : statut 200, type `application/pdf`,
2 188 527 octets. SHA-256
`f0030a27524cddd15dba19a7978798e4b0e1cd38e3ad69ba196a59b84534ee1a`.
PDF 1.6, 21 pages, générateur JSTOR, sans couche texte. Il n'est pas
redistribué.

La page 1 du fichier est la page imprimée 3. Le titre est « The
\(3x+1\) Problem and its Generalizations », Jeffrey C. Lagarias. Les
pages imprimées 15 et 16 sont les pages 13 et 14 du fichier. Leurs
en-têtes portent 1985, le titre de l'article, et le nom de Lagarias.

La carte du §2.7 est celle de (2.1), lue sur la page imprimée 4 :
\[
T(n)=\begin{cases}(3n+1)/2 & \text{si }n\equiv 1\pmod 2,\\ n/2 & \text{si }n\equiv 0\pmod 2.\end{cases}
\]
C'est la carte raccourcie du dépôt. Les phrases situées entre (2.1) et
le §2.7 ne sont pas adoptées. Le théorème F est cité par le §2.7 ; son
énoncé, au §2.4, n'est pas ouvert. Le §2.8 n'est pas adopté : il
commence juste après la dernière phrase du §2.7.

## 3. Le paragraphe divergent

Le §2.7 s'intitule « Do divergent trajectories exist? ». Il énonce la
conjecture des trajectoires divergentes : aucun entier \(n_0\) ne
satisfait
\[
(2.30)\qquad \lim_{k\to\infty}\lvert T^{(k)}(n_0)\rvert=\infty.
\]
S'il en existe une, elle n'est pas équirépartie modulo 2. La définition
imprimée est
\[
N^*(k)=\lvert\{j:j\le k\text{ et }T^{(j)}(n_0)\equiv 1\pmod 2\}\rvert,
\]
et (2.30) implique
\[
(2.31)\qquad \liminf_{k\to\infty}\frac{N^*(k)}{k}\ge(\log_2 3)^{-1}\approx .63097.
\]
Le symbole est \(\ge\), pas \(=\). La constante imprimée n'est pas
recalculée.

Pour une trajectoire \(D=\{T^{(k)}(n_0):k\ge 1\}\), la définition
imprimée est
\[
U_D=\{n:n\in D\text{ et }T^{(k)}(n)>n\text{ pour tout }k\ge 1\}.
\]
L'inégalité est signée. (2.30) porte, elle, sur la valeur absolue. Si
la trajectoire tend vers \(-\infty\), ce test rend \(U_D\) vide, et le
compte est à introduire pour une trajectoire divergente positive
(X68, §6). Le paragraphe dit que \(\sigma(n)=\infty\) pour tout
\(n\in U_D\), puis que le théorème F implique
\[
(2.32)\qquad \lvert\{n\in U_D:n\le x\}\rvert\le c_1 x^{1-\eta},
\]
avec \(\eta\approx .05004\). Ce chiffre n'est pas recalculé, et
l'énoncé du théorème F n'est pas lu. La phrase qui suit dit que les
éléments d'une trajectoire divergente ne peuvent pas tendre vers
l'infini « trop lentement ». Elle ne nomme pas
\(\log_2(n_t+1)/t\).

Aucune de ces formules n'est H16. (2.31) est l'inégalité déjà notée
au cycle 022. (2.32) est un compte, déjà séparé de l'égalité par X64.
La glose anglaise est du même type que celle du PDF de 2003, déjà
écartée au cycle 023.

## 4. Statut

H16 reste INCONCLUSIVE. Le §2.7 du fac-similé est maintenant lu : il
ne contient pas l'égalité. Le chapitre AMS de 2010 reste non lu.
Aucune trajectoire divergente positive n'est exclue. B29 est inchangé.
X67 est inchangé. Le domaine de (2.32) est corrigé au §6 (X68).

Le contrôle donne 8 lignes `PASS`. Il ne lit pas le PDF. Il vérifie
que \((\log_2 3)^{-1}\) est dans \((1/2,2/3)\), par \(3<4\) et
\(9>8\), que (2.1) est la carte du dépôt, que \(U_D\) est vide sur
une suite qui tend vers \(-\infty\) et sur le cycle \(-5\), que
l'indice de l'inversion n'est pas le rang temporel, et que les orbites
de \(1\) à \(64\) atteignent \(1\) avec \(U_D\) vide.

## 5. Question suivante

Les cycles 022, 023 et 024 ont comparé H16 aux affichages de (2.31) et
(2.32). Cette comparaison s'arrête. Le chapitre AMS 2010, pp. 57–78,
reste non lu. Cette lacune maintient PRIOR ART UNVERIFIED hors des
textes lus. Elle ne devient pas le cycle suivant, et elle ne fait pas
deviner la p. 60.

Prochaine question, axe **A**, non entamée. Everett, *Adv. Math.* 25
(1977), 42–45, est encore marqué [S]. Lire seulement l'énoncé du
théorème de temps d'arrêt presque sûr. S'il dit seulement que presque
tout entier a un temps d'arrêt fini, classer cet énoncé ALREADY KNOWN
comme théorème de densité du même type, NO-GO, et ne pas le
redémontrer. S'il donne une borne \(\sigma(n)=O(\log n)\) sur un
ensemble de densité 1, ou une contrainte sur toute trajectoire
divergente, copier les hypothèses et le quantificateur. Si le PDF
n'est pas obtenu, le consigner et ne pas en deviner le contenu. Ne pas
ouvrir Terras au-delà du théorème 1.2 déjà lu. Ne pas rouvrir H16, le
§2.7, le nœud 9, le PDF de 2003, le chapitre AMS, B29, X64, ni le
domaine de (2.32) corrigé au §6.

Ne pas ouvrir ce cycle avant la relecture indépendante du présent
correctif.

## 6. Revue `6161663171`

La revue `6161663171` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `043a497ba65e7b79dcd3955c67dee5882e961217`, tête de la PR #27
au moment de cette relecture. Elle confirme la lecture de (2.1), de
(2.30) et de (2.31), ainsi que l'équivalence B29. L'identité
\[
\liminf_{t\to\infty}\frac{\log_2(n_t+1)}{t}
=(\log_2 3)\liminf_{k\to\infty}\frac{N^*(k)}{k}-1
\]
est celle du cycle 022 §3 : \(\delta=\log_2 3\), \(\beta=\delta-1\) et
\(N^*(k)=O(k+1)\). (2.31) reste le sens \(\ge\), donc
\(\liminf\log_2(n_t+1)/t\ge 0\), déjà dans B6. H16 reste ouverte.

La revue dit avoir lu l'énoncé du théorème F au §2.4 du fac-similé, et
la p. 60 du chapitre AMS. Un accès direct au fac-similé renvoie 403.
Ces deux textes ne sont pas rouverts. Leur contenu n'est pas adopté.
Le §2.4 reste non lu. La p. 60 reste non lue.

Correction (X68). Le §3 introduisait (2.32) pour une trajectoire
divergente au sens de (2.30). Cette limite porte sur la valeur
absolue. Le test imprimé est l'inégalité signée
\(T^{(k)}(n)>n\). Si \(T^{(k)}(n_0)\to-\infty\), alors pour chaque
terme \(n\in D\) il existe un entier \(k\ge 1\) tel que
\(T^{(k)}(n)<n\). Donc \(U_D\) est vide, le membre de gauche de
(2.32) vaut \(0\), et ce compte ne borne pas la vitesse. Le témoin
\(a_t=-t\) a déjà son successeur plus petit. Le témoin
\(-5,-4,-10,-11,\ldots\) montre que l'itéré plus petit n'est pas
forcément le suivant : \(-4>-5\), puis \(-10<-5\). Le cycle
\(-5\to-7\to-10\to-5\) a le même ensemble vide. Ce n'est pas une
trajectoire divergente.

Sur une orbite positive non bornée, l'injectivité et
\(n_t\to+\infty\) sont déjà celles de B24 et de B29 : une répétition
rendrait la queue périodique, et une infinité de retours dans un
intervalle fini répéterait une valeur. Pour chaque rang \(t\ge 1\),
la queue \(\{n_s:s\ge t\}\) possède un minimum, atteint en un plus
petit rang \(s\ge t\). L'injectivité le rend strict :
\(n_{s+k}>n_s\) pour tout \(k\ge 1\), donc \(n_s\in U_D\). En
recommençant après \(s\), on obtient une suite infinie de valeurs
strictement croissantes. Ce sont les minima stricts des queues.

Soit \(u_j\) la \(j\)-ième de ces valeurs en ordre croissant. Si
\(c_1>0\), \(\eta<1\) et si (2.32) vaut en \(x=u_j\), alors
\(j\le c_1 u_j^{1-\eta}\), donc
\(u_j\ge(j/c_1)^{1/(1-\eta)}\). L'entier \(j\) compte ces minima. Ce
n'est pas leur rang temporel. Dans la suite qui vaut \(100\) jusqu'au
rang \(30\), vaut \(3\) au rang \(31\), puis vaut \(t\), le premier
minimum strict est \(3\). Son ordre est \(1\) et son rang est \(31\).
Pour \(c_1=1\) et \(\eta=0\), l'inversion demande \(3\ge 1\). La
lecture par le rang demanderait \(3\ge 31\).

Une orbite positive qui atteint \(1\) a aussi \(U_D\) vide. Le cycle
\(1\to 2\to 1\) renvoie, au plus tard au second itéré de \(1\), un
terme qui n'est pas strictement plus grand, et tout terme \(>1\) a
\(1\) plus loin. Le relevé \(1\le n\le 64\) atteint \(1\) et donne
cet ensemble vide. Ce relevé n'est pas la preuve : la preuve est le
retour \(1\to 2\to 1\).

Ce domaine ne change pas B29 et ne met pas l'égalité dans le §2.7.
Aucune trajectoire divergente positive n'est exclue. Le chiffre
\(\eta\approx .05004\) n'est pas recalculé. Le cycle 025 n'est pas
ouvert. La question suivante reste l'énoncé d'Everett 1977.

## 7. Revue `6161861879`

La revue `6161861879` porte le marqueur `SYRACUSE_INDEPENDENT_REVIEW`
et le SHA `cc8966fbab7fc071b0ca56803d5359dc70fabd89`, tête de la PR #27
au moment de cette relecture. Elle confirme X68, le domaine signé de
\(U_D\) et l'inversion de (2.32) par l'ordre des minima. H16 reste
ouverte. (2.31) reste le sens \(\ge\). L'identité du cycle 022 §3 est
inchangée. B29 est inchangé. La preuve du théorème F n'est pas
auditée ici non plus.

La revue dit avoir lu, dans le fac-similé, que (2.32) compte \(U_D\)
et que le théorème F porte sur les entiers positifs de temps d'arrêt
infini. Un accès direct au même URL renvoie 403. Le §2.4 n'est pas
rouvert. L'énoncé du théorème F n'est pas adopté. Le §2.7 déjà lu
reste la source de (2.32).

Correction de formulation. `_has_strict_future_min` calcule
`later > value` : le terme est strictement inférieur à tous les
termes suivants. La docstring et le commentaire du cycle \(-5\)
disaient qu'il majore strictement sa queue. Sur \(-5,-7,-10\), les
deux prédicats sont faux, donc l'ancienne phrase était vraie et
nommait l'autre comparaison. Le témoin \((1,2,2,2,\ldots)\) les
sépare : \(1\) est strictement inférieur à toute la queue, et \(2\)
n'est pas strictement plus petit que \(1\). Le sens du code n'est pas
changé.

La revue donne aussi une suite injective, avec un exposant
strictement dans \(\eta<1\). Pour \(1\le t\le 30\), \(a_t=100+2t\),
puis \(a_{30+j}=2j^2+1\). La tête vaut \(102,104,\ldots,160\) : elle
est paire et croît de \(2\). La queue est impaire, car
\(2j^2+1-2j^2=1\), et
\[
\bigl(2(j+1)^2+1\bigr)-(2j^2+1)=4j+2.
\]
Les deux coefficients de \(4j+2\) sont positifs, donc la queue est
strictement croissante pour \(j\ge 0\). La suite est injective et
tend vers \(+\infty\). Elle n'est pas une orbite :
\(T(102)=51\neq 104\). Chaque terme de tête est plus grand que
\(a_{31}=3\), donc disqualifié. Les minima stricts de queue sont
\(u_j=2j^2+1\). Si \(2j^2+1\le x\) et \(x\ge 1\), alors
\(j^2\le(x-1)/2\). L'inégalité \((x-1)/2\le x\) équivaut à \(x\ge-1\).
Donc \(j^2\le x\), et le nombre de ces minima jusqu'à \(x\) est au
plus \(\sqrt x\). La borne de type (2.32) vaut avec \(c_1=1\) et
\(\eta=1/2\). L'inversion donne \(u_j\ge j^2\). Pour \(j=1\),
\(3\ge 1\). Remplacer cet ordre par le rang \(31\) donnerait
\(3\ge 31^2\). Le contrôle \(1\le x\le 10000\) reproduit celui de la
revue. Il n'est pas la comparaison ci-dessus. Le témoin du §6, qui
répète \(100\) et prend \(\eta=0\), reste une séparation de l'ordre et
du rang. X68 est inchangé. Aucune trajectoire divergente positive
n'est exclue.

Le script donne 10 lignes `PASS`. Le cycle 025 n'est pas ouvert. La
question suivante reste l'énoncé d'Everett 1977.
