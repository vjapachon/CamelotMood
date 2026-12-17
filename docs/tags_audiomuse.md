# Roue AudioMuse : tags, moods et alias reconnus

> Taxonomie de départ construite de mémoire à partir des tags qu'AudioMuse-AI produit (6 « features » danceable / aggressive / happy / party / relaxed / sad + les 50 tags musicnn). Vérifie la liste de ta version : les tags absents de cette table apparaissent tout seuls dans le secteur **Autres** de la roue, et tu peux ajouter tes propres alias dans Réglages (JSON).

La roue va du **plus calme (en haut) au plus intense** : le tracé de la page 2 suit cet ordre. La famille *Contexte* (voix, époque) sert de filtre mais pas de tracé.

| Famille | Sous-groupe | Tag (roue) | Alias reconnus (Essentia.js, émotions, variantes) |
|---|---|---|---|
| Calme | Détente | **relaxed** | mood_relaxed, relaxing, calm, soft, meditative, slow, peaceful, serene, content, trusting |
| Calme | Détente | **chill** | chill out |
| Calme | Détente | **chillout** | chill-out, lounge |
| Calme | Détente | **mellow** | — |
| Calme | Détente | **easy listening** | easy, smooth |
| Calme | Ambiances | **ambient** | soundscape, atmospheric |
| Calme | Ambiances | **acoustic** | mood_acoustic |
| Calme | Ambiances | **beautiful** | romantic, love, loving, dream, dreamy |
| Calme | Ambiances | **instrumental** | voice_instrumental |
| Folk & Blues | Mélancolie | **sad** | mood_sad, melancholic, melancholy, emotional, ballad, depressing, lonely, depressed, despair, grief, hurt, guilty, ashamed, vulnerable, empty |
| Folk & Blues | Folk | **folk** | — |
| Folk & Blues | Folk | **country** | — |
| Folk & Blues | Folk | **guitar** | — |
| Folk & Blues | Blues & Soul | **blues** | — |
| Folk & Blues | Blues & Soul | **soul** | — |
| Folk & Blues | Blues & Soul | **jazz** | — |
| Pop & Groove | Humeur | **happy** | mood_happy, positive, upbeat, uplifting, fun, funny, summer, joyful, cheerful, optimistic, hopeful, inspired, inspiring, proud, confident, thankful |
| Pop & Groove | Humeur | **catchy** | hook |
| Pop & Groove | Humeur | **sexy** | sensual, aroused |
| Pop & Groove | Pop | **pop** | — |
| Pop & Groove | Pop | **indie pop** | — |
| Pop & Groove | Groove | **funk** | — |
| Pop & Groove | Groove | **rnb** | r&b, r and b, rhythm and blues |
| Pop & Groove | Groove | **hip-hop** | hip hop, hiphop, rap |
| Danse | Fête | **party** | mood_party, festive, playful, excited, eager, energetic, fast, action |
| Danse | Fête | **danceable** | danceability, groovy |
| Danse | Fête | **dance** | — |
| Danse | Électro | **electronic** | mood_electronic |
| Danse | Électro | **electronica** | — |
| Danse | Électro | **electro** | — |
| Danse | Électro | **house** | — |
| Danse | Électro | **experimental** | — |
| Rock | Indie | **alternative** | — |
| Rock | Indie | **indie** | — |
| Rock | Indie | **indie rock** | — |
| Rock | Rock | **rock** | — |
| Rock | Rock | **classic rock** | — |
| Rock | Rock | **alternative rock** | — |
| Rock | Rock | **progressive rock** | prog rock, progressive |
| Rock | Rock | **hard rock** | — |
| Rock | Dur | **punk** | — |
| Rock | Dur | **heavy metal** | heavy |
| Rock | Dur | **metal** | — |
| Rock | Dur | **aggressive** | mood_aggressive, angry, furious, mad, hostile, rage |
| Contexte | Voix | **female vocalists** | female vocalist, female vocals |
| Contexte | Voix | **male vocalists** | male vocalist, male vocals |
| Contexte | Époque | **60s** | — |
| Contexte | Époque | **70s** | — |
| Contexte | Époque | **80s** | — |
| Contexte | Époque | **90s** | — |
| Contexte | Époque | **00s** | — |
| Contexte | Époque | **oldies** | — |

## Où l'app lit les tags

Pour chaque morceau, tous ces champs sont fusionnés :
- le champ *mood* du nom de fichier (`... - happy, house - 72`) ;
- les tags ID3 / FLAC : `TMOO`, `MOOD`, genre (`TCON`), grouping, et tout champ perso dont le nom contient tag, genre, style, mood, feature, audiomuse, musicnn… ;
- les moods et genres que Navidrome expose ;
- les champs « un tag par feature » : `TXXX:happy=0.83`, `TXXX:mood_party=0.7`, `danceability`… (la valeur est le score).

Format avec scores (type `mood_vector` d'AudioMuse) : `rock:0.58, pop:0.43, sad:0.1`. Les tags sous le seuil (Réglages, 25 % par défaut) sont ignorés ; la force du tag compte dans le score de la page 1.

## Essentia.js

Les sorties des modèles `mood_happy`, `mood_sad`, `mood_aggressive`, `mood_relaxed`, `mood_party`, `mood_acoustic`, `mood_electronic`, `danceability`, `voice_instrumental` et les tags MTG-Jamendo (`calm`, `upbeat`, `melancholic`, `energetic`…) sont reconnus via la colonne alias. Ceux qui n'ont pas d'équivalent (`dark`, `epic`, `dramatic`…) tombent dans **Autres**.

## Énergie (0–100)

Lue dans le nom de fichier (dernier champ) ou dans un tag `ENERGY` (échelle réglable : auto, 0–100, 0–1, 1–10). Un commentaire Mixed In Key « Energy 7 » donne 70. Avec Essentia, énergie = (arousal − 1) / 8 × 100.

