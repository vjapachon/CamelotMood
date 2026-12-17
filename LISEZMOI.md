

# CamelotMood BY APACHON 2026 -

# CamelotMoods : Sélecteur musical intelligent "ouep enfin" 

Sélecteur de morceaux basé sur la **roue Camelot**, la **roue AudioMuse (tags et moods)**, le **BPM** et le **niveau d'énergie (0 à 100)**, connecté à **Navidrome**.

---

## Prérequis et installation

Avant d'utiliser cette application web, il est nécessaire d'installer les logiciels suivants, dans cet ordre :

1. **Navidrome**
2. **AudioMuse-AI**
3. **Harmoniq Studio**

## Préparation de la bibliothèque musicale

Pour garantir le bon fonctionnement de CamelotMoods, suivez ces étapes dans l'ordre :

**Étape 1 : Navidrome**  
Analysez et indexez votre bibliothèque musicale avec Navidrome.

**Étape 2 : AudioMuse-AI**  
Analysez votre bibliothèque musicale avec AudioMuse-AI afin de récupérer les tags et les moods et crées des playlists par mood ou autres .

**Étape 3 : CamelotMoods (page 3)**  
Analysez vos morceaux sans KEY-BPM-ENERGY - depuis la page 3 de CamelotMoods, puis exportez les playlists créées vers Navidrom avec un prefix "a traiter"

**Étape 4 : Harmoniq Studio**  
À partir des playlists précédemment créées : prefix "a traiter"
- Analysez le BPM des morceaux.
- Détectez leur tonalité harmonique et leur correspondance sur la roue Camelot.
- Calculez leur niveau d'énergie.
- Renommez les fichiers selon le format de nommage souhaité.


**4.5 Actualiser vos libs dans navidrome et audiomuse .

**Étape 5 : CamelotMoods (pages 1 et 2)**  
Une fois toutes les analyses terminées, vous pouvez utiliser les pages 1 et 2 de CamelotMoods avec les données musicales préparées.

---

**Important :** Respectez impérativement l'ordre des étapes pour assurer le bon fonctionnement de l'application.
## Démarrage





1. Ouvre `index.html` dans Chrome / Edge / Firefox (double-clic).
2. ⚙ Réglages → URL Navidrome (ex. `http://192.168.1.10:4533`), utilisateur, mot de passe → *Connecter & charger*.
   Le mot de passe n'est pas stocké : seulement un token Subsonic (md5 + sel).
3. Pour tester sans serveur : Réglages → *Données de démo*.

### Si « Failed to fetch » (CORS)
Un fichier ouvert en `file://` ne peut pas toujours appeler Navidrome. Solution : `lancer.bat` (Windows) ou `lancer.sh` (Mac/Linux) après avoir mis l'URL de Navidrome dedans (Python 3 requis). Ça sert l'app sur http://localhost:8080 et relaie `/rest` vers Navidrome. Laisse alors l'URL vide dans les Réglages. Option `--host 0.0.0.0` pour l'ouvrir au réseau local.

