#!/usr/bin/env python3
"""
Génère les 24 fiches du calendrier de l'avent musical (jour-01.md à jour-24.md),
un README.md et un calendrier.json récapitulatif.

Chaque jour associe :
- un style d'artiste à imiter (ambiance/instrumentation, pas de paroles/œuvres copiées)
- un message bienveillant à faire passer dans le morceau
- une durée cible et des pistes concrètes pour le prompt (Suno/Udio/MusicGen...)

Lancer : python3 generate.py
"""
import json
import os

JOURS = [
    {"style": "Ludovico Einaudi (piano minimaliste)", "theme": "La gratitude", "message": "Dire merci à ceux qui nous entourent, même pour les petites choses.", "ambiance": "piano doux, cordes en fond, tempo lent"},
    {"style": "Daft Punk (électro festive)", "theme": "Le partage", "message": "Ce qu'on partage grandit, ce qu'on garde pour soi rétrécit.", "ambiance": "synthés vintage, groove dansant, énergique"},
    {"style": "Yann Tiersen (Amélie Poulain)", "theme": "L'émerveillement", "message": "S'étonner des petites merveilles du quotidien.", "ambiance": "accordéon, piano, clochettes, tempo léger"},
    {"style": "Bon Iver (folk atmosphérique)", "theme": "L'écoute", "message": "Prendre le temps d'écouter vraiment l'autre.", "ambiance": "voix feutrées, guitare, nappes chaudes"},
    {"style": "Stevie Wonder (soul/funk lumineuse)", "theme": "La joie", "message": "La joie se multiplie quand on la partage.", "ambiance": "cuivres, basse groovy, tempo entraînant"},
    {"style": "Max Richter (néoclassique ambient)", "theme": "La patience", "message": "Les plus belles choses prennent du temps.", "ambiance": "cordes, piano, textures ambient, tempo très lent"},
    {"style": "Pharrell Williams (pop solaire)", "theme": "L'optimisme", "message": "Même dans le froid de l'hiver, on peut choisir de voir la lumière.", "ambiance": "claps, cuivres, voix chaleureuse, tempo vif"},
    {"style": "Explosions in the Sky (post-rock instrumental)", "theme": "Le courage", "message": "Oser avancer même quand on a peur.", "ambiance": "guitares en crescendo, batterie progressive", },
    {"style": "Édith Piaf (chanson française)", "theme": "L'amour familial", "message": "La famille est un refuge, où qu'on aille.", "ambiance": "accordéon, voix expressive, orchestre léger"},
    {"style": "Hans Zimmer (musique de film épique)", "theme": "L'entraide", "message": "Ensemble, on va plus loin que seul.", "ambiance": "cordes amples, percussions, montée en puissance"},
    {"style": "Norah Jones (jazz feutré)", "theme": "Le calme", "message": "S'accorder une pause et respirer, c'est déjà prendre soin de soi.", "ambiance": "piano jazz, contrebasse, voix douce, tempo lent"},
    {"style": "The Beatles (pop rétro joyeuse)", "theme": "L'amitié", "message": "Un bon ami rend les jours difficiles plus légers.", "ambiance": "guitares, harmonies vocales, tempo moyen"},
    {"style": "Ólafur Arnalds (piano/électro nordique)", "theme": "L'espoir", "message": "Même la nuit la plus longue finit par laisser place au jour.", "ambiance": "piano, textures électroniques douces, tempo lent"},
    {"style": "Earth, Wind & Fire (funk festif)", "theme": "La célébration", "message": "Célébrer ensemble ce qui nous rassemble.", "ambiance": "cuivres, choeurs, groove dansant"},
    {"style": "Erik Satie (piano minimaliste)", "theme": "La simplicité", "message": "Le bonheur se cache souvent dans les choses simples.", "ambiance": "piano seul, épuré, tempo libre"},
    {"style": "Vangelis (synthé planant)", "theme": "La curiosité", "message": "Chaque découverte commence par une question.", "ambiance": "nappes synthés, arpèges, tempo moyen"},
    {"style": "Aretha Franklin (soul puissante)", "theme": "Le respect", "message": "Respecter les autres, c'est se respecter soi-même.", "ambiance": "voix puissante, orgue, section rythmique soul"},
    {"style": "Joe Hisaishi (musique de film japonaise)", "theme": "L'émotion partagée", "message": "Pleurer ou rire ensemble rapproche plus que les mots.", "ambiance": "orchestre, piano, mélodie lyrique, tempo moyen"},
    {"style": "Jack Johnson (folk acoustique ensoleillée)", "theme": "La gratitude envers la nature", "message": "Prendre soin de la nature, c'est prendre soin de nous.", "ambiance": "guitare acoustique, percussions légères, tempo détendu"},
    {"style": "Clint Mansell (minimalisme orchestral)", "theme": "La persévérance", "message": "Chaque pas compte, même les plus petits.", "ambiance": "cordes répétitives, montée en intensité progressive"},
    {"style": "Michael Jackson (pop/funk énergique)", "theme": "Le dépassement de soi", "message": "Devenir meilleur, un jour après l'autre.", "ambiance": "groove funky, cuivres, tempo dynamique"},
    {"style": "Agnes Obel (chant/piano intimiste)", "theme": "La tendresse", "message": "Un geste tendre peut changer une journée entière.", "ambiance": "piano, voix feutrée, cordes discrètes, tempo lent"},
    {"style": "John Williams (musique de film orchestrale)", "theme": "L'émerveillement collectif", "message": "La magie de Noël, c'est surtout la magie d'être ensemble.", "ambiance": "orchestre complet, thème mémorable, tempo moyen à ample"},
    {"style": "Sufjan Stevens (folk orchestrale de Noël)", "theme": "La paix", "message": "Souhaiter la paix et la douceur à tous, sans exception.", "ambiance": "cordes, choeurs, instruments de Noël, tempo doux"},
]

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

