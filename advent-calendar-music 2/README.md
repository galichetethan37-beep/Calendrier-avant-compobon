# 🎄 Calendrier de l'Avent musical

24 jours, 24 morceaux à composer, chacun **dans le style d'un artiste** (ambiance et
instrumentation — jamais une copie de ses œuvres) et porteur d'**un message bienveillant**.

## Voir le calendrier en ligne (GitHub Pages)

Ce dépôt contient un site statique (`index.html`) : une case par jour, qui s'ouvre
automatiquement à la bonne date et affiche le message, le style et le lecteur audio.

1. Sur GitHub, va dans **Settings → Pages**.
2. Source : **Deploy from a branch**, branche `main`, dossier `/ (root)`.
3. Enregistre : le site apparaît après ~1 minute à `https://<ton-pseudo>.github.io/<nom-du-dépôt>/`.

> L'erreur « File not found » de GitHub Pages veut dire qu'il n'y a pas de fichier
> `index.html` à la racine servie — c'est justement ce fichier qui le corrige.

## Comment utiliser ce dépôt

1. Chaque jour, ouvre la fiche `jours/jour-XX.md` correspondante.
2. Utilise le prompt suggéré dans un outil de génération musicale (Suno, Udio, MusicGen...)
   ou comme base d'inspiration pour composer toi-même.
3. Dépose le fichier audio final dans `musiques/jour-XX.mp3`, nommé exactement comme indiqué
   dans la fiche (ex. `musiques/jour-01.mp3`).
4. Coche la case dans `calendrier.json` une fois le morceau terminé.

## Structure du dépôt

```
advent-calendar-music/
├── index.html            # le site du calendrier (à servir via GitHub Pages)
├── README.md
├── generate.py            # régénère les fiches si tu modifies la liste des jours
├── calendrier.json        # récapitulatif machine-readable (style, thème, message)
├── musiques/               # dépose ici les .mp3 finaux (jour-01.mp3, jour-02.mp3, ...)
└── jours/
    ├── jour-01.md
    ├── jour-02.md
    └── ...
```

## Vue d'ensemble des 24 jours

| Jour | Style (ambiance de...) | Thème | Message bienveillant |
|---|---|---|---|
| 1 | Ludovico Einaudi (piano minimaliste) | La gratitude | Dire merci à ceux qui nous entourent, même pour les petites choses. |
| 2 | Daft Punk (électro festive) | Le partage | Ce qu'on partage grandit, ce qu'on garde pour soi rétrécit. |
| 3 | Yann Tiersen (Amélie Poulain) | L'émerveillement | S'étonner des petites merveilles du quotidien. |
| 4 | Bon Iver (folk atmosphérique) | L'écoute | Prendre le temps d'écouter vraiment l'autre. |
| 5 | Stevie Wonder (soul/funk lumineuse) | La joie | La joie se multiplie quand on la partage. |
| 6 | Max Richter (néoclassique ambient) | La patience | Les plus belles choses prennent du temps. |
| 7 | Pharrell Williams (pop solaire) | L'optimisme | Même dans le froid de l'hiver, on peut choisir de voir la lumière. |
| 8 | Explosions in the Sky (post-rock instrumental) | Le courage | Oser avancer même quand on a peur. |
| 9 | Édith Piaf (chanson française) | L'amour familial | La famille est un refuge, où qu'on aille. |
| 10 | Hans Zimmer (musique de film épique) | L'entraide | Ensemble, on va plus loin que seul. |
| 11 | Norah Jones (jazz feutré) | Le calme | S'accorder une pause et respirer, c'est déjà prendre soin de soi. |
| 12 | The Beatles (pop rétro joyeuse) | L'amitié | Un bon ami rend les jours difficiles plus légers. |
| 13 | Ólafur Arnalds (piano/électro nordique) | L'espoir | Même la nuit la plus longue finit par laisser place au jour. |
| 14 | Earth, Wind & Fire (funk festif) | La célébration | Célébrer ensemble ce qui nous rassemble. |
| 15 | Erik Satie (piano minimaliste) | La simplicité | Le bonheur se cache souvent dans les choses simples. |
| 16 | Vangelis (synthé planant) | La curiosité | Chaque découverte commence par une question. |
| 17 | Aretha Franklin (soul puissante) | Le respect | Respecter les autres, c'est se respecter soi-même. |
| 18 | Joe Hisaishi (musique de film japonaise) | L'émotion partagée | Pleurer ou rire ensemble rapproche plus que les mots. |
| 19 | Jack Johnson (folk acoustique ensoleillée) | La gratitude envers la nature | Prendre soin de la nature, c'est prendre soin de nous. |
| 20 | Clint Mansell (minimalisme orchestral) | La persévérance | Chaque pas compte, même les plus petits. |
| 21 | Michael Jackson (pop/funk énergique) | Le dépassement de soi | Devenir meilleur, un jour après l'autre. |
| 22 | Agnes Obel (chant/piano intimiste) | La tendresse | Un geste tendre peut changer une journée entière. |
| 23 | John Williams (musique de film orchestrale) | L'émerveillement collectif | La magie de Noël, c'est surtout la magie d'être ensemble. |
| 24 | Sufjan Stevens (folk orchestrale de Noël) | La paix | Souhaiter la paix et la douceur à tous, sans exception. |

## Note sur le style

« Dans le style de » désigne ici une **ambiance et une instrumentation inspirées**
(tempo, instruments, texture sonore), pas une reproduction d'une œuvre précise —
pour rester respectueux des droits d'auteur et garder un vrai geste créatif original.
