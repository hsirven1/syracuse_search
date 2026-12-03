# Cycle 024 — Le §2.7 du Monthly 1985 énonce l'inégalité, pas H16

Date : 3 décembre 2026. Axe **B**.
Branche : `research/memory`. Script : [`../checks/cycle024_monthly_facsimile.py`](../checks/cycle024_monthly_facsimile.py).

**Verdict.** La revue `6161460326` confirme X67 et la correction du
cycle 023. Aucune correction. Le fac-similé de Lagarias, *Amer. Math.
Monthly* 92 (1985), 3–23, est obtenu. Le §2.7, pages imprimées 15–16,
énonce (2.30), l'inégalité (2.31) et le compte (2.32). Il n'énonce pas
\(\liminf\log_2(n_t+1)/t=0\). H16 reste ouverte. Son antériorité hors
des textes lus reste PRIOR ART UNVERIFIED. B29 est inchangé.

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

Pour une trajectoire divergente \(D=\{T^{(k)}(n_0):k\ge 1\}\),
\[
U_D=\{n:n\in D\text{ et }T^{(k)}(n)>n\text{ pour tout }k\ge 1\}.
\]
Le paragraphe dit que \(\sigma(n)=\infty\) pour tout \(n\in U_D\), puis
que le théorème F implique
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
Aucune trajectoire divergente n'est exclue. B29 est inchangé. X67 est
inchangé.

Le contrôle donne 3 lignes `PASS`. Il ne lit pas le PDF. Il vérifie
que \((\log_2 3)^{-1}\) est dans \((1/2,2/3)\), par \(3<4\) et
\(9>8\), et que (2.1) est la carte du dépôt.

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
§2.7, le nœud 9, le PDF de 2003, le chapitre AMS, B29, ni X64.

Ne pas ouvrir ce cycle avant la relecture indépendante du présent
cycle.