README = """# 🎄 Calendrier de l'Avent musical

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
{table_rows}

## Note sur le style

« Dans le style de » désigne ici une **ambiance et une instrumentation inspirées**
(tempo, instruments, texture sonore), pas une reproduction d'une œuvre précise —
pour rester respectueux des droits d'auteur et garder un vrai geste créatif original.
"""

def build():
    jours_dir = os.path.join(OUT_DIR, "jours")
    os.makedirs(jours_dir, exist_ok=True)

    table_rows = []
    index = []

    for i, j in enumerate(JOURS, start=1):
        num = f"{i:02d}"
        fiche = f"""# Jour {i} — {j['theme']}

**Style (ambiance de) :** {j['style']}
**Message bienveillant à transmettre :** {j['message']}
**Ambiance musicale :** {j['ambiance']}
**Durée cible :** 1 min 30 à 2 min 30

## Prompt suggéré (outil de génération musicale)

> Morceau instrumental {('et vocal ' if 'voix' in j['ambiance'] or 'chœur' in j['ambiance'] or 'choeur' in j['ambiance'] else '')}d'environ 2 minutes,
> dans l'esprit de {j['style']} : {j['ambiance']}.
> L'ambiance générale doit évoquer « {j['theme'].lower()} » et transmettre, sans forcément
> de paroles explicites, ce message : {j['message']}

## Checklist
- [ ] Morceau généré/composé
- [ ] Écoute et validation (durée, ambiance, cohérence avec le message)
- [ ] Export dans `musiques/jour-{num}.mp3`
- [ ] Ajout au site/app du calendrier de l'avent
"""
        with open(os.path.join(jours_dir, f"jour-{num}.md"), "w", encoding="utf-8") as f:
            f.write(fiche)

        table_rows.append(f"| {i} | {j['style']} | {j['theme']} | {j['message']} |")
        index.append({
            "jour": i,
            "style": j["style"],
            "theme": j["theme"],
            "message": j["message"],
            "ambiance": j["ambiance"],
            "fichier_fiche": f"jours/jour-{num}.md",
            "fichier_audio": f"musiques/jour-{num}.mp3",
            "termine": False,
        })

    with open(os.path.join(OUT_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write(README.format(table_rows="\n".join(table_rows)))

    with open(os.path.join(OUT_DIR, "calendrier.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    print(f"{len(JOURS)} fiches générées dans {jours_dir}")

if __name__ == "__main__":
    build()
