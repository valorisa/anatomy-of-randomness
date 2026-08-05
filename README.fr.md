[![Licence : MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/license/mit)
[![Markdown Lint](https://img.shields.io/github/actions/workflow/status/valorisa/anatomy-of-randomness/markdown-lint.yml?label=markdownlint)](https://github.com/valorisa/anatomy-of-randomness/actions/workflows/markdown-lint.yml)
[![Dernier commit](https://img.shields.io/github/last-commit/valorisa/anatomy-of-randomness)](https://github.com/valorisa/anatomy-of-randomness/commits/main/)
[![Issues](https://img.shields.io/github/issues/valorisa/anatomy-of-randomness)](https://github.com/valorisa/anatomy-of-randomness/issues)

# Aléa, entropie et RNG : un guide de terrain

Read in English: [README.md](README.md).

Ce dépôt est un guide de terrain autonome sur l'aléa, l'entropie et les
générateurs de nombres aléatoires. Il est né d'une revue croisée itérative
et collaborative d'un fil de discussion YouTube, où deux analyses
indépendantes (et un arbitre humain très patient) ont confronté leurs
lectures du même texte jusqu'à ne conserver que les parties robustes.

## Ce que ce guide est

- Un fixateur de vocabulaire : PRNG, TRNG, CSPRNG, DRBG, RBG, source d'entropie.
- Un tueur de contresens : la longueur n'est pas l'aléa, pseudo n'est pas fake.
- Une carte du vrai pipeline de production, du bruit physique aux clés TLS.
- Une collection d'incidents réels causés par un mauvais seeding, pas par de mauvais algorithmes.
- Un compagnon pédagogique pour étudiants, enseignants et ingénieurs curieux.

## Ce que ce guide n'est pas

- Un tutoriel d'implémentation cryptographique. Ne roulez jamais votre propre crypto.
- Un substitut aux documents NIST, BSI ou IETF vers lesquels il pointe.
- Une affirmation qu'une source d'aléa unique mérite d'être crue seule.

## Le TL;DR

On ne crée jamais d'entropie. On la récolte auprès de phénomènes physiques
imprévisibles, on la conditionne, puis on l'étend déterministiquement avec
un générateur cryptographiquement sûr. Tout le reste de ce guide est une
note de bas de page de cette phrase.

## Les trois familles de générateurs

### PRNG, la recette déterministe

Un générateur pseudo-aléatoire est un algorithme déterministe : même
graine, même suite, pour toujours. Il ne crée aucune entropie. Cela ne le
rend pas inutile : simulations, tests et algorithmes probabilistes adorent
les suites rapides et reproductibles. Cela le rend catastrophique pour des
secrets quand le générateur est prévisible, comme le générateur linéaire
congruentiel des manuels, dont la sortie expose l'état interne.

### TRNG, la mesure physique

Un vrai générateur aléatoire échantillonne un phénomène physique : bruit
thermique, jitter d'oscillateurs, bruit d'avalanche, métastabilité. Les
échantillons bruts sont biaisés, corrélés et peuvent tomber en panne
silencieusement, d'où les tests de santé et le conditionnement des vrais
dispositifs. Un TRNG est une source d'entropie, pas un robinet magique.

### CSPRNG, le coffre-fort déterministe

Un CSPRNG est un PRNG, point final. Il est déterministe, seedé puis reseedé
depuis de l'entropie, et conçu pour que sa sortie soit computationnellement
indiscernable d'une suite uniforme et imprévisible sans l'état secret. Il
étend une petite graine secrète en un long flux utilisable. Il n'augmente
jamais l'entropie informationnelle.

### Le piège taxonomique

L'erreur conceptuelle la plus fréquente, et celle qui a motivé ce dépôt,
est l'affirmation qu'un CSPRNG serait un TRNG de haute qualité. C'est la
branche opposée de l'arbre : le CSPRNG est un expanseur déterministe nourri
d'entropie, tandis que le TRNG est la source physique de cette entropie.

## L'entropie, définie avec soin

### La longueur n'est pas l'aléa

Concaténer les entiers de 0 à 100 produit un nombre énorme avec presque
zéro entropie. Un lancer de pièce produit un bit et est genuinely aléatoire.
Si, et seulement si, les bits sont indépendants et uniformes, alors plus de
bits signifie plus d'entropie. L'entropie est une propriété d'une source et
d'un modèle, pas d'une chaîne observée.

### Un petit zoo d'entropies

- Entropie de Shannon : le cas moyen, le codage de source, l'entropy rate.
- Min-entropie : le pire cas, le cheval de trait de l'extraction et du seeding.
- Min-entropie lissée : régimes finis et information side quantique.
- Entropie de collision : ordre 2 de Renyi, bornes type anniversaire.
- Entropie de devinette : coût moyen de devinette, central en side-channel.

### Le conditionnement ne crée jamais d'entropie

Une fonction déterministe publique ne peut pas augmenter la min-entropie.
Hacher une source faible ne l'améliore pas ; cela concentre et remodèle
l'entropie que la source possédait déjà. C'est le contenu pratique du
leftover hash lemma : l'extraction concentre, elle ne fabrique jamais.

### Un exemple travaillé avec un dé

Un dé équitable à six faces porte log2(6), soit environ 2,585 bits par
lancer. Dix lancers portent au plus environ 25,85 bits. Les hacher en 256
bits ne produit pas 256 bits d'entropie. De plus, convertir naïvement des
faces en bits introduit un biais de modulo ; utilisez un échantillonnage
par rejet ou un extracteur correct.

## Le pipeline de production

```text
Sources physiques d'entropie    bruit thermique, jitter, avalanche, lampes
        |  tests de santé continus
        v
Conditionnement et extraction   hash, HMAC, AES ; concentre, ne crée jamais
        v
Seed, nonce, personnalisation
        v
DRBG, le CSPRNG                 HMAC_DRBG, CTR_DRBG, ChaCha20-DRBG, Fortuna
        |  reseeding, résistance à la compromission d'état
        v
RBG exposé par l'OS             getrandom, getentropy, BCryptGenRandom,
                                RAND_bytes, randombytes_buf
        v
Applications                    clés, IV, nonces, jetons, identifiants
```

### Où se situent les standards

- NIST SP 800-90B : sources d'entropie, estimation, tests de santé.
- NIST SP 800-90A : mécanismes déterministes, reseeding, limites.
- NIST SP 800-90C : constructions complètes de random bit generators.
- BSI AIS-31 et FIPS 140-3 : cadres d'évaluation et de validation.

### La réalité des systèmes d'exploitation

Les systèmes modernes ne laissent pas les applications toucher les capteurs
bruts. Linux mélange horodatages d'interruptions, RNG matériels et jitter
dans un CRNG à base de ChaCha20, exposé via getrandom et /dev/urandom.
Windows, macOS, OpenSSL et libsodium suivent la même philosophie : un
CSPRNG audité, plusieurs sources, un reseeding constant.

## Taille de clé, entropie et niveau de sécurité

| Construction | Taille nominale | Niveau de sécurité classique |
| --- | --- | --- |
| AES-128 | clé 128 bits | environ 128 bits |
| AES-256 | clé 256 bits | environ 256 bits |
| RSA-2048 | module 2048 bits | environ 112 bits |
| RSA-3072 | module 3072 bits | environ 128 bits |
| RSA-4096 | module 4096 bits | environ 140 bits |
| ECC P-256 | scalaire 256 bits | environ 128 bits |
| ECC P-384 | scalaire 384 bits | environ 192 bits |

Une clé n'est plus forte que le plus faible de ces maillons : son entropie,
son algorithme, son implémentation et son protocole. Une clé de 256 bits
seedée avec 48 bits d'entropie a 48 bits de sécurité.

## Erreurs classiques et incidents réels

- Utiliser rand, Math.random ou Mersenne Twister pour des secrets.
- Seeder avec l'heure, le PID ou le nom d'hôte.
- Entropie faible au premier démarrage sur embarqué et machines virtuelles.
- VM clonées et snapshots restaurés qui rejouent l'état du RNG.
- fork sans reseed dans les générateurs en espace utilisateur.
- Nonces ECDSA réutilisés ou prévisibles.
- Debian OpenSSL, 2008 : entropie mutilée, clés devinables depuis l'espace des PID.
- PlayStation 3 : nonce ECDSA constant, clé privée retrouvée.
- Portefeuilles Bitcoin Android, 2013 : seeding faible de SecureRandom.

La classe de défaillance dominante n'est pas l'algorithme faible. C'est la
gestion faible de l'entropie.

## Les lampes à lave ne créent pas d'entropie

Cloudflare filme un mur d'environ cent lampes à lave. Le mouvement
chaotique de la cire plus le bruit du capteur fournissent de
l'imprévisibilité ; les images sont hachées, mélangées à l'entropie du
système d'exploitation, et utilisées pour seeder des CSPRNG qui protègent
le trafic TLS. Les lampes récoltent l'entropie ; elles ne la créent pas.
C'est le pipeline ci-dessus, rendu visible et célèbre.

## Comment ce guide a été rédigé

Deux analyses indépendantes produites par des modèles de langage ont été
revues croisées de façon itérative, avec un arbitre humain. Des concessions
ont été faites, des scores révisés, une terminologie standardisée. La
méthode compte : la meilleure version d'une analyse est celle qui a survécu
à une critique argumentée.

## Pour aller plus loin

- [RFC 4086, Randomness Requirements for Security](https://www.rfc-editor.org/rfc/rfc4086)
- [NIST SP 800-90A](https://csrc.nist.gov/publications/detail/sp/800-90a/rev-1/final)
- [NIST SP 800-90B](https://csrc.nist.gov/publications/detail/sp/800-90b/final)
- [NIST SP 800-90C](https://csrc.nist.gov/publications/detail/sp/800-90c/2nd-draft)
- [Cloudflare, le chiffrement par lampes à lave](https://www.cloudflare.com/fr-fr/learning/ssl/lava-lamp-encryption/)
- [Cloudflare, LavaRand en production](https://blog.cloudflare.com/lavarand-in-production-the-nitty-gritty-technical-details/)
- [Leftover hash lemma](https://en.wikipedia.org/wiki/Leftover_hash_lemma)

## Lint et intégration continue

Les fichiers Markdown sont vérifiés en CI par markdownlint-cli2. La
configuration du projet ne désactive que MD013, parce que la prose verbeuse
et les longues lignes de badges méritent de respirer, et MD041, parce que
les badges précèdent légitimement le titre. Toutes les autres règles par
défaut sont appliquées.

## Contribuer

Corrections, précisions et nouveaux incidents sont bienvenus. Apportez des
sources, apportez de la nuance, laissez l'ego à la porte.

## Licence

MIT. Voir le fichier [LICENSE](LICENSE).

## Source

Ce dépôt est né d'une discussion sur une vidéo YouTube sur l'aléa et la cryptographie : [Vidéo source](https://youtu.be/hME7f44pwI0?is=I-ANw15QTn8quEy0).

## Avertissement

Contenu pédagogique uniquement. Pour de la cryptographie de production,
utilisez des bibliothèques auditées et les primitives du système
d'exploitation, et ne construisez jamais la vôtre.

## Le dossier docs

- [Pourquoi ce dépôt existe](docs/why-this-repo-exists.md)
- [Comment ne pas générer d'aléa](docs/how-not-to-generate-randomness.md)
- [Implémentations réelles](docs/real-world-implementations.md)
- [Aléa en environnements virtualisés](docs/virtualized-environments.md)
- [Sources matérielles et leurs limites](docs/hardware-threats.md)
- [Modélisation de menace](docs/threat-modeling.md)
- [Mythes et idées reçues](docs/myths-and-misconceptions.md)
- [Constructions sponge comme DRBG et XOF](docs/sponge-drbg.md)