## Où l'app trouve les infos
Pour chaque morceau, par ordre de priorité : **nom de fichier**, puis **tags ID3 / FLAC**, puis tags Navidrome (moods, BPM).
- Nom accepté : `8A - 124 - Titre` (anciens fichiers) ou `8A - 124 - Titre Album Artiste - Mood - 72`.
- Tags lus : mood (`TMOO`, `TXXX:MOOD`, `MOOD` en FLAC…), énergie (`TXXX:ENERGY`, ou « Energy 7 » dans le commentaire Mixed In Key), clé (`TKEY` / `INITIALKEY`, en Camelot ou en notation musicale : Am, C#m…), BPM (`TBPM`).
- La lecture se fait en arrière-plan au chargement (début de chaque fichier seulement, ~200 Ko, pochettes sautées) et est mise en cache. Avancement dans l'en-tête. Réglages → « Tags ID3 / FLAC » : noms de tags personnalisés, échelle de l'énergie (0–100, 0–1, 1–10), liste des noms de tags trouvés dans tes fichiers.
- Il faut le proxy (`lancer.bat` / `lancer.sh`) si Navidrome refuse l'accès depuis `index.html` ouvert directement.
- MP3 et FLAC supportés ; m4a/ogg/opus : seulement le nom de fichier et les tags Navidrome.
- Un morceau sans énergie reste visible mais est exclu dès que tu restreins la plage d'énergie.

## Noms de fichiers reconnus
- `12A - 124 - Titre - Artiste - Mood - 70` (format complet)
- `12A - 124 - Titre` ou `12A-124-Titre` (anciens fichiers)
- `15 - 12A - 140 - Titre` (numéro de piste devant, ignoré)
- `titre-15-12a-140bpm` (clé et BPM au milieu ou à la fin, séparés par `-`, `_` ou espace)
Séparateurs `-`, `–`, `—` acceptés. Ce qui n'est pas dans le nom est complété par les tags ID3/FLAC (MP3 et FLAC seulement ; pour un WAV, seul le nom de fichier et les données de Navidrome servent).

## La roue AudioMuse
Les tags et moods que produit AudioMuse-AI (danceable, aggressive, happy, party, relaxed, sad + tags musicnn : rock, house, chill, 80s…) sont rangés en **familles → sous-groupes → tags**, du plus calme (haut) au plus intense. Les alias Essentia.js (`mood_happy`, `calm`, `upbeat`…) et les mots d'émotions (joyful, lonely…) sont reconnus. Les tags que ta bibliothèque contient et qui ne sont pas dans la taxonomie apparaissent dans un secteur **Autres**. Table complète : `docs/tags_audiomuse.md`.
Tags lus dans : le nom de fichier, les tags ID3/FLAC (mood, genre, champs perso, `rock:0.58, pop:0.4` avec scores, ou un champ par tag comme `happy=0.83`) et les moods/genres de Navidrome.

## Page 1 — combo
Clic sur la roue Camelot (multi-sélection) et sur la roue AudioMuse : un tag, un sous-groupe ou une famille entière, combinés en OU ou en ET. Énergie : curseur double + presets. BPM : valeur + tolérance 3–16 %, option ½/×2. Compatibilité de clé : exacte / harmonique / +boost / large. Les secteurs vides sont grisés (comptes en direct). Le score est expliqué au survol. ⇢ = « et après ? » depuis un morceau.

**Playlist depuis la page 1 :** au-dessus des résultats, donne un nom, choisis combien de morceaux prendre (les N premiers du tri en cours, 0 = tous) puis **💾 Créer la playlist dans Navidrome**. Si une playlist du même nom existe, l'app demande avant de la remplacer. Aussi : **＋ Ajouter à la sélection** (pour compléter ou réordonner dans l'onglet Sélection) et **M3U8**.

## Page 2 — parcours d'ambiance
Choisis DÉBUT et FIN sur la roue (ou fixe un morceau avec ⇤ / ⇥), puis renseigne si tu veux BPM, énergie et clé de départ et d'arrivée et le nombre de morceaux entre les deux. Le tracé suit l'ordre calme → intense de la roue. Glisser-déposer pour réordonner.
- **Énergie vide = automatique** (aucune contrainte). Avant, elle était figée à 50 et pesait autant que l'ambiance.
- **Limites strictes** : écart BPM max, écart d'énergie max, distance d'ambiance max (stricte / moyenne / large), et « seulement les morceaux avec tags ». Si un pas n'a aucun morceau dans les limites, elles sont élargies (×2, puis levées) et l'app l'indique.
- Les poids ne comptent plus que pour les critères actifs (ambiance si la roue est choisie, BPM si renseigné, énergie si renseignée, clé toujours).
- **Roue agrandie** : colonne plus large, boutons − / + / 1:1, Ctrl + molette, glisser pour se déplacer, **⛶ Agrandir** (plein écran, Échap pour fermer). Les boutons A · DÉBUT, B · FIN et ▶ Générer sont dans la barre de la roue.

