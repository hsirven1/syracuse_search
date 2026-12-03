# Agenda de recherche (priorisé)

Revues déjà traitées : [reviews.md](reviews.md). Ne pas reprendre un identifiant qui y figure.

La **première entrée numérotée** est la prochaine question à traiter, sauf si le blocage ci-dessous est encore ouvert. Un cycle = une expérience ciblée :
énoncé réfutable → contre-exemple (symbolique d'abord, calcul exact borné ensuite) → preuve ou
réfutation → comparaison à la littérature → `cycles/cycle-NNN.md`. Axes : **A** fonctions de descente,
certificats de terminaison ; **B** intégralité réel ↔ 2-adique ; **C** opérateurs de transfert,
analyse complexe, spectral. Mémoire : [proved](proved.md) · [hypotheses](hypotheses.md) ·
[counterexamples](counterexamples.md) · [prior_art](prior_art.md) · [abandoned](abandoned.md) · [cycles](cycles/).

## Blocage
La revue `6163715494` est intégrée. Elle confirme le total de
\(8065\) couples \((n,t)\) par signe. Le registre attribuait ce
total à chacun des \(128\) départs. Pour un départ, le nombre est
\(64-v_2(|n|)\), entre \(57\) et \(64\). B38, X81, B39 et X82 sont
inchangés. Le cycle 032 n'est pas ouvert tant que ce correctif de
quantificateur n'est pas relu de façon indépendante.

## 1. [C] Matthews–Watts 1984 — PROCHAINE QUESTION (cycle 032), non entamée
Lire seulement l'énoncé du théorème de Matthews et Watts, *Acta
Arith.* 43 (1984), que l'entrée 123 résume par une limite géométrique
sous équirépartition. Pour la carte du dépôt, l'annotation déjà lue
donne le produit des pentes \(3<4\). Si le théorème, lu sur le PDF, ne
donne pour cette carte que l'incompatibilité déjà écrite en B6,
classer cet énoncé ALREADY KNOWN et ne pas le redémontrer. Si le PDF
n'est pas obtenu, écrire PRIOR ART UNVERIFIED et ne pas deviner. Ne
pas rouvrir l'entrée 123 du fichier déjà empreinté pour y relire la
même annotation. Ne pas ajouter un coefficient de valuation à
\(\log_2(n+1)\), ni une fonction du couple déjà fermée par B39.
Ne pas lire X82 comme une contrainte. Ne pas ouvrir ce cycle avant
la relecture du correctif de quantificateur de la revue `6163715494`.
Ne pas rouvrir B17, B18, B19, Chang, H16, le §6,
`math/0309224` pour la même phrase, le PDF de 1999, Terras, Tao,
Korec, Everett, Steiner, Chamberland, Garcia–Tal, ni la série réelle
de B37.

## 2. [B, long terme] (C) densité orbitale positive (H1)
Pas d'attaque directe sans mécanisme nouveau. Réductions connues : pente $>1/\beta$ ⇔ (C) ;
(H) ⇒ (C) uniforme, désormais prouvé (B6), avec $\eta_N\ge1/(A+1)$. (H) elle-même est la
conjecture majeure H2 : ne pas la reprendre comme petit lemme.

## 3. [Validation] Relecture humaine du scan VW 1989, pp. 200–201
Confirmer la transcription de `prior_art.md` (ambiguïté typographique `l`/`1`). Faible coût ; consolide B2.

## Historique
- Correctif du cycle 031 (3 déc. 2026, revue `6163715494`) : le
  total de \(8065\) couples \((n,t)\) par signe est confirmé. Pour
  un départ de valuation \(k\), ce départ en compte \(64-k\). Un
  départ impair en compte \(64\), et \(n=\pm 128\) en compte \(57\).
  La somme des valuations est \(127\). Le registre disait \(8065\)
  pour chacun des \(128\) départs. Cette lecture est retirée. B38,
  X81, B39 et X82 sont inchangés. Chang et Bell–Lagarias ne sont pas
  ouverts. Aucune trajectoire n'est exclue. Le script donne 14 lignes
  `PASS`. Le cycle 032 n'est pas ouvert.
  [cycle-031](cycles/cycle-031.md)
- Correctif du cycle 031 (3 déc. 2026, revue `6163681321`) : B38,
  X81, B39 et X82 sont confirmés. Aucune correction de ces énoncés.
  Les coefficients \(5\), \(1\) et \(3\) ont pour somme \(9\). Un
  même pas de \(9+128s\) augmente les deux hauteurs. La somme
  3-adique porte sur les états impairs. Le message du certificat
  disait \(8065\) départs. Chaque signe a \(128\) départs, et
  \(8065\) est le nombre de couples \((n,t)\) qui suivent un pas
  impair. Les préfixes pairs ont pour somme
  \(\sum_{k\ge 1}\lfloor 128/2^k\rfloor=127\), et
  \(128\times 64-127=8065\). Chang et Bell–Lagarias ne sont pas
  ouverts. L'antériorité de B39 reste non vérifiée au-delà des
  pages déjà lues. Aucune trajectoire n'est exclue. Le script
  donne 14 lignes `PASS`. Le cycle 032 n'est pas ouvert.
  [cycle-031](cycles/cycle-031.md)
- Correctif du cycle 031 (3 déc. 2026, revue `6163618686`) : B38,
  X81, B39 et X82 sont confirmés. Les coefficients \(5\), \(1\) et
  \(3\) ont pour somme \(9\), donc le maximum des trois écarts vaut
  au moins \(\log_2(9/5)/3\). Sur \(9+128s\), le produit des trois
  minima de hauteur dépasse \(27/16\), et un même pas augmente les
  deux fonctions de plus de \(\log_2(27/16)/3\). Pour \(9+64s\), le
  couple terminal est \((1,2)\) exactement lorsque \(s\) est pair ;
  \(73\mapsto 125\) a le couple \((1,3)\). La somme de X82 porte sur
  les indices \(j\) tels que \(n_j\) est impair. Pour \(n=3\), \(t=1\),
  l'indice est \(j=0\) et \(P_1=10/9\). Pour \(n\neq 0\) et
  \(O(t)\ge 1\), \(v_3(P_t)=-O(t)-v_3(n)\) et \(v_3(nP_t)=-O(t)\).
  Toute orbite entière non nulle a une infinité de pas impairs, donc
  \(|P_t|_3\to\infty\). À \(n=0\), \(P_t=1\). B37 réel est inchangé.
  Chang et Bell–Lagarias ne sont pas ouverts. L'antériorité de B39
  reste non vérifiée au-delà des pages déjà lues. Aucune trajectoire
  n'est exclue. Le script donne 14 lignes `PASS`. Le cycle 032 n'est
  pas ouvert.
  [cycle-031](cycles/cycle-031.md)
- Correctif du cycle 031 (3 déc. 2026, revue `6163549846`) : B38 et
  X81 sont confirmés. La combinaison
  \(5\Delta_7+\Delta_3+3\Delta_9=3\log_2(9/5)\) donne le même
  certificat, et le maximum des trois écarts vaut au moins
  \(\log_2(9/5)/3\). Toute fonction réelle du couple
  \((v_2(n+1),v_2(3n+1))\) augmente sur \(9\to 7\to 11\to 17\), et
  sur la famille \(9+128s\) (B39). La progression \(9+64s\) échoue
  dès \(s=1\). Le produit de B37 ne tend pas vers \(0\) dans
  \(\mathbb Q_3\) (X82) : \(v_3(P_t)\le -O(t)\), et
  \(v_3(nP_t)=-O(t)\) dès le premier pas impair. Pour \(n=1\),
  \(P_{2s}=(4/3)^s\). B37 réel est inchangé. Chang et Bell–Lagarias
  ne sont pas ouverts. L'antériorité de B39 au-delà des pages déjà
  lues reste non vérifiée. Aucune trajectoire n'est exclue. Le
  script donne 12 lignes `PASS`. Le cycle 032 n'est pas ouvert.
  [cycle-031](cycles/cycle-031.md)
- Cycle 031 (3 déc. 2026) : la revue `6163458428` confirme B37, X78,
  X79 et X80. Aucune correction de ces énoncés. La caractérisation
  des départs négatifs n'est pas adoptée. Aucun couple \((c,d)\) ne
  fait décroître \(V(n)=\log_2(n+1)+c\,v_2(n+1)+d\,v_2(3n+1)\) à
  chaque pas de \(U\) (B38, X81). Sur \(7\to 11\), le second
  coefficient s'annule. L'incompatibilité est \(9>5\). Même
  obstruction que B17. Le script donne 6 lignes `PASS`. Le cycle 032
  n'est pas ouvert.
  [cycle-031](cycles/cycle-031.md)
- Correctif du cycle 030 (3 déc. 2026, revue `6163388037`) : B37 et
  la récurrence signée sont confirmés pour \(n>0\). Pour \(n\le 0\),
  la série réelle converge (X80). À \(n=-1\), \(A_t=-(2/3)^t\) et
  \(\Phi_t\to -1\) sur une orbite bornée. À \(n=0\), la série est
  nulle. Sur \(\{1,2\}\), \(R(t)/t\to\tfrac12\log_2(4/3)\) et cette
  limite annule exactement \(\tfrac12\log_2 3-1\) (X78). Le rapport
  de croissance tend vers \(0\). La comparaison \(4^5>2\cdot 3^5\) ne
  donne que \(R(10m)>m\). L'incompatibilité de l'équirépartition avec
  une orbite positive non bornée reste B6. Le PDF de 1999 n'est pas
  obtenu. Le script donne 8 lignes `PASS`. Le cycle 031 n'est pas
  ouvert.
  [cycle-030](cycles/cycle-030.md)
- Correctif du cycle 030 (3 déc. 2026, revue `6163338099`) : le
  produit et la dichotomie B37 sont confirmés. À \(n=0\), les restes
  sont nuls et leur rapport n'est pas défini (X79). La récurrence
  multiplicative et le produit avec le facteur initial restent. Une
  limite strictement négative forcerait \(n_t+1\to 0\), donc
  \(n_t\to -1\), et non \(n_t\to 0\) (X78). Le cycle \(\{1,2\}\)
  sépare \(E(t)/t\to 1/2\) de \(R(t)/t\to 0\). Le PDF de 1999 n'est
  pas obtenu. L'équivalence conditionnelle de domaine errant n'est
  pas adoptée. Le script donne 7 lignes `PASS`. Le cycle 031 n'est
  pas ouvert.
  [cycle-030](cycles/cycle-030.md)
- Cycle 030 (3 déc. 2026) : la revue `6163139743` confirme B36.
  Aucune correction de l'identité. Le produit des restes est celui de
  la revue. La série réelle d'une orbite positive converge si et
  seulement si l'orbite est non bornée, et la limite est alors
  strictement négative (B37). C'est l'existence d'une orbite non
  bornée, pas une exclusion. La limite \(\tfrac12\log_2 3-1\) vient de
  B6, pas de B35. Le PDF de Letherman–Schleicher–Wood n'est pas obtenu.
  L'entrée 115 n'est pas adoptée. H16 reste ouverte. Le script donne
  6 lignes `PASS`. Le cycle 031 n'est pas ouvert.
  [cycle-030](cycles/cycle-030.md)
- Cycle 029 (3 déc. 2026) : la revue `6163035843` confirme B35, les
  congruences (15)–(16) et X77. Aucune correction de ces énoncés.
  L'identité \(n-\Phi_t=2^t n_t/3^{O(t)}\) est B36. La somme 2-adique
  du mot de parité d'un entier positif est cet entier. Le PDF
  `math/0309224`, même empreinte, n'énonce pas H16. H16 reste une
  conséquence annoncée, à preuve non vérifiée. Le script donne 5
  lignes `PASS`. Le cycle 030 n'est pas ouvert.
  [cycle-029](cycles/cycle-029.md)
- Correctif du cycle 028 (3 déc. 2026, revue `6162974590`) : B35,
  X76, le théorème 5 de Dubickas et B34 sont confirmés.
  \(N^*(k)-O(k)\) vaut \(0\) ou \(1\). (15) et (16) définissent
  \(\Phi(v)\) : après un préfixe de longueur \(\ell\), la queue est
  divisible par \(2^\ell\). La phrase qui suit (15), reprise au §6,
  déduit l'apériodicité 2-adique de l'irrationalité réelle. Cette
  inférence générale est fausse (X77). Pour \(j=2\), \(b_2=-4/9\).
  Elle ne réfute pas le théorème 1. H16 reste une conséquence
  annoncée, à preuve non vérifiée. Le script donne 14 lignes `PASS`.
  Le cycle 029 n'est pas ouvert.
  [cycle-028](cycles/cycle-028.md)
- Correctif du cycle 028 (3 déc. 2026, revue `6162901975`) : B34 est
  confirmé. \(T(3)=5\neq 4\) ne teste pas \(2^t-1\) (X76) : le
  successeur de \(3\) dans cette suite est \(7\). Le théorème 5 de
  Dubickas, lu, borne la complexité des facteurs pour tout \(n\) assez
  grand. L'équation (14) de López–Stoll, lue, annonce la densité
  \(\ln 2/\ln 3\). Sur une orbite positive non bornée, elle est H16
  (B35). La preuve du §6 n'est pas adoptée. H16 reste une conséquence
  annoncée, à preuve non vérifiée. Le script donne 11 lignes `PASS`.
  Le cycle 029 n'est pas ouvert.
  [cycle-028](cycles/cycle-028.md)
- Cycle 028 (3 déc. 2026) : la revue `6162790612` confirme B33, le
  résidu \(-5\), le temps fini \(q+1\) et X75. Aucune correction de
  ces énoncés. La finitude de \(t\) pour tout impair \(n>1\) équivaut
  à l'atteinte de \(1\) (B34) et n'est pas démontrée. Aucune phrase
  déjà extraite n'énonce H16. PRIOR ART UNVERIFIED. Aucune preuve
  n'est tentée. Le théorème 1.2 de Terras et le §1.2 de Simons–de
  Weger ne sont pas rouverts. Le script donne 9 lignes `PASS`. Le
  cycle 029 n'est pas ouvert.
  [cycle-028](cycles/cycle-028.md)
- Correctif du cycle 027 (3 déc. 2026, revue `6162683641`) : le
  relèvement, le cas \(n\equiv 1\pmod 4\) et le segment de B15 sont
  confirmés. La convention \(t=+\infty\) est reprise dans B33. Les
  \(q\) départs congrus à \(11\) modulo \(16\) sont la classe
  \(n\equiv -5\pmod{2^{3q+1}}\). Si
  \(3^{2q+1}u\equiv 7\pmod{2^{q+2}}\) et \(n=2^{3q+1}u-5\), alors
  \(t(n)=q+1\). La borne uniforme est fausse parmi les temps finis
  (X75). La finitude pour tout impair \(n>1\) reste ouverte. Le
  théorème 1.2 de Terras n'est pas rouvert. DIRECT COROLLARY.
  Aucune trajectoire hors du cylindre n'est exclue. Le script donne
  10 lignes `PASS`. Le cycle 028 n'est pas ouvert.
  [cycle-027](cycles/cycle-027.md)
- Cycle 027 (3 déc. 2026) : la revue `6162585788` confirme B32 et
  X74. Aucune correction. L'argument proposé pour l'exposant \(\ell\)
  n'est pas adopté. Le nombre de circuits avant la première descente
  n'est pas borné (B33, X75). Sur \(n\equiv 1\pmod 4\), \(n>1\), ce
  nombre vaut \(1\). Sur \(n\equiv 11\pmod{16}\), il dépasse tout
  entier. La famille est le glissement des \(n\equiv 3\pmod 4\), du
  même type qu'A3. DIRECT COROLLARY. Aucune formule close. Aucune
  trajectoire hors du cylindre n'est exclue. Le script donne 6 lignes
  `PASS`. Le cycle 028 n'est pas ouvert.
  [cycle-027](cycles/cycle-027.md)
- Correctif du cycle 026 (3 déc. 2026, revue `6162489706`) : l'identité
  \(T^j(n)+1=3^j 2^{k-j}h\), le premier terme pair \(3^k h-1\) et la
  réciproque de \((2^{k+\ell}-3^k)h=2^\ell-1\) sont confirmés. X74
  réserve le contre-exemple à l'inégalité (3). Pour \((2,3)\), le
  reste est \(2\) ; pour \((3,5)\), le reste est \(5\). Ces paires ne
  donnent pas d'entier \(h>0\). L'exposant \(k\) vient de la montée.
  Le cas \(m=1\) du théorème 3(b) reste le renvoi à Steiner et n'est
  pas adopté. Le lemme 15, appliqué au même circuit lu sur la période
  \(2p\), exclut toute autre solution positive de l'équation d'exposant
  \(k\). La borne \(x_{\min}\ge 5\cdot 2^{60}\) n'est pas refaite.
  L'équation d'exposant \(\ell\) n'est pas décidée. Aucune trajectoire
  non bornée n'est exclue. Le script donne 15 lignes `PASS`. Le cycle
  027 n'est pas ouvert.
  [cycle-026](cycles/cycle-026.md)
- Correctif du cycle 026 (3 déc. 2026, revue `6162397042`) : l'équation
  de fermeture d'exposant \(k\) est confirmée. Pour un impair positif,
  le premier terme pair est \(m=3^k h-1\), et \(S(n)=n\) équivaut à
  \((2^{k+\ell}-3^k)h=2^\ell-1\). L'inégalité (3) est nécessaire et ne
  fournit pas \(h\) sans la divisibilité. \(S(1)=1\) code \(1\to 2\to 1\).
  L'orbite de \(7\) est \(7,11,17,26,13\), avec \(S(7)=13\) (X73).
  Remplacer \(k\) par \(\ell\) dans (3) échoue en \((2,3)\) et en
  \((3,5)\) (X74). Le théorème 3(b) de la version 1.44 inclut \(m=1\)
  par la citation de Steiner ; les lemmes 15, 17 et 18(a) partent de
  \(m\ge 2\). Ce report n'est pas adopté. La recherche jusqu'à \(1024\)
  ne prouve pas l'unicité. Aucune trajectoire non bornée n'est exclue.
  Le script donne 13 lignes `PASS`. Le cycle 027 n'est pas ouvert.
  [cycle-026](cycles/cycle-026.md)
- Cycle 026 (3 déc. 2026) : la revue `6162283402` confirme B31, X71
  et X72. Aucune correction. Les deux précisions proposées ne sont
  pas adoptées. Le théorème 4 de Steiner, lu sur le scan, dit que la
  seule solution positive de (2) est \(k=\ell=h=1\). La phrase finale
  dit qu'aucun circuit sous \(f\) n'est un cycle. ALREADY KNOWN.
  NO-GO pour le redémontrer. \(f(1)=1\) n'est pas \(T(1)=2\) (X73).
  Aucune trajectoire non bornée n'est exclue. Le cycle 027 n'est pas
  ouvert.
  [cycle-026](cycles/cycle-026.md)
- Correctif du cycle 025 (3 déc. 2026, revue `6162233244`) : B31 et
  la constante \(49\) sont confirmés. Les résumés disent une première
  descente au plus tard au rang \(N\). Pour \(m=2\), \(N=2\) et
  \(X=1\), \(10<12\) et \(T^2(2)=2\) (X71). Sur l'ensemble couvert,
  \(\sigma(5)=2\le 3\) et le premier \(1\) est au rang \(4\) (X72).
  Le témoin \(7\) reste hors de cet ensemble. Le majorant de Hoeffding
  énoncé par la revue n'est pas substitué à \(49\). Le script donne
  18 lignes `PASS`. Le cycle 026 n'est pas ouvert.
  [cycle-025](cycles/cycle-025.md)
- Correctif du cycle 025 (3 déc. 2026, revue `6162138787`) : B30 est
  confirmé. \(\sigma(1)=\infty\), les pairs descendent en un pas,
  \(\sigma(4a+1)=2\) pour \(a\ge 1\), et \(\sigma(3)=4\). B31 adopte
  la descente dyadique : le nombre d'exceptions à
  \(\sigma(m)\le\lceil\log_2 m\rceil\) jusqu'à \(M\) est
  \(O(M/\log M)\). Les témoins \(3\) et \(7\) dépassent ce plafond
  (X70). \(T^7(7)=5\) et \(T^{11}(7)=1\). L'assertion universelle
  « temps d'arrêt fini implique l'atteinte de \(1\) » équivaut à
  Syracuse et reste ouverte. Aucune trajectoire n'est exclue. Le
  cycle 026 n'est pas ouvert.
  [cycle-025](cycles/cycle-025.md)
- Cycle 025 (3 déc. 2026) : la revue `6161925008` confirme le sens du
  test de \(U_D\). Aucune correction. Le théorème 2 d'Everett, lu sur
  LA-6449-MS, dit que \(A(M)/M\to 1\). La page 42 du journal annonce
  la même phrase. ALREADY KNOWN. NO-GO pour le redémontrer. Le point
  \(1\) n'est pas compté, et \(-5\) descend sans atteindre \(1\) (X69).
  Aucune trajectoire n'est exclue. Le cycle 026 n'est pas ouvert.
  [cycle-025](cycles/cycle-025.md)
- Correctif de formulation du cycle 024 (3 déc. 2026, revue
  `6161861879`) : X68, le domaine signé de \(U_D\) et l'inversion par
  l'ordre sont confirmés. H16 reste ouverte. B29 est inchangé. Le test
  du script est l'infériorité stricte. L'ancienne phrase nommait la
  majoration. Sur le cycle \(-5\), les deux prédicats sont faux. La
  suite \(1,2,2,2,\ldots\) les sépare. La suite injective
  \(100+2t\), puis \(2j^2+1\), a le même écart d'indices avec
  \(\eta=1/2\). \(T(102)=51\neq 104\). Le §2.4 cité n'est pas rouvert.
  Le script donne 10 lignes `PASS`. Le cycle 025 n'est pas ouvert.
  [cycle-024](cycles/cycle-024.md)
- Correctif du cycle 024 (3 déc. 2026, revue `6161663171`) : la
  lecture de (2.1), (2.30), (2.31) et B29 est confirmée. (2.30) porte
  sur la valeur absolue. Le test imprimé de \(U_D\) est signé. Si la
  trajectoire tend vers \(-\infty\), \(U_D\) est vide (X68).
  L'inversion indice les minima par taille : \(3\) au rang \(31\) a
  l'ordre \(1\). Le §2.4 et la p. 60 cités ne sont pas rouverts.
  H16 reste ouverte. Le cycle 025 n'est pas ouvert.
  [cycle-024](cycles/cycle-024.md)
- Cycle 024 (3 déc. 2026) : la revue `6161460326` confirme X67.
  Aucune correction. Le §2.7 du Monthly 1985, pages 15–16, énonce
  (2.31) avec \(\ge\) et le compte (2.32). Il n'énonce pas H16. Le
  chapitre AMS reste non lu.
  [cycle-024](cycles/cycle-024.md)
- Correctif du cycle 023 (3 déc. 2026, revue `6161410718`) : la
  séparation des sources, X66, la suite \(t+\lceil(5/4)^t\rceil\) et
  B29 sont confirmés. Le triple imprimé de \(27\) mélange \(T\) et
  \(C\) (X67) : \(59\), \(70\), \(4616\) d'un côté, \(96\), \(111\),
  \(9232\) de l'autre. La phrase divergente est
  \(\sigma_\infty(n)=h(n)=\infty\). Le PDF tiers de la p. 60 n'est
  pas ouvert. H16 reste ouverte. Le cycle 024 n'est pas ouvert.
  [cycle-023](cycles/cycle-023.md)
- Cycle 023 (3 déc. 2026) : la revue `6095403015` confirme X66, la
  suite \(t+\lceil(5/4)^t\rceil\) et B29. Aucune correction du
  comptage. Pour \(k<0\), toute la tranche positive échoue ; le
  comptage reste à \(k\ge 6\). Le chapitre AMS 2010, pp. 57–78, n'est
  pas obtenu. Le PDF d'auteur cité est l'article de 2003. Ses phrases
  nettes sur les trajectoires divergentes ne contiennent pas H16.
  [cycle-023](cycles/cycle-023.md)
- Correctif du cycle 022 (28 nov. 2026, revue `6095375601`) : X65, le
  témoin \(t+\lceil(5/4)^t\rceil\) et B29 sont confirmés. Le résumé
  faisait échouer \(y+1\le 2^{k+1}\) dès que \(y\) n'est pas entier.
  Dans la tranche \(2^k\le y<2^{k+1}\), l'échec est exactement
  \(2^{k+1}-1<y<2^{k+1}\) (X66). Pour \(y=129/2\), \(k=6\) et
  \(y+1=131/2\le 128\). Le compte par la partie entière reste
  \(O(\sqrt y)\). H16 reste ouverte. Les pages de Chamberland citées
  ne sont pas ouvertes. Le cycle 023 n'est pas ouvert.
  [cycle-022](cycles/cycle-022.md)
- Correctif du cycle 022 (28 nov. 2026, revue `6095335839`) : B29 est
  confirmé. La chaîne \(x+1\le 2^{k+1}\) vaut pour un entier (X65).
  Pour \(x=255/2\), \(k=6\) et \(x+1=257/2>128\). Une borne réelle passe
  par sa partie entière, et le compte reste \(O(\sqrt x)\). La suite
  \(t+\lceil(5/4)^t\rceil\) a le taux \(\log_2(5/4)\in(0,\beta)\) et un
  compte \(O(\log x)\). \(T(3)=5\neq 4\). H16 reste ouverte. Les pages
  de Chamberland citées ne sont pas relues. Le cycle 023 n'est pas
  ouvert.
  [cycle-022](cycles/cycle-022.md)
- Cycle 022 (28 nov. 2026) : la revue `6095268526` confirme B28, X59,
  X61, X62 et X63. Aucune correction. B29 est l'équivalence entre
  \(\liminf\log_2(n_t+1)/t=0\), \(\limsup E(t)/t=\beta/\delta\) et
  \(\liminf N^*(k)/k=(\log_2 3)^{-1}\). (2.31) est l'inégalité. (2.32)
  ne l'énonce pas (X64). L'égalité reste H16, INCONCLUSIVE, et son
  antériorité hors de ces équations est PRIOR ART UNVERIFIED. Le cycle
  023 n'est pas ouvert.
  [cycle-022](cycles/cycle-022.md)
- Correctif du cycle 021 (28 nov. 2026, revue `6095232407`) : le
  comptage de B28 donne \(\sum 1/n<394<61344/65\) (X61). Le rapport au
  temps \(1\) ne décide pas de la limite (X59). À \(t=0\), l'écart de
  \(\lfloor(3/2)^t\rfloor\) vaut \(1\) (X62). L'identité
  \(v_2(3^{2^{m-3}}-1)=m-1\) vaut pour \(m\ge 4\) (X63). Le cycle 022
  n'est pas ouvert.
  [cycle-021](cycles/cycle-021.md)
- Correctif du cycle 021 (28 nov. 2026, revue `6095181058`) : (6)
  implique la sommabilité dès que \(\delta_1,\delta_2\in(0,1)\) (X58).
  Pour \(T\), B28 prouve la somme et la convergence de \(R\) sans
  Heppner. La phrase alors écrite laissait \(61344/65\) non validée ;
  la revue `6095232407` donne ensuite \(\sum 1/n<394\) (X61). La limite de
  B6 ne change pas. L'ordre modulo \(4\) vaut \(2\) (X60) et n'implique
  pas \(r(m)\ge 2^{m/2}\). Le cycle 022 n'est pas ouvert.
  [cycle-021](cycles/cycle-021.md)
- Cycle 021 (28 nov. 2026) : Garcia–Tal 1999, lu, énonce la densité de
  Banach nulle d'une orbite (corollaire 1). La première rédaction
  refusait \(R(t)=O(1)\). Cette phrase est retirée par le correctif
  ci-dessus. La limite de B6 ne change pas.
  [cycle-021](cycles/cycle-021.md)
- Revue `6095141976` (28 nov. 2026, SHA `f95073fa`) : X56, la
  réindexation et B27 confirmés. Aucune correction. Cycle 021 ensuite.
  Détail : [reviews.md](reviews.md).
- Revue `6095114517` (28 nov. 2026, SHA `dd273d56`) : B27, X53, X54,
  X55 et le corollaire d'A3 confirmés. Le témoin de la réciproque est
  \(5+4k\) (X56) : \(\tau_U=1\), et les exposants de \(5\) et de \(9\)
  valent \(4\) et \(2\). La progression \(3+4k\) illustre l'implication
  directe. La réindexation prend le plus petit terme \(>1\). Le cycle
  021 n'est pas ouvert. Détail : [reviews.md](reviews.md).
- Revue `6095039362` (28 nov. 2026, SHA `b2d466a`) : l'obstruction de
  B27 et le corollaire d'A3 confirmés. La chute locale ne donne pas
  \(\tau_U\le r\) (X53). L'union \(1+4k\) et \(3+4k\) couvre les
  impairs (X54). Le quantificateur est le rayon de raison positive
  (X55). Le cycle 021 n'est pas ouvert. Détail : [reviews.md](reviews.md).
- Cycle 020 (28 nov. 2026) : un rayon de raison positive n'a pas de
  mot de valuations commun jusqu'à la première descente et de
  \(\tau_U\) non borné (B27). La somme des exposants communs est au
  plus \(v_2(d)-1\). La diagonale d'A3 satisfait
  \(m\le\log_2(n_m+1)\) et reste le certificat déjà prouvé. Pas une
  contrainte hors du rayon.
  [cycle-020](cycles/cycle-020.md)
- Revue `6094936782` (28 nov. 2026, SHA `5faae418`) : X52 confirmé.
  \(P_J-L=+2^{D+J}/3^{m+J}\). Pour \(Q=-1\) et \(J=1\), l'écart vaut
  \(+2/3\). Aucune correction. Cycle 020 ensuite. Détail :
  [reviews.md](reviews.md).
- Revue `6094917206` (28 nov. 2026, SHA `8d0eb70`) : B26 et
  l'exclusion des préimages entières confirmées. L'écart de
  troncature lu comme \(P_J-L\) vaut \(+2^{D+J}/3^{m+J}\) (X52).
  Pour \(Q=-1\) et \(J=1\), il vaut \(+2/3\). L'inclusion séparée
  n'est pas prouvée. Le cycle 020 n'est pas ouvert. Détail :
  [reviews.md](reviews.md).
- Revue `6094889764` (28 nov. 2026, SHA `8ec25d7`) : X50, B25, X51 et
  le résultat de B26 confirmés. Le sens réciproque partait d'un
  non-entier sans l'avoir déduit. La preuve du théorème 3 de Bernstein
  1994 commence par cette exclusion. Pour \(Q<0\), la queue vaut
  \(-2^D/3^m\). L'inclusion séparée n'est pas prouvée. Le cycle 020
  n'est pas ouvert. Détail : [reviews.md](reviews.md).
- Revue `6094848516` (28 nov. 2026, SHA `915d6a1`) : B25 confirmé.
  La série de Bernstein 1994 est \(\Phi\), et \(1=\Phi(-1/3)\) par la
  somme géométrique (X50). Les théorèmes 2 et 3 identifient l'inclusion
  séparée à l'atteinte de \(1\) (B26), sans la prouver. La condition
  sur les cylindres de longueur bornée est vide (X51). Le cycle 020
  n'est pas ouvert. Détail : [reviews.md](reviews.md).
- Cycle 019 (28 nov. 2026) : (1.5) et (1.6) de Bernstein–Lagarias 1996
  identifient la conjecture de périodicité imprimée à H3 (B25). Ils
  ne la prouvent pas. L'itéré \(\Phi^k\) est équivalent, pas plus
  faible. Le PDF d'auteur est lu pour ces deux affichages seulement.
  [cycle-019](cycles/cycle-019.md)
- Revue `6094790973` (28 nov. 2026, SHA `5944512`) : X49 confirmé.
  Aucune correction. Le cycle 018 n'est pas réécrit. Cycle 019
  ensuite. Détail : [reviews.md](reviews.md).
- Revue `6094774532` (28 nov. 2026, SHA `0c4a251`) : B24, X48 et
  \(k(2^{40})\) confirmés. L'exemple de \(5\) a son premier rang de
  période \(2\) en \(s=3\), pas en \(4\) (X49). Le choix \(s=4\)
  reste valide. B24 est inchangé. La forme linéaire n'est pas
  adoptée. Le cycle 019 n'est pas ouvert.
  Détail : [reviews.md](reviews.md).
- Revue `6094741450` (28 nov. 2026, SHA `8e1574c1`) : B24 confirmé.
  Le retour depuis une suite de parités ultimement périodique manquait
  (X48). Il est le cycle 015 §10 appliqué à la queue. Pour le critère
  de Halbeisen–Hungerbühler, \(k(2^{40})=17087915\). La transcription
  OCR citée n'est pas lue. La forme linéaire n'est pas adoptée. Le
  cycle 019 n'est pas ouvert. Détail : [reviews.md](reviews.md).
- Cycle 018 (28 nov. 2026) : le résumé d'Eliahou et les paraphrases
  lues bornent un cycle. Une orbite positive non bornée n'est pas un
  cycle (B24). Le fac-similé de 1993 n'est pas obtenu : la forme
  linéaire n'est pas adoptée. Le critère imprimé donne
  \(k(2^{40})=17087915\), sans la vérification sous le seuil. Pas une
  contrainte sur une orbite divergente.
  [cycle-018](cycles/cycle-018.md)
- Revue `6094661090` (28 nov. 2026, SHA `2a62373`) : X47 confirmé.
  Aucune correction. Cycle 018 ensuite : Eliahou borne un cycle, pas
  une trajectoire divergente (B24). Détail : [reviews.md](reviews.md).
- Revue `6094610766` (28 nov. 2026, SHA `330165a3`) : B23, X44, X45
  et X46 confirmés. L'équation (4) n'est pas la transformée
  logarithmique : le terme soustrait imprimé est \(A_m\), et le
  logarithme soustrait \(A_m/\log_2 3\) (X47). Pour \(c=\tfrac45\),
  \(m=16\) et \(k=6\), (4) échoue et l'inégalité de puissances tient.
  Pour \(k=8\), les deux seuils restent sous \(\tfrac12\). Le choix
  \(\tfrac12<d<c/\log_2 3\) force les deux pour \(m\) assez grand.
  B23 inchangé. Le cycle 018 n'est pas ouvert.
  Détail : [reviews.md](reviews.md).
- Revue `6094566180` (28 nov. 2026, SHA `5d4ba1b`) : B23, l'égalité
  des minima sur les positifs, X43 et X44 confirmés. La formule
  imprimée de \(d\) vaut \(c/\log_2 3+\tfrac14\), donc
  \(d<c/\log_2 3\) est faux (X45). Pour \(c=\tfrac45\), \(m=16\) et
  \(k=8\), \(k/m=\tfrac12\) passe sous ce \(d\) et au-dessus de (4).
  La parenthèse \(\log_2 y\) n'est pas une borne de première descente
  pour tout \(y\in M_c\) : \(T^{59}(27)=23\) (X46). Pour \(y>1\)
  seulement, atteindre \(1\) implique l'appartenance à \(M_c\). Le
  cycle 018 n'est pas ouvert. Détail : [reviews.md](reviews.md).
- Cycle 017 (28 nov. 2026) : le théorème 1 de Korec, lu, donne la
  densité naturelle de \(M_c\) pour \(c>\log_4 3\). La densité
  relative dans chaque classe vaut \(1\) (B23). X34 empêche l'inclusion,
  et le prédicat n'est pas l'atteinte de \(1\). La phrase universelle
  de descente est fausse en \(y=1\) (X43). Le certificat \(S_m<md\)
  manque la classe \(-1\pmod{2^m}\) (X44). Pas une découverte, ni une
  contrainte sur une orbite. [cycle-017](cycles/cycle-017.md)
- Revue `6094283257` (27 nov. 2026, SHA `c3b02198`) : confirmation de
  la réduction du cycle 016 §9. \(P(2)\) équivaut à la conjecture
  4.14 et à la queue issue du premier \(5\pmod 8\). Aucune correction.
  Aucune des deux conjectures n'est résolue. Cycle 017 ensuite.
  Détail : [reviews.md](reviews.md).
- Revue `6094246430` (27 nov. 2026, SHA `6bd08925`) : B22, la
  valuation et l'implication directe de X42 confirmées. La
  formulation catégorique « 4.14 n'implique pas \(P(2)\) » est
  retirée. La queue issue du premier \(5\pmod 8\) reste à traiter.
  Aucune des deux conjectures n'est résolue. Le cycle 017 n'est pas
  ouvert. Détail : [reviews.md](reviews.md).
- Revue `6094223904` (27 nov. 2026, SHA `bab008e`) : B22, X41 et le
  seuil en un pas confirmés. La phrase « la conjecture 4.14
  impliquerait \(P(2)\) » est fausse (X42). L'orbite
  \(5\to 8\to 4\to 2\to 1\) évite \(7\pmod 8\) et rencontre \(5\).
  \(P(2)\) implique 4.14. La valuation \(r-i\) est celle de
  \(T^i(m)+1\). Le cycle 017 n'est pas ouvert.
  Détail : [reviews.md](reviews.md).
- Revue `6093952309` (27 nov. 2026, SHA `db5009a`) : X40 et B21
  confirmés. Aucune correction. Cycle 016 ensuite : \(P(2)\) est la
  conjecture 4.13 de Yolcu–Aaronson–Heule, arXiv:2105.14697v3 (B22).
  Elle reste ouverte. Steiner (1977) n'est pas obtenu.
  Simons–de Weger, version 1.44, ne traitent que les orbites
  périodiques. Détail : [reviews.md](reviews.md).
- Cycle 016 (27 nov. 2026) : l'évitement des runs impairs de longueur
  au moins \(3\) est l'évitement du résidu \(7\pmod 8\). Pour \(C\) et
  pour \(T\), ce résidu est rencontré ensemble, car \(3m+1\) ne vaut
  jamais \(7\pmod 8\). \(P(2)\) est donc la conjecture 4.13, non
  résolue. Le cycle \(-5\to-7\to-10\) évite ce résidu (X41). Pas une
  preuve de Syracuse. [cycle-016](cycles/cycle-016.md)
- Revue `6093923797` (27 nov. 2026, SHA `2a6474b`) : formule du
  bloc initial, cas \(R=1\), B21 et réduction à \(P(2)\) confirmés.
  La phrase « le retour au premier pas n'est pas une descente » est
  fausse (X40) : \(U(3)=5\) monte et \(U(9)=7\) descend. Le partage
  modulo \(4\) est élémentaire. \(P(2)\) n'est pas entamé. Steiner
  n'est pas ouvert. Simons–de Weger est cité et n'est pas ouvert.
  Le cycle 016 n'est pas ouvert.
  Détail : [reviews.md](reviews.md).
- Revue `6093856144` (27 nov. 2026, SHA `3679167`) : B21, X38, X39
  et le cas \(R=1\) confirmés. La formule close ne vaut pas au-delà
  du premier pair (X38 reste vrai). Le retour de B21 est strictement
  plus bas. La phrase alors écrite, « sans être une descente », est
  corrigée par la revue `6093923797` (X40). La montée de \(2911\)
  est écrite pour \(1\le t<5\). La question suivante est \(P(2)\).
  Steiner et Simons–de Weger ne sont pas ouverts. Le cycle 016
  n'est pas ouvert.
  Détail : [reviews.md](reviews.md).
- Revue `6093792860` (27 nov. 2026, SHA `c6737c04`) : B21 confirmé.
  Le rang \(0\) du pont reste dans la classe ; l'évitement commence
  au rang \(1\), avec \(s\ge\max(2,T-j+2)\). X38 : l'orbite
  \(1\to 2\to 1\) refuse la descente uniforme pour tout \(R\ge 1\).
  Le cas \(R=1\) est élémentaire. X39 : le mot de runs de \(5\) est
  constant et \(5\) n'est pas périodique ; une suite de parités
  périodique dès le départ est un cycle. Le théorème 1.2 de Terras
  est lu pour cette équivalence. Le cycle 016 n'est pas ouvert.
  Détail : [reviews.md](reviews.md).
- Revue `6093548562` (27 nov. 2026, SHA `8428d6cf`) : confirmation de
  X36. Aucune correction. Cycle 015 ensuite : aucune classe ne revient
  dans elle-même en temps uniforme (B21). Détail : [reviews.md](reviews.md).
- Cycle 015 (27 nov. 2026) : pour \(U\), aucun triple \((m,a,T)\) ne
  fait revenir toute la classe \(a\pmod m\) strictement plus bas en
  au plus \(T\) pas (B21). Le résidu autre que \(1\) n'a aucun terme
  positif plus petit que son minimum. La classe \(1\pmod m\) reçoit
  un cylindre de montée, directement si \(4\nmid m\), après un pont
  de divisions par \(4\) sinon. Pas une contrainte sur une orbite.
  [cycle-015](cycles/cycle-015.md)
- Revue `6093505644` (27 nov. 2026, SHA `8ec0299d`) : la densité
  \(2^{-(a+1)}\) est confirmée. La phrase « la classe entière ne
  l'est pas » est fausse pour \(f(N)=N+1\) (X36). Le théorème ne
  garantit pas qu'une classe entière soit bonne. Le cycle 015 n'est
  pas ouvert. Détail : [reviews.md](reviews.md).
- Revue `6093468477` (27 nov. 2026, SHA `be519ce6`) : la densité
  \(2^{-a}\) du cycle 014 §1 est fausse. La fibre \(v_2=a\) a densité
  \(2^{-(a+1)}\) (X35), et la somme jusqu'à \(A\) vaut
  \(1-2^{-(A+1)}\). Presque tout élément de chaque classe fixée passe
  sous \(f\). X34 est confirmé, y compris en densité naturelle. Le
  cycle 015 n'est pas ouvert. Détail : [reviews.md](reviews.md).
- Revue `6093045943` (27 nov. 2026, SHA `02bcbd97`) : correctif du
  cycle 013 confirmé. Bilans \(-84\) et \(148\), somme \(64\), seuils
  \(X_0<187\) et \(X_0<123\), trajet \(59\to 67\). Aucune correction.
  Cycle 014 ensuite : Tao 2022, théorème 1.3, n'exclut aucune classe
  de congruence (B20, X34). Détail : [reviews.md](reviews.md).
- Cycle 014 (27 nov. 2026) : le théorème 1.3 de Tao, lu sur le PDF de
  *Forum Math. Pi* 10 (2022), dit que l'ensemble exceptionnel a une
  densité logarithmique nulle. Chaque classe a densité \(1/m\), donc
  presque toute la classe passe sous \(f\), et aucune classe n'est
  entièrement exceptionnelle. X34 montre qu'une densité nulle peut
  couper toutes les classes. Pas une découverte, ni une contrainte
  sur une orbite. [cycle-014](cycles/cycle-014.md)
- Revue `6093000151` (27 nov. 2026, SHA `9e26d12`) : lemme 2, identité
  pondérée et réduction des lemmes 3 et 4 confirmés. Thorner–Zaman et
  Ramaré, cités par la revue, ne sont pas ouverts ici.
  Montgomery–Vaughan reste non obtenu. Correction : le bilan \(-84\)
  et \(148\) est celui de \(M=1\) ; les certificats finis s'arrêtent à
  \(X_0<187\) et \(X_0<123\) ; un trajet premier vers premier suffit
  pour \(M=8\) et \(X_0<59\) (X33). Le cycle 014 n'est pas ouvert.
  Détail : [reviews.md](reviews.md).
- Cycle 013 (27 nov. 2026) : la porte sur les compteurs est NO-GO.
  Le théorème 1 de la note du 19 octobre 2026 est l'énoncé demandé.
  Le lemme 2 et l'identité pondérée sont réécrits (B19). Les lemmes 3
  et 4 réduisent l'existence pour chaque module au théorème des nombres
  premiers en progression fixe et à Brun–Titchmarsh ; les PDF ne sont
  pas ouverts. Certificats élémentaires pour $M=24$ si $X_0<187$, et
  pour $M=1$ si $X_0<123$. Pas une
  découverte, ni une contrainte sur une orbite divergente.
  [cycle-013](cycles/cycle-013.md)
- Revue `6082966513` (27 nov. 2026, SHA `b033647`) : B18 confirmé.
  Aucune correction. Le cycle 013 vient après, une fois la fenêtre des
  douze cycles ouverte. Détail : [reviews.md](reviews.md).
- Revue `6082913526` (27 nov. 2026, SHA `41cced5e`) : X31 et B17
  confirmés. L'exception finie et le couple $(n\bmod M, v_2(n+1))$ sans
  compteurs sont fermés (B18, X32). Le théorème 1 de la note, avec
  compteurs, n'est pas adopté. Le cycle 013 n'est pas entamé.
  Détail : [reviews.md](reviews.md).
- Revue `6082845312` (27 nov. 2026, SHA `a29ba699`) : le correctif du
  cycle 011 est confirmé. Résidu \(-\lambda^\mu\), coefficient
  \(\lambda^{2\mu}\), équivalence \(a_n=a_{t(n)}\). Aucune correction.
  Cycle 012 ensuite : X31 et B17. Aucune fonction de la seule valuation
  \(v_2(n+1)\) n'est une fonction de Lyapunov stricte sans exception.
  Détail : [reviews.md](reviews.md).
- Cycle 012 (27 nov. 2026) : pour tout réel $c$,
  $\log_2(n+1)+c\,v_2(n+1)$ échoue hors de $\{1,2\}$ (X31). Pour toute
  fonction réelle $\Phi$, $\log_2 n+\Phi(v_2(n+1))$ et
  $\log_2(n+1)+\Phi(v_2(n+1))$ échouent sur $U$ en l'un de $3$, $7$, $9$
  (B17). Le §4(2) de Chang laisse cet énoncé ouvert ; son esquisse ne
  couvre pas une croissance rapide. Pas une preuve de Syracuse.
  [cycle-012](cycles/cycle-012.md)
- Revue `6082791301` (27 nov. 2026, SHA `ded6e1ce`) : B16 et X29
  confirmés. Le résidu du cycle 011 §5 vaut \(-\lambda^\mu\), pas
  \(\lambda^{2\mu}\) (X30). L'identité de séries reste vraie. La
  conjecture 3 équivaut à l'atteinte de \(1\) pour \(n\ge 1\) (§12),
  via \(a_n=a_{t(n)}\) et le théorème 1 de Meinardus 2001, lu. Pas de
  descente. Le cycle 012 n'est pas entamé. Détail : [reviews.md](reviews.md).
- Cycle 011 (27 nov. 2026) : la conjecture 2 de Berg–Meinardus 1995 est
  l'atteinte de $1$ pour $n\ge 1$ (B16). Le point $0$ s'en sépare (X29).
  La conjecture 3 est globale. Le théorème 3 ne contraint pas les orbites.
  Pas de lemme de descente. L'article de 1994 n'est pas lu.
  [cycle-011](cycles/cycle-011.md)
- Revue `6082693818` (27 nov. 2026, SHA `7b5a225`) : le correctif
  d'exemples du cycle 010 est confirmé. Exposants extraits $4$ et $1$,
  sorties $19$ et $1367$. Aucune correction. Cycle 011 ensuite.
  Détail : [reviews.md](reviews.md).
- Revue `6082671838` (27 nov. 2026, SHA `27bbb65a`) : le second bloc,
  \(\tau\ge k+L\) et la non-bornitude de \(\tau-k\) sont confirmés. Dans
  les exemples du cycle 010 §4, \(6\) et \(3\) sont les valuations du
  numérateur \(5\cdot3^{k+2}+1\), pas les exposants extraits par \(U\).
  Ceux-ci valent \(4\) et \(1\). Les formules ne changent pas. Prochaine
  question non entamée. Détail : [reviews.md](reviews.md).
- Revue `6082611497` (27 nov. 2026, SHA `462014b8`) : B15 et X28
  confirmés. La lecture « la formule uniforme s'arrête à la jonction »
  est corrigée. Pour $k$ impair $\ge3$, le second bloc de longueur
  $L=v_2(5\cdot3^k+1)-1$ reste explicite et $\tau\ge k+L$. L'excès
  $\tau-k$ n'est pas borné. Cela ne prouve pas $\tau>2k$ infiniment
  souvent. Le §4 de Wiltrout–Landquist porte sur le temps total, pas
  sur $\tau$. Convention $\tau=+\infty$ si l'ensemble est vide. Prochaine
  question non entamée. Détail : [reviews.md](reviews.md).
- Cycle 010 (27 nov. 2026) : le préfixe accéléré de $5\cdot2^k-1$ est
  connu. Pour $k\ge3$, la sortie $U^k$ reste au-dessus du départ, donc
  $\tau\ge k+1$ (B15). Pour $k$ impair $\ge3$, les orbites de $n_k$ et
  de $n_{k+1}$ se rejoignent au pas $k+1$, encore au-dessus (Wiltrout–
  Landquist, théorème 4, transporté vers $U$). Le second bloc est
  explicite et $\tau\ge k+L$. $\tau\le2k$ pour tout $k$ est faux
  (X28, $k=5$, $\tau=13$). Le relevé $2\le k\le1000$ ne prouve pas
  l'infinité de l'excès au-dessus de $2k$.
  [cycle-010](cycles/cycle-010.md)
- Revue `6082502361` (27 nov. 2026, SHA `c5ab6439`) : l'exclusion de
  $2+2^{66}$ au rang $2$ est confirmée. Aucune correction. Le résidu
  $u=956973825$ satisfait les deux valuations ; l'irrationalité reste
  ouverte. Cycle 010 ensuite. Détail : [reviews.md](reviews.md).
- Revue `6082438456` (27 nov. 2026, SHA `645ee7b8`) : les corrections
  de `6082358798` sont confirmées. Le candidat $2+2^{66}$ satisfait le
  rang $1$ et la borne de hauteur, mais $v_2(A_2)=74\neq96$ : il est
  exclu au rang $2$. L'irrationalité reste ouverte. Le cycle 010 n'est
  pas engagé. Détail : [reviews.md](reviews.md).
- Revue `6082358798` (27 nov. 2026, SHA `886b3059`) : B14, X24 et X25
  confirmés. Correction : $1^\infty$ réfute la phrase générale sur les
  runs périodiques (X26) ; la réciproque est H3, pas une réfutation ;
  $2+2^{67}$ est exclu par $v_2(a-2b)=66$ (X27) ; $U(1)=1$. Le cycle
  010 n'est pas engagé. Détail : [reviews.md](reviews.md).
- Revue `6082253067` (27 nov. 2026, SHA `e7c52409`) : B13 confirmée.
  Aucune correction. Cycle 009 ensuite : le signe moins n'est pas
  périodique (X24), $o_j$ n'est pas polynomiale sur une progression
  arithmétique (X25), et $\max(|a|,b)\ge(2^{66}+2)/3$ (B14).
  L'irrationalité reste ouverte. Prochaine question : descente
  accélérée de $5\cdot2^k-1$, non entamée.
  Détail : [reviews.md](reviews.md).
- Revue `6082191024` (27 nov. 2026, SHA `ff58fed`) : B13 confirmée.
  La définition de $t_*$ est corrigée pour $K\le1/2$. La constante $C$
  est $\log_2 K+J(\log_2 3)^2$. La forme uniforme de B10 n'est plus
  dite toujours plus serrée. Prochaine question inchangée, non entamée.
  Détail : [reviews.md](reviews.md).
- Revue `6082099628` (27 nov. 2026, SHA `eeaeb41`) : X23 et
  l'inégalité $P(m)\ge n$ confirmés. La phrase « premier point de
  $\Sigma$ » est vraie sous l'hypothèse de collision ; elle est conservée.
  La prémisse non pondérée est le cas $K=\rho$ du cycle 005. Cycle 008
  ensuite : B13, horizon global pondéré. Détail : [reviews.md](reviews.md).
- Cycle 008 (27 nov. 2026) : si un poids borné certifie une contraction
  $\Phi(T^t(n))\le\rho\Phi(n)$ pour tout $n\ge N_0$, alors
  $B(n)>\log_2 3\cdot\log_2 n-C$ pour une infinité de $n$ (B13). La
  constante est $C=\log_2 K+J(\log_2 3)^2$. Pour $K\le3/2$, la borne
  directe sur les Mersenne est $t>\delta L-\log_2 K$. [cycle-008](cycles/cycle-008.md)
- Revue `6082060844` (27 nov. 2026, SHA `a60a1a6`) : B12 confirmée.
  L'objection de fermeture est réfutée (X23). L'inégalité $P(m)\ge n$
  est justifiée. Les théorèmes 4.2.7 et 4.3.10 restent non adoptés.
  Prochaine question : l'implication globale de H6, non entamée.
  Détail : [reviews.md](reviews.md).
- Revue `6081994521` (27 nov. 2026, SHA `a288697`) : correctif X22
  confirmé. Aucune correction supplémentaire. Cycle 007 ensuite.
  Détail : [reviews.md](reviews.md).
- Cycle 007 (27 nov. 2026) : l'application non raccourcie atteint $1$
  si et seulement si le premier retour $P$ sur $\Sigma=N_1\cup N_2$
  ramène tout point à $1$ (B12). Antériorité Mori, prop. 4.3.3 ; preuve
  autonome. La paire de résidus de la prop. 4.3.2 est fausse ; les deux
  produits valent $4$. L'inégalité $P(m)\ge n$ est justifiée. L'objection
  de fermeture est réfutée (X23). Les théorèmes 4.2.7 et 4.3.10 ne sont
  pas adoptés.
  [cycle-007](cycles/cycle-007.md)
- Revue `6081961103` (27 nov. 2026, SHA `fcd6a00`) : B11 confirmée. La
  comparaison $Q_m<0$ dès $m\ge4$ est réfutée (X22). Avec $r_{m+1}$ et
  $\beta=\log_2(3/2)$, $\sup Q_m=Q_2=\log_2(2048/217)$ et $Q_m\to-\infty$.
  B7 n'exclut pas la rationalité. Prochaine question non entamée.
  Détail : [reviews.md](reviews.md).
- Cycle 006 (27 nov. 2026) : le mot $r_j=j+[j\text{ impair}]$ a pour réalisation
  $4\xi+1+2f_{81/16}(4)+f_{81/16}(9)=0$ dans $\mathbb Q_2$ (B11). VW 1989 ne
  s'applique pas ($\gamma>\Gamma(2,0)$). Les Satz 1 et 2 de Bundschuh 1974,
  lus, sont archimédiens et leur hypothèse échoue. Bézivin 1988 et
  Amou–Väänänen 2005 : originaux non obtenus, énoncés cités non 2-adiques
  pour ce $q$. Irrationalité ouverte. [cycle-006](cycles/cycle-006.md)
- Revue `6081884788` (27 nov. 2026, SHA `0b935a9`) : corrections du cycle 005
  confirmées. Aucune correction supplémentaire. Cycle 006 ensuite.
  Détail : [reviews.md](reviews.md).
- Revue `6081843230` (27 nov. 2026, SHA `ebba330`) : B10 et X21 confirmés.
  La comparaison $2^L+K-1\ge2^L$ est corrigée pour $0<K<1$. La borne s'écrit
  $3\cdot2^t>2\cdot3^L$. X21 ne réfute que l'obstruction locale ; l'implication
  globale de H6 reste ouverte. Prochaine question non entamée.
  Détail : [reviews.md](reviews.md).
- Cycle 005 (26 nov. 2026) : si $\rho h/\ell\le3/2$, alors $3\cdot2^t>2\cdot3^L$
  pour tout temps de contraction de $2^L-1$ (B10). Sans cette hypothèse, X21
  contracte chaque Mersenne en un pas. Le coefficient reste sous la borne
  d'Applegate–Lagarias 2003. [cycle-005](cycles/cycle-005.md)
- Revue `6081702521` (26 nov. 2026, SHA `7120654`) : comparaisons $Q_k>k$ et
  $Q_k<0$, borne $k+3$ et préfixe fini confirmés. Irrationalité du signe moins
  laissée ouverte, déjà dans le texte. Aucune correction. Cycle 005 ensuite.
  Détail : [reviews.md](reviews.md).
- Revue `6081622758` (26 nov. 2026, SHA `3bdc5da`) : proposition du seuil
  confirmée. Le test du signe plus compare désormais $Q_k>k$. Le signe moins
  n'exclut aucun réalisateur. Prochaine question non entamée.
  Détail : [reviews.md](reviews.md).
- Revue `6081531962` (26 nov. 2026, SHA `33c22a3`) : seuils stricts, préfixe
  fini et X20 confirmés. Le signe au seuil $\lambda=\log_2 3$ est justifié par
  deux familles (cycle 004 §8). Prochaine question non entamée.
  Détail : [reviews.md](reviews.md).
- Revue `6081458173` (26 nov. 2026, SHA `4696589`) : X20, la borne du préfixe
  exact et le corollaire en $\varphi$ confirmés. Portée corrigée : impairs
  positifs, préfixe fini fermé, extension à $\lambda>\log_2 3$. Prochaine
  question non entamée. Détail : [reviews.md](reviews.md).
- Revue `6081410834` (26 nov. 2026, SHA `8bc44f7`) : B9 et la borne du préfixe
  exact confirmés. L'implication « longueurs des runs ⇒ préfixe exact » est
  réfutée (X20) et le texte corrigé. $S_{k-1}$ désignait $o_k$. Prochaine
  question non entamée. Détail : [reviews.md](reviews.md).
- Cycle 004 (26 nov. 2026) : runs de Fibonacci, $Q_k>k$ pour tout $k$ (B9). Le réalisateur
  est irrationnel via B7. La branche « $Q$ bornée avant $\varphi$ » est fermée.
  Prochaine question : axe A, horizon d'un certificat à poids borné.
  [cycle-004](cycles/cycle-004.md)
- Revue `6081009622` (26 nov. 2026, SHA `aeb693b`) : certificat X19 et forme entière
  de $Q_m$ confirmés, revérifiés. Aucune correction. Prochaine question inchangée.
  Détail : [reviews.md](reviews.md).
- Revue `6080964566` (26 nov. 2026, SHA `0c90981`) : B7, B8 et X18 confirmés. La couverture
  du balayage borné (cycle 003 §5) est réfutée (X19) et le texte corrigé. Prochaine
  question inchangée. Détail : [reviews.md](reviews.md).
- Cycle 003 (26 nov. 2026) : critère de Liouville prouvé (B7). Le mot de runs $2^k$ est
  irrationnel (B8). Le mot triangulaire échappe au critère (X18). [cycle-003](cycles/cycle-003.md)
- Cycle 002 (26 nov. 2026) : (H) reclassée conjecture majeure. $B\le1$ réfuté pour tout $A$ (B4) ;
  fenêtres de longueur $\le K$ majorées (B5) ; (H) ⇒ (C) uniforme, et $A<1/\beta$ exclut les
  orbites non bornées (B6). Obstacle pour $1<B\le1+\delta$ consigné. [cycle-002](cycles/cycle-002.md)
- Cycle 001 (26 nov. 2026) : exclusion du mot triangulaire et des runs en progression arithmétique
  → **démontré via VW 1989** (B2, B3). [cycle-001](cycles/cycle-001.md)
