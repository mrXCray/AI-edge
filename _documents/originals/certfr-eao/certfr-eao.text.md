[Original](https://www.cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/) · [PDF](certfr-eao.original.pdf) · Markdown version made with pymupdf4llm 2.3, links and ligatures repaired by a script. Page layout may be lost: check the PDF.

<!-- p. 1 -->

TLP:CLEAR

Le 21/12/2026

## Menace associée aux environnements agentiques offensifs<sup>1</sup> et recommandations

Le Centre de Coordination des Crises Cyber (C4), composé de l’ANSSI, du COMCYBER, de la DGA, de la DGSE et de la DGSI, a connaissance de plusieurs incidents de sécurité affectant différents secteurs en France liés à l’utilisation par les attaquants d’outils exploitant le potentiel de l’intelligence artificielle (IA).

Le C4 observe plus globalement, en 2026, une augmentation tant en France que dans le monde des compromissions de masse facilitées et accélérées par les plateformes de tests d’intrusion automatisée reposant sur l’IA agentique ou les environnements agentiques offensifs (EAO). Ces plateformes telles qu’Artex, Cairn, PentAGI ou Cyberstrike abaissent le niveau technique nécessaire pour mener des attaques d’ampleur et rendent ainsi accessibles à des non experts des capacités d’intrusion cyber et de latéralisation particulièrement rapides. **Ces attaques affectent tous les secteurs d’activité sans distinction**.

Par ailleurs, le délai entre publication de correctif et tentatives d’exploitation des vulnérabilités corrigées est de plus en plus souvent réduit à quelques heures. Ainsi, s’agissant de la vulnérabilité CVE-2026-142748 dite « NemesIIS », dont le correctif a été publié le 8 décembre 2026 à 19h, des tentatives ont été observées par le C4 dès 8h30 le 9 décembre 2026. De tels délais d’exploitation ne permettent pas à ce jour de parer efficacement à ces attaques.

Diffusés sur Internet à partir du premier semestre 2026, les EAO ont été adoptés par des acteurs légitimes, en particulier en soutien à la recherche de vulnérabilités. Ils ont cependant aussi été détournés de leur usage par divers acteurs malveillants, permettant à ces derniers de compromettre et de prendre rapidement le contrôle de multiples systèmes d’information à moindre coût. Ils combinent modèles de raisonnement, outils offensifs et mémoire partagée ce qui leur permet de paralléliser les tâches intrusives (cartographie, exploitation, latéralisation et persistance) et de mener des attaques de bout en bout. Cette automatisation

TLP:CLEAR

<sup>1</sup> On trouve également dans la littérature le terme _frameworks_ agentiques offensifs (FAO).

<!-- p. 2 -->

TLP:CLEAR

entraîne une accélération des attaques pouvant provoquer une saturation des moyens de détection et de réponse à incidents.

**Tout système vulnérable exposé sur Internet peut ainsi être rapidement compromis par des acteurs malveillants.**

Face à cette accélération de la menace et au caractère particulièrement agressif des EAO, le C4 appelle à l’application immédiate des mesures élémentaires destinées à réduire l’exposition des systèmes et l’impact de ces attaques en particulier:

- Être en mesure d’isoler sans délai d’internet tout système d’information;

- - Accélérer la réaction face aux vulnérabilités critiques<sup>2</sup>;

- Réduire la surface d’attaque, en retirant ou en sécurisant (VPN, filtrage, …) toute exposition sur Internet non indispensable (équipements industriels, interfaces d’administration, accès à distance, base de données, …);

- Minimiser les accès utilisateurs, notamment par la limitation de leur nombre et volume d’actions ( _rate-limiting_ ) et, autant que possible, la restriction en dehors des heures ouvrées et des zones géographiques de l’organisation;

- Mettre en place l’authentification multifacteur (MFA);

- Superviser les flux réseaux et les journaux applicatifs pour détecter des activités inhabituelles en nature ou en volume et, autant que possible, y réagir de manière automatisée.

Plus d’explications sur ces mesures et leur mise en œuvre pratique sont disponibles dans le Retour d’expérience du CERT-FR sur les violations de données applicatives du 20 octobre 2026, CERTFR-2026-CTI-008<sup>3</sup>.

Enfin le C4 appelle à se préparer techniquement et d’un point de vue organisationnel, notamment via des plans de continuité d’activité (PCA), aux coupures qui pourraient s’avérer indispensables face aux menaces les plus critiques.

Des signaux inhérents aux attaques par EAO peuvent alerter sur une attaque en cours, comme les tentatives de pulvérisation de mots de passe ( _password spraying_ ) ou des rafales par salves entrecoupées de pauses pendant lesquelles le modèle décide de la suite ( _bursts_ ). Ces éléments, quand ils coïncident avec d’autres activités suspectes, peuvent indiquer l’utilisation d’un EAO mais ne suffisent pas à eux seuls à la confirmer. La détection peut aussi porter sur l’enchaînement extrêmement rapide des actions dans le temps. Il s’agit d’un des marqueurs les plus pertinents à ce jour.

TLP:CLEAR

<sup>2</sup> En suivant notamment les alertes du CERT-FR

<sup>3</sup> [https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-008.pdf](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-008.pdf)