## Page 3 — à traiter, déjà traité, scripts
**1 · Que chercher.** Deux modes :
- *Données manquantes* : champs absents partout (ni nom, ni tags, ni Navidrome), au choix clé, BPM, énergie, mood, titre ; « au moins un » ou « tous ». Ex. clé présente mais BPM absent = BPM seul coché.
- *À écrire dans le nom* : l'info existe dans les tags / Navidrome mais pas dans le nom du fichier.

**2 · Ignorer ce qui est déjà traité.** Un nom est « traité » s'il contient tous les champs cochés (clé + BPM + énergie par défaut). Tu peux aussi exclure des types de fichiers (wav, mp3…), des dossiers (texte contenu dans le chemin, un par ligne), limiter à une playlist Navidrome, et **marquer** des morceaux comme traités (mémorisé). Types exclus, dossiers exclus et morceaux marqués ne sont plus relus par le scan des tags.

**3 · Sorties.** Playlists Navidrome à nom spécial (choix des playlists cochées), M3U8, liste de chemins, CSV détaillé (nom actuel / nom proposé).

**Renommer / écrire les tags.** Un navigateur ne peut pas modifier tes fichiers : l'app génère deux scripts, en **simulation par défaut**.
- `renommer.ps1` (PowerShell) : renomme en `clé - BPM - titre - mood - énergie` sans répéter ce qui est déjà dans le nom. Appliquer : `.\renommer.ps1 -Apply` ; annuler : `.\renommer.ps1 -Undo` (journal `camelotmood_renommages.log`). N'écrase jamais un fichier existant.
- `ecrire_tags.py` (Python + `pip install mutagen`) : écrit clé, BPM, énergie, mood dans les tags mp3 / wav / flac, sans remplacer l'existant (`--force` pour remplacer). Appliquer : `python ecrire_tags.py --apply`.
Il faut les vrais chemins (voir plus bas) ; après un renommage, relance un scan dans Navidrome.
Seuls les champs connus sont écrits : une valeur manquante (ex. BPM) doit d'abord être calculée par ton analyseur (AudioMuse, Essentia, Rekordbox) sur la liste exportée.

## Vrais chemins à l'export (sans « Report Real Path »)
À l'export M3U8 / CSV, CamelotMood peut lire le vrai chemin de chaque fichier via l'API native de Navidrome (la même source que « Get Info »). Réglages → « Chemins réels à l'export » : *Auto* (seulement si les chemins reçus sont factices), *Toujours* ou *Jamais*.
Le mot de passe est demandé au moment de l'export, gardé en mémoire le temps de la session, jamais enregistré. Compte admin requis. Avec `serve.py` (à relancer, il relaie maintenant aussi `/auth` et `/api`), pas de problème CORS.

## Chemins faux dans les M3U (Harmonic Studio, Rekordbox…)
Par défaut, Navidrome ne renvoie pas le vrai chemin aux applications : il le **reconstruit** sous la forme `Artiste\Album\03 - Titre.mp3`. CamelotMood le détecte et l'affiche dans la barre d'état.
Correction : dans Navidrome (compte admin) → menu → **Players** → ligne **CamelotMood** → activer **Report Real Path**. Dans CamelotMood, clique ⟳ pour recharger la bibliothèque, puis réexporte le M3U.
Champ « Préfixe des chemins » (Réglages) : laisse-le **vide** si Navidrome renvoie déjà `E:\...` ; mets `D:\Music\` pour ajouter un début à des chemins relatifs ; ou `/music => E:\Musique` pour remplacer le début d'un chemin Docker.
Un bénéfice en plus : avec les vrais chemins, CamelotMood relit aussi la clé et le BPM dans les vrais noms de fichiers.

## Export
Enregistrer dans Navidrome (playlist), M3U8, CSV, TXT. Pour Rekordbox/CDJ : renseigne le *préfixe des chemins* (ex. `D:\Music\`) dans les Réglages.

## Lecteur
Pitch ±16 % avec keylock, écoute de transition (fin de A + début de B), saut au milieu, indicateur de compatibilité avec le morceau suivant. Raccourcis : espace, ←/→ (±10 s), N / P.
