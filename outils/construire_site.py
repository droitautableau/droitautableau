#!/usr/bin/env python3
"""Construit le site droitautableau.fr (pages HTML statiques) à la racine du dépôt.

Pour ajouter une vidéo : ajouter une entrée dans COURS ou METHODES, puis relancer
    python3 construire_site.py
"""
from pathlib import Path
from html import escape

SORTIE = Path(__file__).resolve().parent.parent  # racine du dépôt = racine du site
DOMAINE = "https://droitautableau.fr"
YOUTUBE = "https://www.youtube.com/@DroitauTableau"
TIKTOK = "https://www.tiktok.com/@droitautableau"
INSTAGRAM = "https://www.instagram.com/droitautableau"
MAIL = "contact@droitautableau.fr"
# Jeton Cloudflare Web Analytics (tableau de bord Cloudflare > Web Analytics). Vide = pas de statistiques.
CLOUDFLARE_TOKEN = "dcc2d9e8d9ec4beea6d0b43680309280"

# Liste mail (Kit, plan gratuit) : numéro du formulaire Kit (Grow > Landing Pages & Forms > le formulaire,
# le nombre dans l'adresse). Vide = pas de page « Fiches gratuites » ni de formulaire sur le site.
KIT_FORM_ID = "10277951"
# Page cachée où l'email de bienvenue de Kit renvoie : toutes les fiches « l'essentiel » à télécharger.
# Nom difficile à deviner, page non référencée (noindex, absente du plan du site).
PAGE_FICHES_RECUES = "fiches-essentiel-a7k3.html"
# Fiches gratuites « l'essentiel » (une par vidéo). pdf = chemin dans le dépôt (dossier fiches/).
# id = même id que le cours (lien fiches.html?f=<id> sous chaque vidéo). Les PDF sont faits dans le projet (fiches-essentiel/).
FICHES = [
    {"id": "etat", "titre": "L'État", "matiere": "constit", "pdf": "fiches/etat.pdf"},
    {"id": "formes-etat", "titre": "Les formes de l'État", "matiere": "constit", "pdf": "fiches/formes-etat.pdf"},
    {"id": "souverainete", "titre": "La souveraineté nationale et populaire", "matiere": "constit", "pdf": "fiches/souverainete.pdf"},
    {"id": "constitution", "titre": "La Constitution et la pyramide des normes", "matiere": "constit", "pdf": "fiches/constitution.pdf"},
    {"id": "separation-pouvoirs", "titre": "La séparation des pouvoirs", "matiere": "constit", "pdf": "fiches/separation-pouvoirs.pdf"},
    {"id": "ve-republique", "titre": "Le régime de la Ve République", "matiere": "constit", "pdf": "fiches/ve-republique.pdf"},
    {"id": "president-republique", "titre": "Le président de la République", "matiere": "constit", "pdf": "fiches/president.pdf"},
    {"id": "personnalite-juridique", "titre": "La personnalité juridique", "matiere": "civil", "pdf": "fiches/personnalite-juridique.pdf"},
    {"id": "etat-civil-nom", "titre": "L'état civil et le nom de famille", "matiere": "civil", "pdf": "fiches/etat-civil-nom.pdf"},
    {"id": "prenom-sexe-domicile-nationalite", "titre": "Le prénom, le sexe, le domicile et la nationalité", "matiere": "civil", "pdf": "fiches/prenom-sexe-domicile-nationalite.pdf"},
    {"id": "droits-personnalite", "titre": "Les droits de la personnalité", "matiere": "civil", "pdf": "fiches/droits-personnalite.pdf"},
    {"id": "corps-humain", "titre": "Le respect du corps humain", "matiere": "civil", "pdf": "fiches/corps-humain.pdf"},
    {"id": "mineur", "titre": "Le mineur", "matiere": "civil", "pdf": "fiches/mineur.pdf"},
    {"id": "trois-heritages", "titre": "Rome, l'Église et les Germains : les trois héritages", "matiere": "histoire", "pdf": "fiches/trois-heritages.pdf"},
    {"id": "qu-est-ce-que-le-droit", "titre": "Qu'est-ce que le droit ? La règle de droit", "matiere": "intro", "pdf": "fiches/qu-est-ce-que-le-droit.pdf"},
    {"id": "organisation-justice", "titre": "L'organisation de la justice", "matiere": "institutions", "pdf": "fiches/organisation-justice.pdf"},
    {"id": "pouvoir-etat", "titre": "Le pouvoir politique et l'État", "matiere": "sciencepo", "pdf": "fiches/pouvoir-etat.pdf"},
    {"id": "sources-du-droit", "titre": "Les sources du droit", "matiere": "intro", "pdf": "fiches/sources-du-droit.pdf"},
    {"id": "societe-internationale", "titre": "La société internationale et ses acteurs", "matiere": "ri", "pdf": "fiches/societe-internationale.pdf"},
    {"id": "gouvernement-parlement", "titre": "Gouvernement et Parlement : censure, 49.3, dissolution", "matiere": "constit", "pdf": "fiches/gouvernement-parlement.pdf"},
    {"id": "conseil-constitutionnel", "titre": "Le Conseil constitutionnel et la QPC", "matiere": "constit", "pdf": "fiches/conseil-constitutionnel.pdf"},
    {"id": "democratie-suffrage", "titre": "La démocratie et le suffrage", "matiere": "constit", "pdf": "fiches/democratie-suffrage.pdf"},
    {"id": "regimes-etrangers", "titre": "Les régimes étrangers", "matiere": "constit", "pdf": "fiches/regimes-etrangers.pdf"},
    {"id": "histoire-constitutionnelle", "titre": "L'histoire constitutionnelle de la France", "matiere": "constit", "pdf": "fiches/histoire-constitutionnelle.pdf"},
    {"id": "rois-merovingiens", "titre": "La royauté mérovingienne", "matiere": "histoire", "pdf": "fiches/rois-merovingiens.pdf"},
    {"id": "carolingiens", "titre": "Les Carolingiens", "matiere": "histoire", "pdf": "fiches/carolingiens.pdf"},
    {"id": "majeurs-proteges", "titre": "Les majeurs protégés", "matiere": "civil", "pdf": "fiches/majeurs-proteges.pdf"},
    {"id": "personnes-morales", "titre": "Les personnes morales", "matiere": "civil", "pdf": "fiches/personnes-morales.pdf"},
    {"id": "loi-temps-preuve", "titre": "La loi dans le temps et la preuve", "matiere": "intro", "pdf": "fiches/loi-temps-preuve.pdf"},
    {"id": "proces-professions", "titre": "Les principes du procès et les professions de justice", "matiere": "institutions", "pdf": "fiches/proces-professions.pdf"},
    {"id": "dissertation-methode", "titre": "La dissertation juridique : la méthode", "matiere": "methodo", "pdf": "fiches/dissertation-methode.pdf"},
]
# Fiches préparées d'avance (PDF déjà dans fiches/) mais PAS affichées tant que la vidéo n'est pas sortie.
# Le jour de la sortie : déplacer la ligne dans FICHES (et ajouter le cours dans COURS), puis reconstruire.
FICHES_A_VENIR = [
    {"id": "elections-partis", "titre": "Élections, partis et comportement électoral", "matiere": "sciencepo", "pdf": "fiches/elections-partis.pdf"},
]
FICHES_PAR_ID = {f["id"]: f for f in FICHES}

ICONES = {
    "youtube": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.2 3.6-6.2 3.6z"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.53.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg>',
    "livre": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 3h7a3 3 0 0 1 2 .8A3 3 0 0 1 15 3h5a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1h-5a2 2 0 0 0-2 2h-2a2 2 0 0 0-2-2H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zm1 2v12h4a4 4 0 0 1 2 .5V6a1 1 0 0 0-1-1H5zm10 0a1 1 0 0 0-1 1v11.5a4 4 0 0 1 2-.5h3V5h-4z"/></svg>',
    "stylo": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.3 2.3a1 1 0 0 1 1.4 0l4 4a1 1 0 0 1 0 1.4l-12 12a1 1 0 0 1-.5.3l-5 1a1 1 0 0 1-1.2-1.2l1-5a1 1 0 0 1 .3-.5l12-12zM17 4.4 5.9 15.5l-.6 3.2 3.2-.6L19.6 7 17 4.4z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.3 5.5a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z"/></svg>',
    "journal": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h13a1 1 0 0 1 1 1v3h2a1 1 0 0 1 1 1v9a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V5a1 1 0 0 1 1-1zm1 2v12a1 1 0 0 0 1 1h10.2a3 3 0 0 1-.2-1V6H5zm13 4v8a1 1 0 0 0 2 0v-8h-2zM7 8h7v2H7V8zm0 4h7v2H7v-2zm0 4h5v2H7v-2z"/></svg>',
    "fiche": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2h8l6 6v13a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zm1 2v16h11V9h-5V4H7zm8 .4V7h2.6L15 4.4zM11.5 10.5h2v4.1l1.3-1.3 1.4 1.4-3.7 3.7-3.7-3.7 1.4-1.4 1.3 1.3v-4.1z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.4V17h16V7.4l-7.4 5.4a1 1 0 0 1-1.2 0L4 7.4zM5.7 7l6.3 4.6L18.3 7H5.7z"/></svg>',
}

# Matières : nom affiché, classe CSS du badge, couleur du bandeau des miniatures
MATIERES = {
    "constit": ("Droit constitutionnel", "#F28C6B"),
    "civil": ("Droit civil", "#8FC7E8"),
    "histoire": ("Histoire des institutions", "#D9B45A"),
    "intro": ("Introduction au droit", "#CDE46B"),
    "institutions": ("Institutions juridictionnelles", "#8E9CF5"),
    "sciencepo": ("Science politique", "#C9CED6"),
    "ri": ("Relations internationales", "#EE5FE8"),
    "methodo": ("Méthodologie", "#E1C08C"),
}

# publie = date et heure de mise en ligne (heure de Paris) : sert à afficher « il y a 3 heures » ou « hier »
# url = lien exact de la vidéo YouTube (en attendant : la page des vidéos de la chaîne)
COURS = [
    {
        "id": "etat",
        "matiere": "constit", "niveau": "L1",
        "titre": "L'État en droit constitutionnel : le cours complet",
        "image": "img/etat.jpg", "duree": "8:10", "date": "17 octobre 2026", "publie": "2026-10-17T12:00:00+02:00",
        "url": "https://youtu.be/wr3pwngFDDI",
        "resume": "Qu'est-ce qu'un État en droit ? Les trois éléments constitutifs, la reconnaissance et la personnalité morale, avec les auteurs à citer et les pièges classiques du partiel.",
        "notions": [
            "Les définitions de l'État : Carré de Malberg, Weber, Kelsen et la convention de Montevideo (1933)",
            "Pourquoi obéir à l'État : contrat social ou rapport de force",
            "Les trois éléments : la population, le territoire, la puissance publique et la souveraineté",
            "La reconnaissance : constitutive ou déclarative (avis n° 1 de la commission Badinter, 1991)",
            "La personnalité morale de l'État et sa continuité (l'affaire des emprunts russes)",
        ],
        "exemples": "Sealand, le Vatican, l'ordre de Malte, le Somaliland",
        "chapitres": [
            ("0:00", "Sealand est-il un État ?"), ("0:41", "Pourquoi commencer par l'État"),
            ("1:15", "Pourquoi obéir à l'État ?"), ("1:52", "Les définitions de l'État"),
            ("3:11", "La population"), ("3:50", "Le territoire"),
            ("4:26", "La puissance publique et la souveraineté"), ("5:11", "La reconnaissance"),
            ("6:00", "La personnalité morale"), ("6:40", "Verdict sur Sealand"),
            ("7:24", "Récap et conseil pour le partiel"),
        ],
    },
    {
        "id": "formes-etat",
        "matiere": "constit", "niveau": "L1",
        "titre": "État unitaire, fédéral, confédération : le cours complet",
        "image": "img/formes-etat.jpg", "duree": "8:13", "date": "21 octobre 2026", "publie": "2026-10-21T12:00:00+02:00",
        "url": "https://youtu.be/i01Q7joVDEY",
        "resume": "Tout le chapitre sur les formes de l'État à partir d'un seul critère, le nombre de centres de pouvoir politique, avec les trois pièges qui tombent chaque année.",
        "notions": [
            "L'État unitaire : centralisation, déconcentration, décentralisation (art. 72 de la Constitution, lois Defferre de 1982, révision de 2003)",
            "Déconcentration ou décentralisation : la seule question à se poser, « qui nomme ? »",
            "L'État régional : Italie, Espagne, Écosse",
            "La confédération : un traité, des États souverains, l'unanimité, le droit de retrait",
            "L'État fédéral et les trois principes de Georges Scelle : superposition, autonomie, participation",
            "L'Union européenne : fédération ou confédération ?",
        ],
        "exemples": "les États-Unis, l'Allemagne et ses Länder, la Suisse, la Belgique",
        "chapitres": [
            ("0:00", "Le critère"), ("0:17", "L'État unitaire"), ("0:48", "Déconcentration"),
            ("1:09", "Décentralisation"), ("1:53", "Piège n° 1 : déconcentration ou décentralisation"),
            ("2:10", "L'État régional"), ("2:31", "La confédération"), ("3:23", "L'État fédéral"),
            ("4:08", "Les 3 principes de Scelle"), ("5:31", "Pièges n° 2 et n° 3"),
            ("6:06", "L'Union européenne"), ("6:45", "4 exemples pour tout fixer"),
            ("7:03", "Récap"), ("7:25", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "souverainete",
        "matiere": "constit", "niveau": "L1",
        "titre": "Souveraineté nationale et souveraineté populaire : le cours complet",
        "image": "img/souverainete.jpg", "duree": "8:16", "date": "25 octobre 2026", "publie": "2026-10-25T12:15:00+01:00",
        "url": "https://youtu.be/K6YmtPLtcwg",
        "resume": "À qui appartient la souveraineté ? Sieyès contre Rousseau, les conséquences de chaque théorie, et la synthèse de l'article 3 de la Constitution de 1958.",
        "notions": [
            "Le piège de départ : souveraineté de l'État ou souveraineté dans l'État",
            "La souveraineté nationale (Sieyès) : régime représentatif, électorat-fonction, mandat représentatif",
            "La souveraineté populaire (Rousseau) : démocratie directe, électorat-droit, mandat impératif, référendum",
            "Les Constitutions de 1791 et de 1793, et les limites de chaque théorie",
            "L'article 3 de la Constitution de 1958, l'article 27 et l'interdiction du mandat impératif",
            "Pour une copie excellente : CC 6 novembre 1962, décision Maastricht du 9 avril 1992, Carré de Malberg",
        ],
        "exemples": "le député de Lille, les Constitutions de 1791 et 1793",
        "chapitres": [
            ("0:00", "À qui appartient la souveraineté ?"), ("0:23", "Piège n° 1 : souveraineté de l'État ou dans l'État"),
            ("0:41", "Un peu d'histoire : Bodin, 1789"), ("1:01", "La souveraineté nationale (Sieyès)"),
            ("1:30", "Ses 4 conséquences"), ("2:24", "La souveraineté populaire (Rousseau)"),
            ("2:46", "Ses 4 conséquences"), ("3:29", "La Constitution de 1793"),
            ("3:49", "Les limites de chaque théorie"), ("4:26", "L'exemple du député de Lille"),
            ("4:43", "L'article 3 de la Constitution de 1958"), ("5:08", "Ce qui vient de chaque théorie"),
            ("6:04", "Le piège du partiel"), ("6:18", "Pour une copie excellente : 1962 et Maastricht"),
            ("6:59", "Carré de Malberg"), ("7:12", "Récap"), ("7:39", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "constitution",
        "matiere": "constit", "niveau": "L1",
        "titre": "La constitution et la pyramide de Kelsen : le cours complet",
        "image": "img/constitution.jpg", "duree": "8:46", "date": "28 octobre 2026", "publie": "2026-10-28T14:00:00+01:00",
        "url": "https://youtu.be/5h3nESk6Ero",
        "resume": "Qu'est-ce qu'une constitution, comment la modifier, et pourquoi elle est au sommet de la hiérarchie des normes ? De l'article 16 de la DDHC à la pyramide de Kelsen.",
        "notions": [
            "La définition et les deux sens : constitution matérielle et constitution formelle",
            "Le piège du Royaume-Uni : constitution souple ou rigide",
            "L'article 16 de la DDHC et le bloc de constitutionnalité (CC, 16 juillet 1971)",
            "Le pouvoir constituant originaire et dérivé, l'article 89 et ses limites",
            "Kelsen et la pyramide des normes, avec l'exemple de l'arrêté du maire",
            "Le contrôle de constitutionnalité (a priori, QPC) et de conventionnalité (IVG 1975, Jacques Vabre, Nicolo)",
            "Le piège du partiel : traité ou constitution, qui est au sommet ? (art. 54, Sarran, Fraisse, Costa)",
        ],
        "exemples": "le Royaume-Uni, l'arrêté du maire",
        "chapitres": [
            ("0:00", "Une loi peut disparaître en une décision"), ("0:12", "Définition de la constitution"),
            ("0:22", "Les deux sens : matériel et formel"), ("0:51", "Piège n° 1 : le Royaume-Uni"),
            ("1:18", "Un peu d'histoire"), ("1:46", "L'article 16 de la DDHC"),
            ("2:02", "Une quinzaine de constitutions"), ("2:15", "Le bloc de constitutionnalité"),
            ("2:52", "Le pouvoir constituant"), ("3:23", "L'article 89"),
            ("4:02", "Les limites de la révision"), ("4:34", "Kelsen"),
            ("5:09", "La pyramide des normes"), ("5:46", "L'exemple de l'arrêté du maire"),
            ("6:04", "Qui contrôle ? Le Conseil constitutionnel"), ("6:40", "Et les traités ?"),
            ("6:59", "Le piège du partiel"), ("7:48", "Récap"), ("8:22", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "separation-pouvoirs",
        "matiere": "constit", "niveau": "L1",
        "titre": "La séparation des pouvoirs : le cours complet",
        "image": "img/separation-pouvoirs.jpg", "duree": "9:06", "date": "29 octobre 2026", "publie": "2026-10-29T13:00:00+01:00",
        "url": "https://youtu.be/awwO3mYeyL8",
        "resume": "Pourquoi faut-il séparer les pouvoirs, et qu'a vraiment écrit Montesquieu ? De Locke au fait majoritaire, avec la différence entre régime présidentiel et régime parlementaire.",
        "notions": [
            "Les trois fonctions de l'État et la différence entre fonction et organe",
            "Aristote, Locke puis Montesquieu : « le pouvoir arrête le pouvoir »",
            "Le piège : Montesquieu n'a jamais parlé de « séparation » (Eisenmann)",
            "L'article 16 de la DDHC et l'échec de la séparation stricte de 1791",
            "Le critère : responsabilité politique et droit de dissolution",
            "Le régime présidentiel américain et le régime parlementaire britannique",
            "Et la France ? Le régime semi-présidentiel, l'autorité judiciaire et le fait majoritaire",
        ],
        "exemples": "les États-Unis, le Royaume-Uni",
        "chapitres": [
            ("0:00", "Définition de la séparation des pouvoirs"), ("0:19", "Les trois fonctions de l'État"),
            ("0:44", "Fonction ou organe ?"), ("0:58", "Aristote et Locke"),
            ("1:26", "Montesquieu"), ("1:43", "Le pouvoir arrête le pouvoir"),
            ("2:15", "Piège n° 1 : Montesquieu et le mot « séparation »"), ("2:30", "Eisenmann"),
            ("2:44", "Et le juge ?"), ("2:57", "L'article 16 de la DDHC"),
            ("3:23", "1791 : une séparation trop stricte"), ("3:55", "Le critère : responsabilité et dissolution"),
            ("4:21", "Le régime présidentiel"), ("4:55", "Les freins et contrepoids"),
            ("5:26", "Le régime parlementaire"), ("6:11", "Pour bien retenir : États-Unis contre Royaume-Uni"),
            ("6:27", "Et la France ?"), ("6:54", "La conception française de la séparation des pouvoirs"),
            ("7:24", "Pouvoir ou autorité judiciaire ?"), ("7:38", "Le fait majoritaire"),
            ("8:02", "Récap"), ("8:38", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "personnalite-juridique",
        "matiere": "civil", "niveau": "L1",
        "titre": "La personnalité juridique : le cours complet",
        "image": "img/personnalite-juridique.jpg", "duree": "8:08", "date": "30 octobre 2026", "publie": "2026-10-30T13:00:00+01:00",
        "url": "https://youtu.be/sgYa9bTCIQs",
        "resume": "Quand devient-on une personne aux yeux du droit, et quand cesse-t-on de l'être ? Naître vivant et viable, l'enfant conçu, le statut du fœtus, la mort, l'absence et la disparition.",
        "notions": [
            "La définition : l'aptitude à être titulaire de droits et d'obligations",
            "Personnes physiques et personnes morales",
            "Naître vivant et viable, et le piège de l'enfant qui vit une heure",
            "Infans conceptus : l'enfant conçu considéré comme né chaque fois que c'est dans son intérêt",
            "L'embryon et le fœtus : protégés mais pas des personnes (Ass. plén., 29 juin 2001 ; Crim., 2 décembre 2003)",
            "L'acte d'enfant sans vie",
            "La mort, ce qu'elle n'efface pas et les comourants (art. 725-1)",
            "Absence et disparition : ne pas confondre",
        ],
        "exemples": "",
        "chapitres": [
            ("0:00", "Définition de la personnalité juridique"), ("0:12", "Personnes physiques et personnes morales"),
            ("0:21", "Les trois questions"), ("0:29", "Tout être humain est une personne"),
            ("0:56", "Naître vivant et viable"), ("1:34", "Piège n° 1 : l'enfant qui vit une heure"),
            ("1:53", "Infans conceptus"), ("2:37", "Les trois conditions"),
            ("3:01", "Pour bien retenir"), ("3:26", "L'embryon et le fœtus"),
            ("3:52", "Ass. plén., 29 juin 2001"), ("4:23", "Piège n° 2 : l'enfant né vivant"),
            ("4:40", "L'acte d'enfant sans vie"), ("4:56", "La fin de la personnalité : la mort"),
            ("5:14", "Ce que la mort n'efface pas"), ("5:42", "Les comourants"),
            ("6:04", "Absence et disparition"), ("6:53", "Et si la personne revient ?"),
            ("7:08", "Récap"), ("7:42", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "etat-civil-nom",
        "matiere": "civil", "niveau": "L1",
        "titre": "L'état civil et le nom de famille : le cours complet",
        "image": "img/etat-civil-nom.jpg", "duree": "8:05", "date": "31 octobre 2026", "publie": "2026-10-31T13:00:00+01:00",
        "url": "https://youtu.be/IgvA11lUjTE",
        "resume": "Comment le droit identifie-t-il une personne ? Les actes de l'état civil, les trois principes de l'état des personnes, le choix du nom par les parents, et les façons de changer de nom depuis la loi de 2022.",
        "notions": [
            "L'état civil au sens large et au sens strict",
            "Les trois actes : naissance, mariage, décès, leur force probante et leur rectification (art. 99)",
            "Indisponibilité, immutabilité, imprescriptibilité",
            "Le choix du nom par les parents (art. 311-21) et le désaccord",
            "Piège n° 1 : l'arrêt Bordas (Com., 12 mars 1985)",
            "L'usage loyal et prolongé et l'action en usurpation de nom",
            "Changer de nom : à la mairie (loi du 2 mars 2022) ou par décret (art. 61)",
            "Mise à jour : depuis la loi du 27 juillet 2026, la mairie demande aussi le bulletin n° 3 du casier judiciaire",
            "Piège n° 2 : le mariage ne change pas le nom, il donne un nom d'usage",
            "Le pseudonyme",
        ],
        "exemples": "",
        "chapitres": [
            ("0:00", "Introduction : identifier la personne"), ("0:28", "L'état civil : deux sens"),
            ("0:53", "Les trois actes de l'état civil"), ("1:24", "Force probante et rectification"),
            ("1:52", "Les trois principes de l'état des personnes"), ("2:28", "Le nom : le choix des parents"),
            ("2:59", "Pas de choix, désaccord, frères et sœurs"), ("3:15", "Filiation établie en deux temps, enfant né sous X"),
            ("3:43", "L'immutabilité : la loi de l'an II"), ("4:00", "Piège n° 1 : l'arrêt Bordas"),
            ("4:31", "L'imprescriptibilité et l'usage prolongé"), ("4:51", "L'action en usurpation"),
            ("5:07", "Changer de nom : la mairie ou le décret"), ("6:00", "Piège n° 2 : le mariage et le nom d'usage"),
            ("6:29", "Le pseudonyme"), ("6:47", "Récap"),
            ("7:25", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "prenom-sexe-domicile-nationalite",
        "matiere": "civil", "niveau": "L1",
        "titre": "Le prénom, le sexe, le domicile et la nationalité : le cours complet",
        "image": "img/prenom-sexe-domicile-nationalite.jpg", "duree": "8:13", "date": "1er novembre 2026", "publie": "2026-11-01T13:00:00+01:00",
        "url": "https://youtu.be/nTspQ-QSnGI",
        "resume": "La suite de l'identification de la personne : choisir et changer de prénom, modifier la mention du sexe, distinguer le domicile de la résidence, et comprendre comment on devient Français.",
        "notions": [
            "Le prénom : choix libre depuis la loi du 8 janvier 1993, dans l'intérêt de l'enfant",
            "L'arrêt Titeuf (Civ. 1re, 15 février 2012)",
            "Changer de prénom à la mairie depuis 2016",
            "Mise à jour : depuis la loi du 27 juillet 2026, la mairie demande aussi le bulletin n° 3 du casier judiciaire (plus de 13 ans)",
            "Le sexe : de l'indisponibilité à B. c. France (CEDH, 1992)",
            "La loi du 18 novembre 2016 (art. 61-5) : un changement sans traitement médical",
            "Le refus du sexe neutre (Civ. 1re, 4 mai 2017 ; CEDH, Y c. France, 2023)",
            "Le domicile (art. 102) et la résidence, et comment on en change (art. 103)",
            "Les trois caractères du domicile : obligatoire, unique, inviolable",
            "Le domicile légal et le domicile élu (art. 111)",
            "La nationalité : droit du sang (art. 18) et double droit du sol",
            "Piège : le simple droit du sol n'existe pas",
        ],
        "exemples": "",
        "chapitres": [
            ("0:00", "Introduction : la suite de l'identification"), ("0:30", "Le prénom : le choix des parents"),
            ("0:51", "Le contrôle du prénom : l'arrêt Titeuf"), ("1:28", "Changer de prénom"),
            ("1:57", "Le sexe : de l'indisponibilité à la CEDH"), ("2:32", "La loi de 2016 : l'article 61-5"),
            ("3:11", "Seulement deux sexes : le refus du sexe neutre"), ("3:47", "Le domicile et la résidence"),
            ("4:06", "Changer de domicile"), ("4:30", "Les trois caractères du domicile"),
            ("5:00", "Le domicile fixé par la loi"), ("5:20", "À quoi sert le domicile, le domicile élu"),
            ("5:47", "La nationalité"), ("6:02", "Droit du sang et double droit du sol"),
            ("6:18", "Piège : le simple droit du sol n'existe pas"), ("6:53", "Récap"),
            ("7:31", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "ve-republique",
        "matiere": "constit", "niveau": "L1",
        "titre": 'La Ve République : régime parlementaire ou présidentiel ?',
        "image": "img/ve-republique.jpg", "duree": "10:49", "date": "4 novembre 2026", "publie": "2026-11-04T13:00:00+01:00",
        "url": "https://youtu.be/ouPLOlF_Uto",
        "resume": 'Tout le chapitre sur le régime de la Ve République : de la crise de 1958 au retour du Parlement depuis 2022, et la réponse à donner dans ta copie.',
        "notions": [
            'La IVe République, le discours de Bayeux et la crise de mai 1958',
            'La loi constitutionnelle du 3 juin 1958 et le discours de Michel Debré',
            'Le parlementarisme rationalisé (articles 34, 37, 44, 49 et le 49.3)',
            'Le président arbitre, les pouvoirs propres et le contreseing',
            'Piège : le président est politiquement irresponsable',
            '1962, le fait majoritaire et le domaine réservé',
            'Les trois cohabitations, le quinquennat et la révision de 2008',
            'Régime semi-présidentiel (Duverger) ou présidentialiste ?',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Le régime de la Ve République en une phrase'),
            ('0:20', 'Rappel : régime parlementaire ou présidentiel'),
            ('0:43', 'La IVe République et le discours de Bayeux'),
            ('1:06', 'Mai 1958 et la loi du 3 juin 1958'),
            ('1:41', 'Michel Debré et le référendum de 1958'),
            ('2:08', 'Ce que dit le texte : articles 49, 12, 20 et 21'),
            ('2:28', 'Le parlementarisme rationalisé'),
            ('3:37', 'Le président arbitre et ses pouvoirs propres'),
            ('4:13', "Piège n°1 : l'irresponsabilité du président"),
            ('4:51', "1962 : l'élection au suffrage universel direct"),
            ('5:36', 'Le fait majoritaire'),
            ('6:09', 'Le domaine réservé'),
            ('6:23', 'La cohabitation'),
            ('7:16', 'Le quinquennat'),
            ('7:39', 'La révision de 2008'),
            ('7:59', 'Semi-présidentiel : la thèse de Duverger'),
            ('8:26', 'Un régime présidentialiste'),
            ('9:00', 'Piège n°2'),
            ('9:15', 'Depuis 2022 : le retour du Parlement'),
            ('9:49', 'Récap'),
            ('10:20', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": "droits-personnalite",
        "matiere": "civil", "niveau": "L1",
        "titre": "Vie privée et droit à l'image : les droits de la personnalité",
        "image": "img/droits-personnalite.jpg", "duree": "10:27", "date": "8 novembre 2026", "publie": "2026-11-08T13:00:00+01:00",
        "url": "https://youtu.be/NvpkrVWSPGI",
        "resume": "Vie privée, droit à l'image, présomption d'innocence et honneur : tout le chapitre des droits de la personnalité, avec les arrêts à connaître et les deux pièges classiques du partiel.",
        "notions": [
            "L'affaire Rachel (1858) et l'article 9 du code civil",
            'Les quatre caractères des droits de la personnalité',
            'Piège : le lieu ne compte pas en droit civil, mais en droit pénal (art. 226-1)',
            "Vie privée et liberté d'expression : Von Hannover et Couderc",
            "Le droit à l'image et ses trois limites, la dignité (affaire Érignac)",
            "L'image des biens, les hypertrucages et l'image des enfants (loi de 2024)",
            "Présomption d'innocence (art. 9-1) et honneur",
            "Piège : pas d'article 1240 pour contourner la loi de 1881",
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : ce que tu es, pas ce que tu possèdes'),
            ('0:30', "Naissance : l'affaire Rachel (1858)"),
            ('0:49', "Les sources : l'article 9 du code civil"),
            ('1:16', "Qui peut s'en prévaloir ?"),
            ('1:46', 'Les quatre caractères'),
            ('2:51', "La vie privée : ce qu'elle protège"),
            ('3:25', 'Piège n°1 : le lieu (droit civil / droit pénal)'),
            ('3:57', "Vie privée et liberté d'expression"),
            ('4:19', 'Von Hannover et Couderc'),
            ('4:43', 'Les sanctions'),
            ('5:22', "Le droit à l'image : le principe"),
            ('5:49', 'Les trois limites : actualité, personnes publiques, foule'),
            ('6:35', "La dignité : l'affaire Érignac"),
            ('7:03', "L'image des biens"),
            ('7:24', 'Le numérique : 226-2-1 et hypertrucages'),
            ('7:58', "L'image des enfants : la loi de 2024"),
            ('8:12', "Présomption d'innocence et honneur"),
            ('8:35', 'Piège n°2 : la loi de 1881'),
            ('9:01', 'Récap'),
            ('9:42', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": "corps-humain",
        "matiere": "civil", "niveau": "L1",
        "titre": 'Le respect du corps humain : dignité, inviolabilité, GPA',
        "image": "img/corps-humain.jpg", "duree": "9:46", "date": "16 novembre 2026", "publie": "2026-11-16T13:00:00+01:00",
        "url": "https://youtu.be/pCvkqcKz0NA",
        "resume": "Tout le chapitre du respect du corps humain (articles 16 à 16-14 du code civil) : dignité, inviolabilité, non-patrimonialité, intégrité de l'espèce humaine et respect du corps après la mort.",
        "notions": [
            'La dignité de la personne humaine (art. 16) et le lancer de nain',
            "L'inviolabilité du corps : nécessité médicale et consentement (art. 16-3)",
            'Piège : le juge ne peut jamais forcer un test ADN (art. 16-11)',
            "La fin de vie : Leonetti, Claeys-Leonetti et la loi de 2026 sur l'aide à mourir",
            'La non-patrimonialité du corps et les dons : gratuité, anonymat, consentement',
            'Piège : les cheveux échappent à ces règles',
            "La GPA (art. 16-7) et l'affaire Mennesson",
            'Le corps après la mort (art. 16-1-1) : Montand, Our Body, les cendres',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : le corps, ses éléments, ses produits'),
            ('0:34', 'La dignité de la personne humaine (art. 16)'),
            ('0:51', "Un principe constitutionnel et d'ordre public"),
            ('1:04', 'Le lancer de nain : la dignité contre la volonté'),
            ('1:31', "L'inviolabilité du corps humain (art. 16-1)"),
            ('1:48', 'Les deux conditions : nécessité médicale et consentement'),
            ('2:19', 'Le droit de refuser un soin'),
            ('2:45', 'Piège n°1 : le test ADN en justice'),
            ('3:01', 'La fin de vie : Leonetti, Claeys-Leonetti, Vincent Lambert'),
            ('3:23', "La loi du 18 août 2026 sur l'aide à mourir"),
            ('3:49', 'La non-patrimonialité du corps'),
            ('4:14', 'Les dons : gratuité, anonymat, consentement'),
            ('4:51', 'Piège n°2 : les cheveux'),
            ('5:02', 'La gestation pour autrui (art. 16-7)'),
            ('5:24', "La GPA à l'étranger : Mennesson et les arrêts de 2026"),
            ('5:57', "L'intégrité de l'espèce humaine (art. 16-4)"),
            ('6:23', 'Tes gènes : tests ADN et empreintes génétiques'),
            ('6:52', "Après la mort : l'affaire Montand"),
            ('7:14', 'Le corps après la mort (art. 16-1-1)'),
            ('7:45', 'Our Body et les cendres'),
            ('8:14', 'Récap'),
            ('9:00', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": "trois-heritages",
        "matiere": "histoire", "niveau": "L1",
        "titre": "Rome, l'Église et les Germains : les trois héritages du royaume franc",
        "image": "img/trois-heritages.jpg", "duree": "8:42", "date": "1er décembre 2026", "publie": "2026-12-01T18:30:00+01:00",
        "url": "https://youtu.be/AlrvmgilFRQ",
        "resume": "D'où vient le royaume de France ? De la fusion de trois héritages : Rome, l'Église et les peuples germaniques. De la Gaule romaine à la mort de Clovis en 511, avec les dates à connaître et les deux pièges classiques du partiel.",
        "notions": [
            "L'héritage romain : la res publica, la potestas et l'auctoritas, l'empereur source de la loi, l'édit de Caracalla (212)",
            "Le Bas-Empire : les réformes de Dioclétien, la cité (civitas), les colons, le code théodosien (438)",
            "L'héritage chrétien : l'édit de Milan (313), l'édit de Thessalonique (380), les évêques chefs des cités",
            "La lettre du pape Gélase (494) et la doctrine des deux pouvoirs",
            "Piège : auctoritas de l'Église et potestas du roi",
            "Les peuples germaniques : le foedus et les fédérés, le passage du Rhin (406), 476",
            "Piège : l'Empire continue en Orient jusqu'en 1453",
            "Le roi germain : chef de guerre, fidélité, ban, royaume patrimoine",
            "La personnalité des lois : code d'Euric, bréviaire d'Alaric, loi Gombette, loi salique, wergeld",
            "Clovis : Soissons (486), le baptême, Vouillé (507), le consulat (508), le concile d'Orléans (511)",
        ],
        "exemples": "",
        "chapitres": [
            ("0:00", "Introduction : trois héritages"), ("0:31", "L'héritage romain : res publica, potestas et auctoritas"),
            ("1:19", "Le Bas-Empire et la cité"), ("2:24", "L'héritage chrétien"),
            ("3:17", "La lettre de Gélase et les deux pouvoirs"), ("4:01", "L'héritage germanique : fédérés et 476"),
            ("4:50", "Le roi germain et la personnalité des lois"), ("6:07", "Clovis réunit les trois héritages"),
            ("7:23", "On récapitule"), ("8:00", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "qu-est-ce-que-le-droit",
        "matiere": "intro", "niveau": "L1",
        "titre": "Qu'est-ce que le droit ? La règle de droit et ses caractères",
        "image": "img/qu-est-ce-que-le-droit.jpg", "duree": "8:20", "date": "2 décembre 2026", "publie": "2026-12-02T13:00:00+01:00",
        "url": "https://youtu.be/574XEULUYLQ",
        "resume": "Le premier chapitre d'introduction au droit : ce qui distingue une règle de droit d'une simple règle de conduite, ses trois caractères, le droit face à la morale et à la religion, et les grandes divisions du droit.",
        "notions": [
            "Le droit objectif et les droits subjectifs (article 205 du code civil)",
            "Ubi societas, ibi jus",
            "Une règle générale et impersonnelle, abstraite et permanente",
            "Une règle obligatoire : règles impératives (article 6 du code civil) et supplétives",
            "Piège : une règle supplétive reste une règle de droit",
            "Une règle sanctionnée par l'État : sanctions civiles, pénales et administratives",
            "Droit et morale, droit et religion (laïcité, mariage civil), mœurs et équité",
            "Droit naturel et positivisme : Antigone, la DDHC, Kelsen",
            "Droit interne et international, droit public et droit privé, branches mixtes",
        ],
        "exemples": "",
        "chapitres": [
            ("0:00", "Introduction : qu'est-ce que le droit ?"), ("0:24", "Le droit objectif et les droits subjectifs"),
            ("1:16", "Ubi societas, ibi jus"), ("1:37", "Les caractères de la règle de droit"),
            ("2:41", "Les règles supplétives (piège)"), ("3:06", "Sanctionnée par l'État"),
            ("4:02", "Le droit et les autres règles"), ("5:54", "Droit naturel et positivisme"),
            ("6:30", "Droit interne et droit international"), ("6:54", "Droit public et droit privé"),
            ("7:52", "Conseil pour le partiel"),
        ],
    },
    {
        "id": "president-republique",
        "matiere": "constit", "niveau": "L1",
        "titre": 'Le président de la République : élection, pouvoirs, responsabilité',
        "image": "img/president-republique.jpg", "duree": "7:33", "date": "3 décembre 2026", "publie": "2026-12-03T13:00:00+01:00",
        "url": "https://youtu.be/EfaehRYSfV0",
        "resume": "Le président de la République sous la Ve République : son élection, ses pouvoirs propres et partagés, son rôle d'arbitre ou de capitaine, et sa responsabilité.",
        "notions": [
            "L'élection : de 1958 au référendum contesté de 1962 (art. 6 et 7)",
            "L'intérim (art. 7)",
            "La règle du contreseing et les pouvoirs propres de l'article 19",
            'Dissolution (art. 12) et pouvoirs exceptionnels (art. 16)',
            'Piège : le président ne peut pas renvoyer son Premier ministre (art. 8)',
            'Arbitre (art. 5) ou capitaine : fait majoritaire et cohabitation',
            'Irresponsabilité politique et responsabilité pénale (art. 67)',
            'La destitution (art. 68)',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction'),
            ('0:19', "L'élection : de 1958 à 1962"),
            ('0:46', 'Le référendum contesté de 1962'),
            ('1:10', "L'élection aujourd'hui (art. 6 et 7)"),
            ('1:33', "L'intérim (art. 7)"),
            ('1:56', 'Les pouvoirs : la règle du contreseing'),
            ('2:18', 'Les 6 pouvoirs propres (art. 19)'),
            ('2:38', 'La dissolution (art. 12)'),
            ('2:58', 'Les pouvoirs exceptionnels (art. 16)'),
            ('3:22', 'Congrès (art. 18) et Conseil constitutionnel'),
            ('3:41', 'Les pouvoirs partagés'),
            ('4:00', 'Piège : peut-il renvoyer son Premier ministre ? (art. 8)'),
            ('4:21', 'Arbitre (art. 5)'),
            ('4:38', 'Capitaine : le fait majoritaire'),
            ('4:57', 'La cohabitation et depuis 2024'),
            ('5:29', 'Irresponsabilité politique'),
            ('5:42', 'Responsabilité pénale (art. 67)'),
            ('6:11', 'Les exceptions : CPI et destitution (art. 68)'),
            ('6:40', 'Récap'),
            ('7:05', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": "mineur",
        "matiere": "civil", "niveau": "L1",
        "titre": 'Le mineur : incapacité, actes courants, administration légale, émancipation',
        "image": "img/mineur.jpg", "duree": "8:04", "date": "4 décembre 2026", "publie": "2026-12-04T13:00:00+01:00",
        "url": "https://youtu.be/jDVHMcV3MOk",
        "resume": "Tout le chapitre du mineur en droit des personnes : il a des droits mais ne les exerce pas seul, qui agit à sa place, ce qui se passe quand il signe quand même, et comment on sort de la minorité.",
        "notions": [
            "Capacité de jouissance et incapacité d'exercice (art. 388 et 1146)",
            'Les actes courants (art. 1148) et les critères des juges',
            "Ce que la loi permet selon l'âge (13 ans, 16 ans)",
            "L'administration légale : actes libres, soumis au juge, interdits",
            "Piège : le conflit d'intérêts et l'administrateur ad hoc (art. 383)",
            'La tutelle des mineurs (art. 390)',
            "La nullité relative et piège : le mineur qui ment sur son âge (art. 1149)",
            "La majorité et l'émancipation",
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Le mineur : des droits, mais pas leur exercice'),
            ('0:35', 'Le principe : la représentation'),
            ('0:58', 'Les actes courants (art. 1148)'),
            ('1:21', 'Des juges stricts : voiture, moto, cheval'),
            ('1:43', "Ce que la loi permet selon l'âge"),
            ('2:05', 'Son corps, sa vie et les réseaux sociaux'),
            ('2:35', "L'administration légale"),
            ('3:09', "Les 3 niveaux d'actes"),
            ('3:49', "Piège n°1 : le conflit d'intérêts"),
            ('4:06', 'La tutelle'),
            ('4:35', 'La nullité relative'),
            ('4:50', 'Nul de droit ou annulable pour lésion'),
            ('5:13', "Piège n°2 : le mineur qui ment sur son âge"),
            ('5:32', 'Les restitutions et la prescription'),
            ('5:49', 'Incapacité et responsabilité'),
            ('6:14', 'Sortir de la minorité'),
            ('6:28', 'Les deux émancipations'),
            ('6:51', "Les effets de l'émancipation"),
            ('7:07', 'Récap'),
            ('7:33', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": "organisation-justice",
        "matiere": "institutions", "niveau": "L1",
        "titre": "L'organisation de la justice : ordre judiciaire, ordre administratif, Tribunal des conflits",
        "image": "img/organisation-justice.jpg", "duree": "8:14", "date": "5 décembre 2026", "publie": "2026-12-05T13:00:00+01:00",
        "url": "https://youtu.be/9vC4CQz4znk",
        "resume": "Pourquoi il y a deux ordres de juridictions, qui juge quoi, et comment on trouve le bon juge : tout le plan de la justice française, avec les textes, les chiffres et les deux pièges classiques du partiel.",
        "notions": [
            "L'origine des deux ordres : loi des 16-24 août 1790, décret du 16 fructidor an III, loi du 24 mai 1872, arrêt Cadot (1889)",
            "Le dualisme protégé : Cons. const., 23 janvier 1987",
            "Piège : le Conseil constitutionnel et les cours européennes ne sont dans aucun ordre",
            "L'ordre judiciaire : tribunal judiciaire, prud'hommes, tribunal de commerce, tribunaux des activités économiques",
            "Le pénal : tribunal de police, tribunal correctionnel, cour d'assises, cour criminelle départementale",
            "La cour d'appel et le double degré de juridiction",
            "Piège : la Cour de cassation juge le droit, pas les faits",
            "L'ordre administratif : tribunaux administratifs, cours administratives d'appel, Conseil d'État",
            "Le Tribunal des conflits : arrêt Blanco (1873), réforme de 2015, conflits positif et négatif",
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Trois litiges, trois juges'), ('0:22', 'Pourquoi deux ordres ? (1790, an III)'),
            ('1:17', 'Deux ordres, deux sommets'), ('1:40', 'Piège n°1 : le Conseil constitutionnel'),
            ('1:59', "L'ordre judiciaire"), ('2:11', 'Le tribunal judiciaire'),
            ('2:35', 'Les juridictions spécialisées'), ('3:19', 'Le pénal : police, correctionnel, assises'),
            ('4:03', "La cour d'appel"), ('4:19', 'La Cour de cassation'),
            ('4:32', 'Piège n°2 : elle juge le droit, pas les faits'), ('4:54', "L'assemblée plénière"),
            ('5:12', "L'ordre administratif"), ('5:24', "Tribunaux administratifs et cours administratives d'appel"),
            ('5:43', "Le Conseil d'État"), ('6:07', "Le Tribunal des conflits et l'arrêt Blanco"),
            ('6:34', 'La réforme de 2015'), ('6:58', 'Conflit positif, conflit négatif'),
            ('7:20', 'Récap'), ('7:43', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": "pouvoir-etat",
        "matiere": "sciencepo", "niveau": "L1",
        "titre": "Le pouvoir politique et l'État : Weber, légitimité, monopole de la violence",
        "image": "img/pouvoir-etat.jpg", "duree": "7:41", "date": "6 décembre 2026", "publie": "2026-12-06T13:00:00+01:00",
        "url": "https://youtu.be/VJCjFze04-o",
        "resume": "Pourquoi on obéit, ce qui rend un pouvoir légitime, et pourquoi l'État se définit par le monopole de la violence physique légitime : tout le premier chapitre de science politique, avec les auteurs et les définitions attendus et les trois pièges classiques.",
        "notions": [
            "Le politique et la politique (polity, politics, policy)",
            "Le pouvoir : Weber, Dahl (1957), contrainte, influence, autorité",
            "Les trois dimensions du pouvoir (Lukes, 1974) et Foucault",
            "La légitimité : Rousseau, et piège : légitimité n'est pas légalité (18 juin 1940)",
            "Les trois types de domination légitime : traditionnelle, charismatique, légale-rationnelle",
            "L'État selon Weber (1919) : le monopole de la violence physique légitime",
            "Bourdieu et la violence symbolique, Burdeau et le pouvoir institutionnalisé",
            "Piège : des sociétés sans État (Clastres)",
            "La naissance de l'État moderne : Elias, Tilly, Badie et Birnbaum",
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Pourquoi tu obéis ?'), ('0:20', 'Le politique, la politique'),
            ('0:39', 'Le pouvoir selon Weber et Dahl'), ('1:13', 'Contrainte, influence, autorité'),
            ('1:39', 'Les trois dimensions du pouvoir (Lukes)'), ('2:07', "Qu'est-ce qui rend un pouvoir politique ?"),
            ('2:21', 'La légitimité'), ('2:43', 'Piège n°1 : légitimité et légalité'),
            ('3:04', 'Les trois types de domination légitime'), ('3:54', 'Piège n°2 : des types idéaux'),
            ('4:09', "L'État selon Weber"), ('4:31', 'Monopole, physique, légitime'),
            ('4:52', 'Bourdieu : la violence symbolique'), ('5:07', 'Burdeau : le pouvoir institutionnalisé'),
            ('5:22', "Piège n°3 : des sociétés sans État"), ('5:41', "La naissance de l'État (Elias)"),
            ('6:06', "La guerre a fait l'État (Tilly)"), ('6:26', 'État fort, État faible'),
            ('6:50', 'Récap'), ('7:16', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'sources-du-droit',
        "matiere": 'intro', "niveau": "L1",
        "titre": 'Les sources du droit : hiérarchie des normes, coutume, jurisprudence',
        "image": 'img/sources-du-droit.jpg', "duree": '6:47', "date": '7 décembre 2026', "publie": '2026-12-07T13:00:00+01:00',
        "url": 'https://youtu.be/Auu0CQGQscI',
        "resume": "D'où viennent les règles de droit ? Tout le chapitre des sources du droit expliqué au tableau : la pyramide de Kelsen, le bloc de constitutionnalité, les traités, la loi et le règlement, les contrôles qui font respecter la hiérarchie, puis la coutume, la jurisprudence et la doctrine.",
        "notions": [
            'La hiérarchie des normes (Kelsen, 1934)',
            "Le bloc de constitutionnalité : décision Liberté d'association du 16 juillet 1971",
            "L'article 55 : traités et droit de l'Union européenne (règlements et directives)",
            'Piège : le traité reste sous la Constitution (Sarran 1998, Fraisse 2000, article 54)',
            'La loi (article 34), le règlement (article 37) et les ordonnances (article 38)',
            'Le contrôle de constitutionnalité et la QPC',
            'Piège : le contrôle de conventionnalité (IVG 1975, Jacques Vabre 1975, Nicolo 1989)',
            'Le contrôle de légalité',
            'La coutume : élément matériel et psychologique, secundum, praeter et contra legem',
            "La jurisprudence crée-t-elle du droit ? Articles 4 et 5 du code civil, Teffaine et Jand'heur",
            'La doctrine',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', "Introduction : d'où viennent les règles de droit ?"),
            ('0:24', 'La hiérarchie des normes'),
            ('0:42', 'La Constitution et le bloc de constitutionnalité'),
            ('1:25', 'Les traités et le droit européen'),
            ('1:49', 'Piège n° 1 : traité et Constitution'),
            ('2:08', 'La loi'),
            ('2:23', 'Le règlement'),
            ('2:38', 'Les ordonnances'),
            ('2:56', 'Les contrôles'),
            ('3:05', 'Le contrôle de constitutionnalité et la QPC'),
            ('3:31', 'Piège n° 2 : le contrôle de conventionnalité'),
            ('3:54', 'Le contrôle de légalité'),
            ('4:03', 'La coutume'),
            ('4:49', 'La jurisprudence crée-t-elle du droit ?'),
            ('5:30', 'Pourquoi les juges suivent la Cour de cassation'),
            ('5:46', 'La doctrine'),
            ('6:03', 'Récapitulatif'),
            ('6:22', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'societe-internationale',
        "matiere": 'ri', "niveau": "L1",
        "titre": 'La société internationale et ses acteurs : État, ONU, ONG',
        "image": 'img/societe-internationale.jpg', "duree": '7:45', "date": '8 décembre 2026', "publie": '2026-12-08T13:00:00+01:00',
        "url": 'https://youtu.be/fOvv5om4KFE',
        "resume": "Il n'y a pas de gouvernement mondial, et pourtant il existe des règles, des traités et des organisations. Le premier chapitre de relations internationales expliqué au tableau : la société internationale, l'État, les organisations internationales et l'ONU, et les acteurs non étatiques.",
        "notions": [
            'Une société anarchique, mais pas chaotique',
            "1648, les traités de Westphalie et l'ordre westphalien",
            'Réalisme (Morgenthau, Aron), libéralisme (Kant, Wilson), transnationalisme (Badie)',
            'Piège : société internationale et communauté internationale',
            "Les éléments de l'État (convention de Montevideo, 1933) et la souveraineté",
            'Piège : la reconnaissance est déclarative, pas constitutive (le Kosovo)',
            'Égalité souveraine, non-intervention, interdiction du recours à la force (article 2 de la Charte)',
            'Les organisations internationales et le principe de spécialité',
            "La personnalité juridique de l'ONU (CIJ, avis Réparation des dommages, 1949)",
            "De la SDN à l'ONU : la Charte de San Francisco",
            "L'Assemblée générale, le Conseil de sécurité et le veto, le Secrétariat, la CIJ",
            "Piège : l'ONU n'est pas un gouvernement mondial",
            "Coopération et intégration (l'Union européenne)",
            'ONG, multinationales, individus et Cour pénale internationale',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : pas de gouvernement mondial'),
            ('0:26', 'Une société anarchique'),
            ('0:45', "1648 : l'ordre westphalien"),
            ('1:03', 'Les trois grandes écoles'),
            ('1:51', 'Piège n° 1 : société et communauté internationale'),
            ('2:10', "L'État et ses éléments"),
            ('2:32', 'Piège n° 2 : la reconnaissance'),
            ('2:54', 'Les principes de la Charte des Nations unies'),
            ('3:14', 'Grandes puissances et États faillis'),
            ('3:29', 'Les organisations internationales'),
            ('3:45', 'La personnalité juridique (avis de 1949)'),
            ('4:06', 'La Société des Nations'),
            ('4:19', "L'ONU"),
            ('4:38', "Les organes de l'ONU et le veto"),
            ('5:24', "Piège n° 3 : l'ONU n'est pas un gouvernement mondial"),
            ('5:36', 'Classer les organisations'),
            ('6:00', 'Les acteurs non étatiques'),
            ('6:55', 'Récapitulatif'),
            ('7:19', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'gouvernement-parlement',
        "matiere": 'constit', "niveau": "L1",
        "titre": 'Le gouvernement et le Parlement : motion de censure, 49.3, dissolution',
        "image": 'img/gouvernement-parlement.jpg', "duree": '7:02', "date": '9 décembre 2026', "publie": '2026-12-09T13:00:00+01:00',
        "url": 'https://youtu.be/zZ4lUyLSDeo',
        "resume": 'Le gouvernement et le Parlement sous la Ve République, tout pour ton partiel de droit constitutionnel : qui ils sont (art. 20, 21, 23, 24), le parlementarisme rationalisé (art. 34 et 37), la question de confiance et la motion de censure (art. 49 et 50, de 1962 à Michel Barnier en 2024), le 49 alinéa 3 et sa limite depuis 2008, et la dissolution (art. 12).',
        "notions": [
            'Le gouvernement (art. 20 et 21) et le Parlement : Assemblée nationale et Sénat (art. 24)',
            'Piège : le domaine de la loi (art. 34) et le domaine du règlement (art. 37)',
            'La question de confiance (art. 49 al. 1)',
            'La motion de censure et ses trois verrous (art. 49 al. 2), les censures de 1962 et de 2024',
            'Le 49 alinéa 3, limité depuis la révision de 2008',
            'La dissolution (art. 12) ; piège : le Sénat ne peut jamais être dissous',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : la censure du 4 décembre 2024'),
            ('0:26', 'Le gouvernement (art. 20 et 21)'),
            ('1:17', 'Le Parlement : Assemblée nationale et Sénat'),
            ('1:42', 'Piège n° 1 : le domaine de la loi (art. 34 et 37)'),
            ('2:04', 'Les outils de contrôle'),
            ('2:23', 'La responsabilité du gouvernement (art. 49)'),
            ('2:36', 'La question de confiance (49 al. 1)'),
            ('2:56', 'La motion de censure et ses 3 verrous (49 al. 2)'),
            ('3:32', 'Les deux censures : 1962 et 2024'),
            ('4:00', 'Le 49 alinéa 3'),
            ('4:27', 'Rocard, Borne, Lecornu'),
            ('4:46', 'Piège n° 2 : le 49.3 limité depuis 2008'),
            ('5:01', 'La dissolution (art. 12)'),
            ('5:34', 'Piège n° 3 : le Sénat ne peut pas être dissous'),
            ('6:08', 'Récap'),
            ('6:33', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'rois-merovingiens',
        "matiere": 'histoire', "niveau": "L1",
        "titre": 'La royauté mérovingienne : rois chevelus, partages, maires du palais',
        "image": 'img/rois-merovingiens.jpg', "duree": '6:38', "date": '10 décembre 2026', "publie": '2026-12-10T13:00:00+01:00',
        "url": 'https://youtu.be/J-QC62q8SUc',
        "resume": "Comment fonctionne le premier pouvoir royal de l'histoire de France ? Le cours complet sur la royauté mérovingienne, de Clovis au coup d'État de Pépin le Bref en 751, expliqué au tableau, avec les dates à connaître et les deux pièges classiques du partiel.",
        "notions": [
            "Devenir roi : le sang de Mérovée, les rois chevelus, l'élévation sur le pavois",
            "Le royaume patrimoine et les partages (511, 558, 561) ; piège n°1 : l'unité dans la division",
            'Neustrie, Austrasie, Bourgogne ; Brunehaut et Frédégonde ; Grégoire de Tours',
            'Les pouvoirs du roi : le bannum, le mundium, le chef de guerre, le roi chrétien',
            "Piège n°2 : le roi mérovingien n'est pas sacré (le sacre arrive en 751)",
            'La loi : loi salique, édits et capitulaires, personnalité des lois',
            "Gouverner : le palais (référendaire, comte du palais, sénéchal, connétable, maire du palais), les leudes, le comte, le duc, l'évêque",
            "La justice : le mallus, les rachimbourgs, le serment et l'ordalie ; l'impôt et les tonlieux",
            'Le déclin : dons de terres, immunités, édit de Paris (614), Dagobert et les rois fainéants',
            'Les Pippinides : Tertry (687), Charles Martel (732), Pépin le Bref et le pape Zacharie (751)',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'La royauté mérovingienne en bref'),
            ('0:22', 'Devenir roi : le sang, les cheveux, le pavois'),
            ('1:50', 'Les pouvoirs du roi : bannum et mundium'),
            ('2:23', "Piège n°2 : le roi n'est pas sacré"),
            ('2:46', 'Le palais et le maire du palais'),
            ('3:22', 'Les leudes'),
            ('3:36', "Le comte, le duc et l'évêque"),
            ('3:56', 'La justice : mallus, serment, ordalie'),
            ('4:25', 'Le déclin : terres et immunités'),
            ('4:40', "L'édit de Paris (614)"),
            ('4:57', 'Dagobert et les rois fainéants'),
            ('5:09', 'Les Pippinides et Charles Martel'),
            ('5:26', '751 : Pépin le Bref devient roi'),
            ('5:45', 'On récapitule'),
            ('6:07', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'majeurs-proteges',
        "matiere": 'civil', "niveau": "L1",
        "titre": 'Les majeurs protégés : sauvegarde de justice, curatelle, tutelle',
        "image": 'img/majeurs-proteges.jpg', "duree": '6:19', "date": '11 décembre 2026', "publie": '2026-12-11T13:00:00+01:00',
        "url": 'https://youtu.be/W5Mlc61MNU0',
        "resume": 'À 18 ans, tu deviens capable. Mais quand une personne ne peut plus pourvoir seule à ses intérêts, le droit la protège : tout le chapitre des majeurs protégés pour ton partiel de droit des personnes, avec les articles à citer et les trois pièges classiques.',
        "notions": [
            "Le majeur sans mesure de protection : l'insanité d'esprit (art. 414-1) et la preuve",
            'Les conditions de la protection (art. 425) et le juge des contentieux de la protection',
            'Les trois principes : nécessité, subsidiarité, proportionnalité (art. 428)',
            'Les trois mesures judiciaires : sauvegarde de justice, curatelle, tutelle',
            'Assister ou représenter, la durée des mesures (art. 441) et la sanction des actes (art. 465)',
            "Le mandat de protection future (art. 477) et l'habilitation familiale (art. 494-1)",
            'Ce que la personne protégée garde toujours : actes strictement personnels, loi du 23 mars 2019',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : capable à 18 ans'),
            ('0:26', 'Le majeur sans mesure de protection'),
            ('0:51', 'Les conditions de la protection'),
            ('1:08', 'Piège n° 1 : âgé ou dépensier ne suffit pas'),
            ('1:36', 'Les trois principes (art. 428)'),
            ('2:06', 'Les mesures judiciaires : la sauvegarde de justice'),
            ('2:33', 'La curatelle'),
            ('2:58', 'La tutelle'),
            ('3:16', 'Piège n° 2 : assister ou représenter, puis la durée des mesures'),
            ('3:52', 'Sans juge : le mandat de protection future'),
            ('4:16', "L'habilitation familiale"),
            ('4:35', 'Ce que la personne protégée garde toujours'),
            ('5:00', 'Piège n° 3 : la réforme de 2019'),
            ('5:22', 'Récap'),
            ('5:48', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'conseil-constitutionnel',
        "matiere": 'constit', "niveau": "L1",
        "titre": 'Le Conseil constitutionnel et la QPC : composition, décision de 1971',
        "image": 'img/conseil-constitutionnel.jpg', "duree": '11:20', "date": '12 décembre 2026', "publie": '2026-12-12T13:00:00+01:00',
        "url": 'https://youtu.be/BDX92TEP2q8',
        "resume": "Qui peut censurer une loi votée par le Parlement ? Le Conseil constitutionnel. Et depuis 2010, n'importe quel justiciable peut lui demander de faire disparaître une loi. Tout le chapitre pour ton partiel, avec les articles, les grandes décisions et les trois pièges classiques.",
        "notions": [
            'La composition : 9 membres pour 9 ans (art. 56), les nominations (art. 13 al. 5), les membres de droit',
            'Les missions : contrôle a priori (art. 61), saisine élargie en 1974, contrôle des traités (art. 54), juge des élections',
            "La décision Liberté d'association du 16 juillet 1971 et le bloc de constitutionnalité",
            'La décision IVG du 15 janvier 1975 : pas de contrôle de conventionnalité',
            "La QPC (art. 61-1, loi organique du 10 décembre 2009) : conditions, double filtre, effet de l'abrogation (art. 62)",
            'La valeur des décisions et les débats sur sa légitimité et sa composition',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : la loi immigration censurée'),
            ('0:31', 'La composition'),
            ('1:53', 'Piège n° 1 : pas une cour suprême'),
            ('2:09', 'Les missions'),
            ('3:58', 'La décision de 1971'),
            ('4:54', 'Le bloc de constitutionnalité'),
            ('5:32', 'Piège n° 2 : les traités hors du bloc'),
            ('5:48', 'La QPC'),
            ('6:26', 'Le double filtre'),
            ('7:16', "Les effets d'une QPC"),
            ('8:10', 'Ce que valent les décisions'),
            ('8:51', "Piège n° 3 : abroger n'est pas annuler"),
            ('9:14', 'Les débats'),
            ('10:21', 'Récap'),
            ('10:46', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'personnes-morales',
        "matiere": 'civil', "niveau": "L1",
        "titre": 'Les personnes morales : sociétés, associations, capacité et responsabilité',
        "image": 'img/personnes-morales.jpg', "duree": '7:05', "date": '13 décembre 2026', "publie": '2026-12-13T13:00:00+01:00',
        "url": 'https://youtu.be/1dzszJAFBoo',
        "resume": "En droit, il n'y a pas que les êtres humains qui sont des personnes. Une société, une association ou une commune ont aussi des droits et des obligations : tout le chapitre des personnes morales pour ton partiel de droit des personnes, avec les arrêts à connaître et les trois pièges classiques.",
        "notions": [
            "Théorie de la fiction ou théorie de la réalité : l'arrêt Saint-Chamond (Civ. 2e, 28 janvier 1954)",
            'Personnes morales de droit public et de droit privé (sociétés, associations, fondations)',
            "La naissance : immatriculation (art. 1842) et déclaration de l'association (loi de 1901)",
            'La fin : la dissolution et la survie pour la liquidation (art. 1844-8)',
            'Les attributs : nom, siège social, nationalité, patrimoine propre',
            'Le principe de spécialité et la capacité des associations',
            'Les droits extrapatrimoniaux (Civ. 1re, 17 mars 2016 : pas de vie privée)',
            'La responsabilité civile et pénale (art. 121-2 du code pénal)',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', "Introduction : qu'est-ce qu'une personne morale ?"),
            ('0:29', 'Fiction ou réalité ?'),
            ('0:56', "L'arrêt Saint-Chamond (1954)"),
            ('1:14', "Piège n° 1 : un groupe d'amis n'est pas une personne"),
            ('1:28', 'Les différentes personnes morales'),
            ('2:08', 'La naissance'),
            ('2:46', 'Piège n° 2 : la société pas encore immatriculée'),
            ('2:59', 'La fin : la dissolution'),
            ('3:28', 'Les attributs : nom, siège, nationalité, patrimoine'),
            ('4:16', 'Le principe de spécialité'),
            ('5:02', 'Droits et responsabilité'),
            ('5:18', 'Piège n° 3 : pas de vie privée'),
            ('5:30', 'La responsabilité civile et pénale'),
            ('5:58', 'Récap'),
            ('6:33', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'democratie-suffrage',
        "matiere": 'constit', "niveau": "L1",
        "titre": 'La démocratie et le suffrage : modes de scrutin, référendum, article 11',
        "image": 'img/democratie-suffrage.jpg', "duree": '9:51', "date": '14 décembre 2026', "publie": '2026-12-14T13:00:00+01:00',
        "url": 'https://youtu.be/kWGL0Dp0VyI',
        "resume": "Démocratie directe, représentative ou semi-directe ? Comment le droit de vote a été conquis, comment les voix deviennent des sièges, et quand le peuple décide lui-même par référendum. Tout le chapitre pour ton partiel, avec les dates, les articles et les quatre pièges classiques.",
        "notions": [
            'Les formes de la démocratie (art. 2 et 3 de la Constitution)',
            'La conquête du suffrage universel : 1791, 1848, 1944, 1974, 1992',
            'Les caractères du suffrage et les conditions pour être électeur',
            'Les modes de scrutin : majoritaire, proportionnel, mixte, et les lois de Duverger',
            'La parité (décision de 1982, révision de 1999, loi du 6 juin 2000)',
            'Le référendum : article 11, article 89, référendum local (art. 72-1), RIP (art. 11 al. 3)',
            "Le débat sur la révision par l'article 11 (1962)",
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction'),
            ('0:27', 'Les formes de la démocratie'),
            ('1:46', "Piège n° 1 : élection n'est pas démocratie"),
            ('2:03', 'La conquête du suffrage universel'),
            ('3:14', 'Les caractères du suffrage'),
            ('3:45', "Piège n° 2 : voter n'est pas obligatoire"),
            ('3:59', 'Les modes de scrutin'),
            ('5:16', 'Les effets politiques (Duverger)'),
            ('5:41', "Piège n° 3 : le mode de scrutin n'est pas dans la Constitution"),
            ('5:56', 'La parité'),
            ('6:12', 'Le référendum'),
            ('7:26', "Le référendum d'initiative partagée"),
            ('7:53', "Piège n° 4 : réviser par l'article 11 ?"),
            ('8:30', 'Les limites du référendum'),
            ('8:51', 'Récap'),
            ('9:20', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'regimes-etrangers',
        "matiere": 'constit', "niveau": "L1",
        "titre": 'Les régimes politiques étrangers : Royaume-Uni, États-Unis, Allemagne, Suisse',
        "image": 'img/regimes-etrangers.jpg', "duree": '8:29', "date": '15 décembre 2026', "publie": '2026-12-15T13:00:00+01:00',
        "url": 'https://youtu.be/9bK8kQ3gCIQ',
        "resume": "Régime parlementaire, régime présidentiel, régime directorial : les quatre modèles étrangers à connaître pour ton partiel, avec leurs institutions, leurs mécanismes et les pièges classiques.",
        "notions": [
            'Le Royaume-Uni, modèle du régime parlementaire : constitution coutumière, souveraineté du Parlement',
            'Les États-Unis, modèle du régime présidentiel : Constitution de 1787, freins et contrepoids, impeachment',
            'La Cour suprême et Marbury v. Madison (1803)',
            "L'Allemagne : Loi fondamentale de 1949, chancelier, motion de censure constructive (art. 67)",
            'La Suisse, régime directorial : un exécutif collégial',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction'),
            ('0:27', 'Ce qui distingue les régimes'),
            ('0:51', 'Le Royaume-Uni, modèle parlementaire'),
            ('1:17', 'Piège n° 1 : le Royaume-Uni a une constitution'),
            ('1:35', 'La souveraineté du Parlement'),
            ('2:09', 'Le monarque et le Premier ministre'),
            ('3:10', 'Les États-Unis, modèle présidentiel'),
            ('4:24', "L'indépendance des pouvoirs"),
            ('4:36', 'Les freins et contrepoids'),
            ('5:33', 'La Cour suprême'),
            ('5:51', "Piège n° 2 : présidentiel ne veut pas dire tout-puissant"),
            ('6:12', "L'Allemagne, parlementarisme rationalisé"),
            ('6:58', 'La Suisse, régime directorial'),
            ('7:16', 'Piège n° 3 : Royaume-Uni et Allemagne'),
            ('7:32', 'Récap'),
            ('8:00', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'histoire-constitutionnelle',
        "matiere": 'constit', "niveau": "L1",
        "titre": "L'histoire constitutionnelle de 1789 à 1958 : toutes les constitutions",
        "image": 'img/histoire-constitutionnelle.jpg', "duree": '9:24', "date": '16 décembre 2026', "publie": '2026-12-16T13:00:00+01:00',
        "url": 'https://youtu.be/LfAadDQjZyI',
        "resume": "Entre 1789 et 1958, la France a connu une quinzaine de constitutions. Plutôt qu'une liste de dates, la logique à retenir pour ton partiel, avec les trois pièges classiques.",
        "notions": [
            "La Révolution et l'Empire : 1791, 1793, an III, an VIII",
            'Les monarchies limitées : Chartes de 1814 et 1830, naissance du régime parlementaire',
            'La Deuxième République (1848) et le Second Empire (1852)',
            'La Troisième République : lois de 1875, amendement Wallon, crise du 16 mai 1877',
            'Vichy, la Libération, la Quatrième République (1946) et le discours de Bayeux',
            'Mai 1958 et la naissance de la Cinquième République',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : une quinzaine de constitutions'),
            ('0:31', 'La clé de lecture'),
            ('0:46', "La Révolution et l'Empire"),
            ('2:27', 'Les monarchies limitées'),
            ('3:06', 'La Deuxième République et le Second Empire'),
            ('3:44', 'Piège n° 1 : la leçon de 1848'),
            ('4:17', 'La Troisième République'),
            ('5:33', "Piège n° 2 : la IIIe n'est pas un échec complet"),
            ('5:58', '1940 : la fin de la IIIe'),
            ('6:18', 'De Vichy à la Quatrième République'),
            ('7:32', 'Mai 1958'),
            ('8:01', 'Piège n° 3 : la Ve ne sort pas de nulle part'),
            ('8:24', 'Récap'),
            ('8:57', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'carolingiens',
        "matiere": 'histoire', "niveau": "L1",
        "titre": 'Les Carolingiens : sacre, Charlemagne, Verdun et Quierzy',
        "image": 'img/carolingiens.jpg', "duree": '9:13', "date": '20 décembre 2026', "publie": '2026-12-20T13:00:00+01:00',
        "url": 'https://youtu.be/nCwHG8-fihA',
        "resume": "De Pépin le Bref à Hugues Capet (751-987) : comment les Carolingiens prennent le pouvoir grâce au sacre, comment Charlemagne gouverne l'Empire, pourquoi l'Empire se divise et comment le pouvoir passe aux grands, jusqu'à la naissance de la féodalité. Tout le chapitre expliqué au tableau, avec les deux pièges classiques du partiel.",
        "notions": [
            "Les maires du palais, Charles Martel (732) et la question au pape Zacharie (751)",
            "Le sacre : le roi élu de Dieu ; piège n° 1 : en 751, Pépin est sacré par des évêques francs, pas par le pape",
            "754 : Saint-Denis, patrice des Romains, l'alliance avec la papauté",
            "800 : Charlemagne empereur ; le ministère royal et le serment de fidélité (802)",
            "L'administration : palais, comtes, marquis, missi dominici, capitulaires, plaid général, échevins",
            "La vassalité et le bénéfice, les immunités et l'avoué, la dîme",
            "Louis le Pieux : l'Ordinatio imperii (817) et la pénitence de 833",
            "Le traité de Verdun (843), Coulaines (843), Mersen (847), les Vikings",
            "Piège n° 2 : le capitulaire de Quierzy (877) ne crée pas l'hérédité, il la constate",
            "La naissance de la féodalité, d'Eudes (888) à Hugues Capet (987)",
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', "Introduction : le sacre, l'apport des Carolingiens"),
            ('0:22', 'Les maires du palais et Charles Martel'),
            ('0:48', '751 : Pépin le Bref et la réponse du pape'),
            ('1:06', 'Le sacre : le roi élu de Dieu'),
            ('1:23', 'Piège n° 1 : qui sacre Pépin en 751 ?'),
            ('1:37', "754 : l'alliance avec la papauté"),
            ('2:08', 'Charlemagne empereur (800)'),
            ('2:44', 'Outil n° 1 : le ministère royal'),
            ('3:03', 'Outil n° 2 : le serment de fidélité (802)'),
            ('3:24', 'Outil n° 3 : le palais, les comtes et les marquis'),
            ('3:47', 'Les missi dominici'),
            ('4:05', 'Les capitulaires, le plaid général et les échevins'),
            ('4:27', 'Outil n° 4 : la vassalité et le bénéfice'),
            ('4:53', 'Les immunités et la dîme'),
            ('5:09', "Louis le Pieux et l'Ordinatio imperii (817)"),
            ('5:33', 'La pénitence de 833'),
            ('5:52', 'Le traité de Verdun (843)'),
            ('6:18', 'Coulaines (843) et Mersen (847)'),
            ('6:39', 'Les Vikings et les pouvoirs locaux'),
            ('6:54', 'Le capitulaire de Quierzy (877)'),
            ('7:09', "Piège n° 2 : Quierzy et l'hérédité"),
            ('7:27', 'La naissance de la féodalité'),
            ('7:47', "D'Eudes (888) à Hugues Capet (987)"),
            ('8:16', 'Récapitulatif'),
            ('8:43', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'loi-temps-preuve',
        "matiere": 'intro', "niveau": "L1",
        "titre": 'La loi dans le temps et la preuve : non-rétroactivité, effet immédiat, preuve',
        "image": 'img/loi-temps-preuve.jpg', "duree": '10:12', "date": '25 décembre 2026', "publie": '2026-12-25T13:00:00+01:00',
        "url": 'https://youtu.be/VmTVAVyoGcQ',
        "resume": "Quand une loi change, laquelle s'applique ? Et devant le juge, qui doit prouver quoi ? Tout le chapitre expliqué au tableau : entrée en vigueur et abrogation, non-rétroactivité et ses exceptions, effet immédiat, survie de la loi ancienne dans les contrats, puis charge de la preuve, écrit au-delà de 1 500 €, modes de preuve et preuve déloyale.",
        "notions": [
            'Promulgation (article 10 de la Constitution), publication au Journal officiel, entrée en vigueur (article 1er du code civil)',
            "L'abrogation expresse, tacite, ou après une QPC (article 62 de la Constitution)",
            "Piège : pas d'abrogation par désuétude (l'ordonnance de 1800 sur le pantalon)",
            'La non-rétroactivité (article 2 du code civil), une valeur seulement législative en matière civile',
            'En matière pénale : article 8 de la DDHC, article 112-1 du code pénal, rétroactivité in mitius',
            'Les lois rétroactives, interprétatives (Ass. plén., 23 janvier 2004) et de validation (CEDH, Zielinski, 1999 ; Cons. const., 14 février 2014)',
            "L'effet immédiat de la loi nouvelle (Roubier) : la majorité à 18 ans (1974)",
            "Piège : les contrats et la survie de la loi ancienne, l'ordre public et les effets légaux du contrat",
            'La charge de la preuve (article 1353), les présomptions simples, mixtes et irréfragables (article 1354)',
            'Faits juridiques (article 1358) et actes juridiques (écrit au-delà de 1 500 €, article 1359), le prêt sans écrit et les exceptions',
            'Les cinq modes de preuve : écrit, témoignage, présomptions, aveu, serment',
            'La preuve déloyale : du 7 janvier 2011 au revirement du 22 décembre 2023',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : quelle loi, quelle preuve ?'),
            ('0:20', 'Promulgation, publication, entrée en vigueur'),
            ('0:53', "L'abrogation de la loi"),
            ('1:15', "Piège n° 1 : pas d'abrogation par désuétude"),
            ('1:38', 'La non-rétroactivité (article 2 du code civil)'),
            ('1:54', 'Piège n° 2 : une valeur seulement législative'),
            ('2:18', 'En matière pénale : jamais de rétroactivité plus sévère'),
            ('2:36', 'La loi pénale plus douce (in mitius)'),
            ('2:52', 'Les lois rétroactives et interprétatives'),
            ('3:20', 'Les lois de validation (Zielinski, 1999)'),
            ('3:50', "L'effet immédiat de la loi nouvelle (Roubier)"),
            ('4:07', 'Exemple : la majorité à 18 ans'),
            ('4:24', 'Piège n° 3 : les contrats, survie de la loi ancienne'),
            ('4:49', "L'ordre public et les effets légaux du contrat"),
            ('5:14', 'La preuve'),
            ('5:27', "Ce qu'on prouve : des faits"),
            ('5:39', 'La charge de la preuve (article 1353)'),
            ('5:57', 'Les présomptions légales'),
            ('6:24', 'Preuve libre ou preuve encadrée ?'),
            ('6:39', 'Les faits juridiques'),
            ('6:50', "Piège n° 4 : l'écrit au-delà de 1 500 €"),
            ('7:06', 'Exemple : le prêt sans écrit'),
            ('7:21', "Les exceptions à l'écrit"),
            ('7:45', 'Les cinq modes de preuve, parfaits et imparfaits'),
            ('8:46', 'La preuve déloyale'),
            ('9:03', 'Le revirement du 22 décembre 2023'),
            ('9:24', 'Récapitulatif'),
            ('9:46', 'Conseil pour le partiel'),
        ],
    },
    {
        "id": 'proces-professions',
        "matiere": 'institutions', "niveau": "L1",
        "titre": 'Les principes du procès et les professions de justice',
        "image": 'img/proces-professions.jpg', "duree": '6:49', "date": '29 décembre 2026', "publie": '2026-12-29T13:00:00+01:00',
        "url": 'https://youtu.be/hP-Nvg6glHk',
        "resume": "Qu'est-ce qu'un procès équitable ? Qui sont les magistrats du siège et du parquet ? À quoi servent l'avocat, le greffier, le commissaire de justice et le notaire ? Tout le chapitre expliqué au tableau, avec les textes, les arrêts et les trois pièges classiques du partiel.",
        "notions": [
            "Les sources du procès équitable : Déclaration de 1789 (article 16), Constitution, article 6 de la Convention européenne des droits de l'homme",
            "L'accès au juge, la gratuité de la justice (loi de 1977) et la contribution de 50 € depuis le 1er mars 2026, l'aide juridictionnelle",
            "L'indépendance et l'impartialité (article 64 de la Constitution, récusation)",
            'Le contradictoire (articles 14 à 16 du code de procédure civile) et les droits de la défense (PFRLR, 1976)',
            'La publicité, la motivation et le délai raisonnable (faute lourde, déni de justice)',
            "Piège n° 1 : le double degré de juridiction n'a pas de valeur constitutionnelle",
            "Les magistrats du siège (inamovibles) et du parquet (sous l'autorité du garde des Sceaux)",
            "Piège n° 2 : l'indépendance du parquet, arrêt Moulin contre France (2010), loi de 2013, décision de 2017",
            'Le Conseil supérieur de la magistrature (article 65)',
            "Les juges non professionnels : tribunal de commerce, prud'hommes, jurés d'assises",
            'Piège n° 3 : les juges administratifs forment un corps à part (PFRLR, 1980)',
            'Les auxiliaires de justice : avocat, greffier, commissaire de justice (depuis le 1er juillet 2022), notaire',
        ],
        "exemples": "",
        "chapitres": [
            ('0:00', 'Introduction : un procès, ce sont des garanties'),
            ('0:19', 'Les principes du procès équitable'),
            ('0:34', "L'accès au juge : gratuit, mais pas sans frais"),
            ('1:10', 'Indépendance et impartialité du juge'),
            ('1:30', 'Le contradictoire'),
            ('1:46', 'Les droits de la défense'),
            ('1:59', 'Publicité et motivation'),
            ('2:13', 'Le délai raisonnable'),
            ('2:28', 'Piège n° 1 : le double degré de juridiction'),
            ('2:47', 'Les magistrats'),
            ('3:00', 'Le siège : juger, inamovible'),
            ('3:14', 'Le parquet : poursuivre'),
            ('3:31', 'Piège n° 2 : le parquet est-il indépendant ?'),
            ('4:06', 'Le Conseil supérieur de la magistrature'),
            ('4:22', 'Ceux qui jugent sans être magistrats'),
            ('4:38', 'Piège n° 3 : le juge administratif'),
            ('4:59', "Les auxiliaires de justice : l'avocat"),
            ('5:23', 'Le greffier et le commissaire de justice'),
            ('5:48', 'Le notaire'),
            ('6:01', 'Récapitulatif'),
            ('6:26', 'Conseil pour le partiel'),
        ],
    },
]

METHODES = [
    {
        "id": "dissertation-a-z", "url": "https://youtu.be/1o6xTOvbJV4", "titre": "La dissertation juridique de A à Z", "niveau": "L1", "dispo": True, "fiche": "dissertation-methode",
        "resume": "La méthode complète, du brouillon à la dernière ligne de la copie, sur un sujet de L1 fait en entier : « Le juge et la loi ». Avec la gestion des 3 heures et les 5 erreurs qui coûtent le plus de points.",
        "points": ["Lire le sujet, définir chaque mot et délimiter", "La problématique : la phrase évidente, puis « mais »", "Un plan en deux parties qui répond à la question", "L'introduction en sept éléments", "Chapeaux, paragraphes, transitions"],
    },
    {
        "id": "fiche-arret", "url": "https://www.tiktok.com/@droitautableau/video/7698756874455289120", "titre": "La fiche d'arrêt", "niveau": "L1", "dispo": True,
        "resume": "La méthode étape par étape, sur un vrai arrêt de L1 : Ass. plén., 29 juin 2001 (l'enfant à naître).",
        "points": ["Les faits, la procédure, les thèses en présence", "Le problème de droit, là où on perd le plus de points", "La solution et la façon de la rédiger"],
    },
    {
        "id": "commentaire-arret", "url": "https://www.tiktok.com/@droitautableau/video/7699220762737003808", "titre": "Le commentaire d'arrêt", "niveau": "L1", "dispo": True,
        "resume": "Les quatre étapes du commentaire, sur un grand classique : Ass. plén., 31 mai 1991 (mères porteuses).",
        "points": ["La fiche d'arrêt, qui devient ton introduction", "Sens, valeur, portée : trouver tes idées", "Un plan qui sort de l'arrêt", "La rédaction : citer, expliquer, donner ton avis"],
    },
    {
        "id": "code-civil", "url": "https://www.tiktok.com/@droitautableau/video/7699490578131701025", "titre": "Utiliser ton code civil en examen", "niveau": "L1", "dispo": True,
        "resume": "Trois réflexes pour trouver le bon article en 30 secondes, sur un vrai sujet : le respect du corps humain.",
        "points": ["L'index alphabétique à la fin du code", "Le numéro d'article en haut des pages", "Le sommaire et les décisions résumées sous les articles", "Le piège des vieux arrêts : l'ancien article 1382 est devenu l'article 1240 en 2016"],
    },
    {
        "id": "dissertation", "url": "https://www.tiktok.com/@droitautableau/video/7700161151035821334", "titre": "La dissertation juridique", "niveau": "L1", "dispo": True,
        "resume": "La méthode complète en quatre étapes, sur un sujet de L1 : « La loi est-elle encore l'expression de la volonté générale ? »",
        "points": ["Analyser le sujet : définir chaque mot, sans oublier le petit mot « encore »", "Trouver la problématique : la tension entre 1789 et aujourd'hui", "Un plan en deux parties qui répond à la question", "L'introduction en cinq éléments, et pas de conclusion en droit (en général)"],
    },
    {
        "id": "cas-pratique", "url": "https://www.tiktok.com/@droitautableau/video/7700552377648303393", "titre": "Le cas pratique", "niveau": "L1", "dispo": True,
        "resume": "La méthode en quatre étapes, sur un cas de L1 : Léa, 16 ans, s'achète seule un scooter à 3 000 euros. Ses parents peuvent-ils faire annuler la vente ?",
        "points": ["Qualifier les faits avec les mots du droit", "Poser le problème de droit", "Énoncer la règle (la majeure) : articles 1146, 1148 et 1147 du code civil", "L'appliquer aux faits (la mineure) et conclure clairement"],
    },
    {
        "id": "introduction", "url": "https://www.tiktok.com/@droitautableau/video/7701385934968818977", "titre": "L'intro qui plaît au correcteur", "niveau": "L1", "dispo": True,
        "resume": "Les sept éléments d'une introduction de dissertation juridique, celle que le correcteur lit en premier.",
        "points": ["L'accroche, jamais « depuis la nuit des temps »", "Les définitions et la délimitation du sujet", "Le contexte et l'intérêt du sujet", "La problématique et l'annonce du plan"],
    },
    {
        "id": "problematique", "url": "https://www.tiktok.com/@droitautableau/video/7703512888383769878", "titre": "Trouver une problématique en 30 secondes", "niveau": "L1", "dispo": True,
        "resume": "La méthode du « mais », sur un sujet de L1 : « Le juge et la loi ». La phrase évidente, ce qui la contredit, une seule question. Et ton plan est déjà dedans.",
        "points": ["Écrire la phrase évidente, celle que tout le monde dirait", "Ajouter « mais » et chercher ce qui la contredit", "En faire une seule question, avec les mots du sujet", "Le test : deux réponses défendables, sinon on recommence"],
    },
]

# Rythme de publication, affiché en haut de la page des cours.
RYTHME = "Un nouveau chapitre le mardi et le vendredi à 13 h."

# Annonce temporaire, en deuxième ligne du bouton YouTube de l'accueil et à la place du rythme sur la page des cours. Elle disparaît d'elle-même
# chez le visiteur à la date « fin » (heure de Paris). None = pas d'annonce.
ANNONCE = None

# L'actu juridique de la semaine : une page par semaine (la plus récente en dernier).
# Chaque actu : matiere (clé de COULEURS_ACTU), jour (date ISO), verdict (le tampon sur la photo),
# photo (dans img/actu/, None = aplat de couleur avec le mot-clé), chapo, citation, corps (paragraphes ;
# une ligne qui commence par « ## » devient un intertitre), source.
COULEURS_ACTU = {
    "Libertés publiques": "#C7A8F4", "Droit constitutionnel": "#F28C6B", "Histoire du droit": "#F2A0C4",
    "Droit du travail": "#9EE0B8", "Institutions juridictionnelles": "#8FC7E8", "Procédure pénale": "#F5C26B",
    "Droit pénal": "#E8908F", "Responsabilité civile": "#B8D88A", "Droit administratif": "#A9B8F0",
    "Fonction publique": "#F2C9A0", "Droit de l'Union": "#8FD6D0",
    "Droit de la presse": "#F7D774", "Droit international": "#86B6F6",
    "Bioéthique": "#F7B7A3", "Droits de l'homme": "#C9CED6",
}
ACTUS = [
    {
        "id": "2026-10-25", "numero": 1, "du": "19", "au": "25 octobre 2026", "lecture": 12,
        "chapo": "Le Conseil d'État recadre une annonce du Président, les mutuelles retrouvent le droit d'augmenter leurs tarifs, le Code noir disparaît enfin du droit français. Les six décisions de la semaine, expliquées.",
        "actus": [
            {
                "id": "manifestations", "matiere": "Libertés publiques", "jour": "2026-10-23", "verdict": "Recours rejetés",
                "mot": "Manifs", "photo": "img/actu/2026-10-25-manifestations.jpg",
                "legende": "Le 22 octobre, Emmanuel Macron annonçait l'interdiction des manifestations non syndicales.",
                "titre": "Une phrase de Macron n'interdit pas une manifestation",
                "chapo": "Sept recours contre l'annonce présidentielle ont été rejetés par le Conseil d'État. Ce n'est pas une victoire du gouvernement : pour le juge, cette annonce n'a tout simplement aucun effet juridique.",
                "citation": ("Ces propos ne révèlent pas l'existence d'une décision d'interdire toute manifestation, ni d'une instruction donnée en ce sens aux préfets.", "Conseil d'État, ordonnance du 23 octobre 2026"),
                "corps": [
                    "## Une annonce après les violences du 17 octobre",
                    "La manifestation nationale du 17 octobre a été marquée par de graves violences à Paris, suivies de nouveaux incidents le lendemain. Le 22 octobre, à l'issue d'un conseil de sécurité, Emmanuel Macron recommande qu'il n'y ait pas de manifestation « dans les jours à venir ». Il annonce surtout que les manifestations qui ne sont pas organisées par des syndicats seront interdites par les préfets, et que celles des syndicats seront examinées « conformément au droit ».",
                    "## Sept recours en urgence",
                    "L'annonce provoque une vague de recours. La Ligue des droits de l'Homme, le Syndicat des avocats de France, le Syndicat de la magistrature, plusieurs associations et sept partis politiques saisissent le juge des référés du Conseil d'État. Ils utilisent le référé-liberté, la procédure d'urgence qui permet d'obtenir en 48 heures la suspension d'une décision portant une atteinte grave et manifestement illégale à une liberté fondamentale.",
                    "## Pas de décision, donc rien à suspendre",
                    "Le juge rappelle d'abord le principe : la liberté de manifester est une liberté fondamentale, et une interdiction « ne peut être prise qu'en dernier recours ». Puis il constate que la déclaration du Président n'est ni une décision ni une instruction aux préfets. Elle n'est donc « pas susceptible d'avoir par elle-même des effets sur l'exercice de la liberté de manifester ». Les recours sont rejetés sans même d'audience, parce qu'ils étaient manifestement voués à l'échec.",
                    "## Ce que ça change pour les préfets",
                    "C'est le passage le plus important de l'ordonnance. Chaque préfet doit apprécier lui-même « la réalité et l'ampleur des risques de troubles à l'ordre public », manifestation par manifestation. Il ne peut pas justifier une interdiction « par la seule référence à la déclaration litigieuse ». Autrement dit, une interdiction générale des manifestations non syndicales serait illégale. Et chaque arrêté préfectoral d'interdiction pourra être attaqué, lui, devant le juge.",
                    "Retiens la leçon de contentieux administratif : on n'attaque pas des mots, on attaque des actes. Une déclaration politique ne fait pas grief tant qu'aucune mesure ne la traduit en droit.",
                ],
                "source": ("CE, ord. réf., 23 octobre 2026, n° 520729 et autres", "https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2026-10-23/520729"),
            },
            {
                "id": "mutuelles", "matiere": "Droit constitutionnel", "jour": "2026-10-23", "verdict": "Censuré",
                "mot": "Mutuelles", "photo": "img/actu/2026-10-25-mutuelles.jpg",
                "legende": "Les complémentaires santé retrouvent la liberté de fixer leurs tarifs.",
                "titre": "Le gel des cotisations de mutuelle est censuré",
                "chapo": "La loi interdisait toute hausse des cotisations de complémentaire santé en 2026. Saisi par les mutuelles et les assureurs, le Conseil constitutionnel juge ce gel trop brutal.",
                "citation": ("Une atteinte disproportionnée à la liberté d'entreprendre et à la liberté contractuelle.", "Conseil constitutionnel, décision du 23 octobre 2026"),
                "corps": [
                    "## Une taxe, et un gel pour l'accompagner",
                    "La loi de financement de la sécurité sociale pour 2026, votée fin 2025, crée une contribution exceptionnelle à la charge des organismes de complémentaire santé : mutuelles, assureurs, institutions de prévoyance. Pour éviter qu'ils ne fassent payer cette taxe à leurs assurés, le législateur ajoute une phrase à l'article 13 : « Pour l'année 2026, le montant de ces cotisations ne peut être augmenté par rapport à celui applicable pour l'année 2025. »",
                    "## Deux QPC venues du Conseil d'État",
                    "La Mutualité française, la Fédération française de l'assurance et une organisation patronale de l'alimentation contestent ce gel. Le Conseil d'État transmet leurs questions prioritaires de constitutionnalité en juillet. Leur argument principal : bloquer les tarifs empêche de suivre la hausse des dépenses de santé, alors même que les contrats de 2026 avaient déjà été signés.",
                    "## Un but légitime, un moyen excessif",
                    "Le Conseil raisonne en trois temps, comme toujours en matière de liberté d'entreprendre. Il y a bien une atteinte : les organismes ne peuvent plus fixer librement leurs prix. Le but est légitime : protéger les assurés est un objectif d'intérêt général. Mais le moyen va trop loin, parce que le gel s'oppose à toute augmentation « quelle qu'en soit la cause ». Même une hausse justifiée par l'augmentation structurelle du coût des soins devient impossible. D'où la censure.",
                    "## Une censure immédiate",
                    "Le Conseil aurait pu reporter les effets de sa décision pour laisser le temps au Parlement de corriger le texte. Il refuse : « aucun motif » ne le justifie. Le gel disparaît dès la publication de la décision et ne peut plus être appliqué dans les affaires en cours. Attention, seule la phrase sur le gel tombe : la contribution exceptionnelle, elle, reste due.",
                    "C'est un exemple parfait de contrôle de proportionnalité en QPC, et un rappel utile : la liberté d'entreprendre et la liberté contractuelle, toutes deux tirées de l'article 4 de la Déclaration de 1789, ne sont pas absolues, mais leurs limites doivent rester mesurées.",
                ],
                "source": ("Cons. const., déc. n° 2026-1230/1231 QPC du 23 octobre 2026", "https://www.conseil-constitutionnel.fr/decision/2026/20261230_1231QPC.htm"),
            },
            {
                "id": "code-noir", "matiere": "Histoire du droit", "jour": "2026-10-20", "verdict": "Abrogé",
                "mot": "Code noir", "photo": "img/actu/2026-10-25-code-noir.jpg", "fit": "contain",
                "legende": "Page de titre d'une édition du Code noir imprimée à Paris en 1718.",
                "titre": "Le Code noir est enfin abrogé, 341 ans après",
                "chapo": "Inapplicable depuis l'abolition de l'esclavage en 1848, le Code noir n'avait jamais été retiré du droit français. C'est chose faite avec le vote définitif du Sénat, le 20 octobre.",
                "citation": ("Le Code noir a organisé et légitimé l'esclavage. Il n'a plus sa place dans notre droit.", "Naïma Moutchou, ministre des Outre-mer"),
                "corps": [
                    "## Un texte qui faisait des êtres humains des biens",
                    "Le Code noir, c'est le nom donné à « l'édit du Roy sur les esclaves des îles de l'Amérique » de mars 1685, signé sous Louis XIV. Il encadrait l'esclavage dans les colonies françaises. Les personnes réduites en esclavage y étaient traitées comme des biens meubles, que l'on pouvait acheter, vendre ou transmettre. La fuite était punie de mutilations, du marquage au fer, voire de la mort.",
                    "## Caduc depuis 1848, mais jamais abrogé",
                    "Le décret du 27 avril 1848 abolit l'esclavage. À partir de là, le Code noir ne peut plus s'appliquer : une règle nouvelle incompatible avec l'ancienne la prive d'effet. C'est ce qu'on appelle une abrogation implicite. Mais aucun texte n'avait jamais visé expressément l'édit de 1685. Il restait donc, en théorie, dans l'ordre juridique français, sans aucun effet.",
                    "## Une loi votée à l'unanimité",
                    "La proposition de loi du député guadeloupéen Max Mathiasin a été adoptée à l'unanimité par l'Assemblée nationale en mai, puis votée dans les mêmes termes par le Sénat le 20 octobre. Elle abroge l'édit de 1685 ainsi que tous les textes pris pour son application. Elle ajoute que les textes qui ont réduit des êtres humains à l'état de biens meubles sont « indissociables du crime contre l'humanité constitué par la traite et l'esclavage », en écho à la loi Taubira du 21 mai 2001. Enfin, le Gouvernement devra remettre dans l'année un rapport sur le droit colonial encore en vigueur outre-mer et sur la place de l'esclavage dans les programmes scolaires.",
                    "## Une portée symbolique, mais pas seulement",
                    "Juridiquement, rien ne change : le texte ne s'appliquait plus. Mais l'abrogation expresse dit clairement ce que le droit pense de ce texte. Comme l'a résumé la ministre Aurore Bergé : « Reconnaître, ce n'est ni solder, ni tourner la page. » Il ne reste plus qu'à promulguer la loi.",
                    "Pour une introduction de dissertation sur l'abrogation, la hiérarchie des normes ou l'histoire du droit colonial, difficile de trouver meilleure accroche.",
                ],
                "source": ("Proposition de loi portant abrogation du « code noir », Sénat", "https://www.senat.fr/leg/ppl26-056.html"),
            },
            {
                "id": "harcelement", "matiere": "Droit du travail", "jour": "2026-10-21", "verdict": "Cassation",
                "mot": "Harcèlement", "photo": "img/actu/2026-10-25-harcelement.jpg",
                "legende": "La répétition d'un même comportement suffit à caractériser le harcèlement.",
                "titre": "Harcèlement moral : des faits identiques répétés suffisent",
                "chapo": "Une salariée avait été sollicitée 279 fois pendant ses congés et sa période de chômage partiel. La cour d'appel n'y avait pas vu de harcèlement. La Cour de cassation corrige.",
                "citation": ("L'existence d'un harcèlement n'implique pas que la répétition exigée par l'article L. 1152-1 s'attache à des agissements de nature différente.", "Cour de cassation, chambre sociale, 21 octobre 2026"),
                "corps": [
                    "## 279 messages pendant que le contrat était suspendu",
                    "Une responsable commerciale, en poste depuis 2010, est arrêtée pour maladie fin 2019, puis placée en activité partielle et en congés au printemps 2020. Entre octobre 2019 et mai 2020, elle relève 279 sollicitations de son employeur pendant ses congés et ses périodes d'activité partielle, c'est-à-dire à des moments où elle n'avait pas à travailler. En janvier 2021, pendant un nouvel arrêt, on lui propose même un séminaire commercial. Elle est finalement déclarée inapte, puis licenciée en octobre 2021.",
                    "## Pour la cour d'appel, un seul fait ne suffit pas",
                    "La salariée demande la reconnaissance d'un harcèlement moral et la nullité de son licenciement. La cour d'appel de Chambéry rejette sa demande : elle ne retient qu'un seul fait établi, les sollicitations, et estime que cela ne forme pas un ensemble d'éléments permettant de présumer un harcèlement. Implicitement, elle exige plusieurs types d'agissements.",
                    "## La répétition, pas la diversité",
                    "La Cour de cassation casse cet arrêt. L'article L. 1152-1 du code du travail définit le harcèlement moral comme des « agissements répétés » qui dégradent les conditions de travail. Rien n'impose que ces agissements soient de nature différente : le même comportement, répété des centaines de fois, peut suffire. La Cour reproche aussi aux juges d'appel de ne pas avoir examiné les certificats médicaux de la salariée, qui faisaient état de troubles anxiodépressifs.",
                    "## Comment se prouve un harcèlement",
                    "L'arrêt rappelle au passage le mécanisme de preuve de l'article L. 1154-1. Le salarié présente des éléments de fait qui, pris dans leur ensemble et avec les documents médicaux, laissent supposer un harcèlement. C'est ensuite à l'employeur de prouver que ses agissements sont étrangers à tout harcèlement. L'affaire est renvoyée devant la cour d'appel de Grenoble.",
                    "L'arrêt est publié au Bulletin, ce qui signale une solution de principe. À l'heure des messages professionnels envoyés à toute heure, il risque d'être souvent cité.",
                ],
                "source": ("Cass. soc., 21 octobre 2026, n° 25-10.793, publié au Bulletin", "https://www.courdecassation.fr/decision/6ad888927a1020213707fbe3"),
            },
            {
                "id": "ia", "matiere": "Institutions juridictionnelles", "jour": "2026-10-22", "verdict": "Charte adoptée",
                "mot": "IA", "photo": "img/actu/2026-10-25-ia.jpg",
                "legende": "La Cour de cassation, quai de l'Horloge, à Paris.",
                "titre": "Aucun jugement ne sera rendu par une IA",
                "chapo": "La plus haute juridiction judiciaire se dote d'une charte éthique sur l'intelligence artificielle. Le principe de départ est clair : l'IA peut aider le juge, jamais juger à sa place.",
                "citation": ("Aucune décision de justice ne peut être produite de manière automatisée, même sous contrôle du magistrat.", "Charte éthique de l'IA de la Cour de cassation"),
                "corps": [
                    "## Pourquoi une charte",
                    "La Cour de cassation utilise déjà l'intelligence artificielle, par exemple pour orienter les pourvois ou anonymiser les décisions. Un rapport de 2025 lui recommandait de se fixer un cadre éthique. La charte adoptée le 22 octobre va au-delà des règles imposées par la loi, « au nom de l'office propre du juge de cassation ». Elle nomme clairement les risques : l'appauvrissement du raisonnement juridique, la perte de diversité intellectuelle et la « fixité du droit ».",
                    "## Le juge reste aux commandes",
                    "Premier principe : la prééminence humaine. Aucune décision ne peut être produite automatiquement, même si un magistrat la relit ensuite. Dans le travail juridictionnel, l'IA est « cantonnée à des tâches d'appui » : chercher, trier, résumer. Aucun outil d'IA générative ne peut être imposé à un magistrat.",
                    "## Vérifier, et assumer",
                    "La charte demande de se méfier des biais, notamment le biais d'ancrage (se laisser influencer par la première réponse) et le biais de confirmation. Elle exige de vérifier tout ce que produit l'IA, en particulier « les références juridiques, dans leur existence, leur hiérarchie et leur portée ». Et elle pose une règle simple : « L'auteur d'un travail en répond seul, quel que soit l'outil utilisé. » Un nouvel arrivant doit d'ailleurs savoir faire son travail sans IA avant d'apprendre à s'en servir.",
                    "## Le secret du délibéré protégé",
                    "Aucun document contenant des données personnelles ou couvert par le secret du délibéré ne peut être envoyé à un outil externe. La Cour privilégie ses propres outils, qui doivent être « sécurisés, robustes, audités et documentés ». La charte sera revue au moins tous les deux ans.",
                    "Pourquoi la « fixité du droit » inquiète-t-elle ? Parce que la jurisprudence évolue quand des juges raisonnent à nouveau sur des situations nouvelles. Une machine nourrie des décisions passées tend à les reproduire. C'est un excellent sujet d'oral, et un conseil valable pour toi aussi : vérifie chaque article et chaque arrêt qu'une IA te propose.",
                ],
                "source": ("Cour de cassation, « IA : la Cour se dote d'une charte éthique », 22 octobre 2026", "https://www.courdecassation.fr/toutes-les-actualites/2026/10/22/ia-la-cour-se-dote-dune-charte-ethique"),
            },
            {
                "id": "rue-des-rosiers", "matiere": "Procédure pénale", "jour": "2026-10-21", "verdict": "Pourvoi rejeté",
                "mot": "Rue des Rosiers", "photo": "img/actu/2026-10-25-rue-des-rosiers.jpg",
                "legende": "La rue des Rosiers, dans le 4e arrondissement de Paris.",
                "titre": "Rue des Rosiers : le procès aura lieu",
                "chapo": "Plus de quarante ans après l'attentat, un des accusés contestait son renvoi devant la cour d'assises. La Cour de cassation juge son appel irrecevable : il était en fuite.",
                "citation": None,
                "corps": [
                    "## L'attentat du 9 août 1982",
                    "Ce jour-là, en plein Paris, un commando lance un engin explosif dans le restaurant Jo Goldenberg, rue des Rosiers, puis ouvre le feu à l'arme automatique sur les clients et les passants. Six personnes sont tuées, vingt blessées. L'enquête attribue l'attentat au Fatah-Conseil révolutionnaire, le groupe d'Abou Nidal.",
                    "## Un accusé remis à la France en 2026",
                    "Après plus de quarante ans d'instruction, le juge renvoie six personnes devant la cour d'assises de Paris spécialement composée, compétente en matière de terrorisme, le 31 juillet 2025. L'un des accusés, visé par un mandat d'arrêt depuis 2015, est remis à la France par les autorités palestiniennes le 16 avril 2026. Il fait aussitôt appel de l'ordonnance qui le renvoie aux assises. La chambre de l'instruction déclare cet appel irrecevable.",
                    "## Qu'est-ce qu'être « en fuite » ?",
                    "Pour l'accusé, vivre à l'étranger ne suffit pas à être en fuite : il faudrait des actes positifs pour se cacher, et la preuve qu'il savait être recherché. La Cour de cassation n'est pas d'accord. Il a vécu en Palestine pendant toute l'instruction, ne pouvait ignorer les poursuites vu la médiatisation de l'attentat et ses propres déclarations, et ne s'est jamais présenté à la justice française. Il a donc « entendu se soustraire aux poursuites ».",
                    "## Arrêté, mais toujours pas partie à l'instruction",
                    "L'accusé soutenait aussi qu'une fois arrêté et informé de l'ordonnance, il n'était plus en fuite et pouvait faire appel. La Cour répond que ni l'arrestation, ni la détention, ni la notification de l'ordonnance ne lui donnent la qualité de partie à l'information, qui ouvre le droit d'appel. Il n'est pas privé d'un procès équitable pour autant : il pouvait demander l'annulation de son extradition, et il exercera tous les droits de la défense devant la cour d'assises.",
                    "L'arrêt est publié au Bulletin. Il précise la notion de fuite, et rappelle qu'on ne peut pas se soustraire à la justice pendant des années puis contester la procédure menée sans soi. Le procès peut maintenant se tenir.",
                ],
                "source": ("Cass. crim., 21 octobre 2026, n° 26-85.257, publié au Bulletin", "https://www.courdecassation.fr/decision/6adb185d7a102021375ed345"),
            },
        ],
    },
    {
        "id": "2026-11-01", "numero": 2, "du": "26 octobre", "au": "1er novembre 2026", "lecture": 11,
        "chapo": "Le Sénat veut faire payer les casseurs et vote l'imprescriptibilité des viols sur mineurs, le Conseil d'État recadre la HATVP, Bruxelles gèle les projets nationaux sur les réseaux sociaux. Les six actus de la semaine, expliquées.",
        "actus": [
            {
                "id": "casseurs-payeurs", "matiere": "Responsabilité civile", "jour": "2026-10-27", "verdict": "Adopté au Sénat",
                "mot": "Casseurs-payeurs", "photo": "img/actu/2026-11-01-casseurs-payeurs.jpg",
                "legende": "Paris, 17 octobre 2026 : des pompiers éteignent une voiture incendiée en marge de la manifestation. Photo : Jorge Jaramillo, CC BY-SA 4.0, via Wikimedia Commons, recadrée.",
                "titre": "Le Sénat veut faire payer les casseurs, même ceux qui n'ont rien cassé",
                "chapo": "Dix jours après les violences du 17 octobre à Paris, le Sénat adopte le projet de loi « casseurs-payeurs ». Il crée une responsabilité civile collective, plafonnée à 10 000 euros, et rend saisissables des prestations sociales.",
                "citation": ("Il ne faut rien s'interdire. Le pacte de solidarité a été rompu.", "Gérard Larcher, président du Sénat"),
                "corps": [
                    "## Qui paie les dégâts aujourd'hui ?",
                    "Quand une manifestation dégénère, c'est d'abord l'État qui indemnise. L'article L. 211-10 du code de la sécurité intérieure le rend civilement responsable des dégâts causés par des attroupements. Il peut ensuite se retourner contre les auteurs, mais encore faut-il les identifier et prouver ce que chacun a fait. C'est la logique classique de la responsabilité civile : on répare le dommage que l'on a soi-même causé par sa faute (article 1240 du code civil).",
                    "## Une responsabilité de groupe",
                    "Le projet de loi change cette logique. Toute personne qui a sciemment participé à un groupement formé pour commettre des violences ou des dégradations pourrait être tenue de réparer les dommages, même sans les avoir causés elle-même, dans la limite de 10 000 euros. Pour faciliter la preuve, le Sénat a aussi assoupli l'usage des drones pendant les manifestations, ajouté une peine d'interdiction du territoire pour certains étrangers condamnés et prévu la possibilité d'interdire de manifester à des personnes identifiées comme dangereuses.",
                    "## Le RSA et les APL pourraient être saisis",
                    "Les prestations sociales sont en principe insaisissables, parce qu'elles servent à vivre. Le texte fait une exception pour recouvrer les dommages et intérêts : allocations familiales, aides au logement et, sur amendement des rapporteurs, RSA et prime d'activité. Un « reste à vivre » serait maintenu et le montant prélevé fixé par décret. Le texte a été adopté le 27 octobre par 229 voix contre 105.",
                    "## Un texte contesté",
                    "À gauche, on dénonce un texte « largement inconstitutionnel ». Pour le sénateur Fabien Gay, « plus aucune manifestation ne pourra avoir lieu dans ce pays ». Le ministre de l'Intérieur, Laurent Nuñez, a lui-même annoncé qu'il demanderait l'avis du Conseil d'État sur les ajouts du Sénat, pour vérifier que l'équilibre entre solidarité et réparation est respecté. Le texte part maintenant à l'Assemblée nationale, où le gouvernement n'a pas de majorité, et le Conseil constitutionnel devrait être saisi s'il est voté.",
                    "Un bon exemple pour un TD de responsabilité civile : jusqu'où peut-on faire répondre quelqu'un d'un dommage qu'il n'a pas causé ? Et pour les libertés publiques : à partir de quand une mesure dissuade-t-elle de manifester ?",
                ],
                "source": ("Sénat, scrutin public n° 41 du 27 octobre 2026", "https://www.senat.fr/scrutin-public/2026/scr2026-41.html"),
            },
            {
                "id": "imprescriptibilite", "matiere": "Droit pénal", "jour": "2026-10-28", "verdict": "Adopté au Sénat",
                "mot": "Sans limite", "photo": "img/actu/2026-11-01-imprescriptibilite.jpg",
                "legende": "Le palais du Luxembourg, siège du Sénat. Photo : Luis Miguel Bugallo Sánchez (Lmbuga), CC BY-SA 4.0, via Wikimedia Commons, recadrée.",
                "titre": "Viols sur mineurs : le Sénat vote l'imprescriptibilité",
                "chapo": "Aujourd'hui, une victime de viol dans l'enfance peut porter plainte jusqu'à ses 48 ans. Le Sénat veut supprimer toute limite. Si la mesure va au bout, ce serait le premier crime imprescriptible après les crimes contre l'humanité.",
                "citation": None,
                "corps": [
                    "## Ce que dit le droit aujourd'hui",
                    "La prescription de l'action publique, c'est le délai au-delà duquel on ne peut plus poursuivre l'auteur d'une infraction. Pour un crime, il est en principe de 20 ans (article 7 du code de procédure pénale). Pour les crimes sexuels commis sur un mineur, le délai est plus long et ne commence à courir qu'à la majorité de la victime : 30 ans depuis la loi du 3 août 2018. Une victime peut donc porter plainte jusqu'à 48 ans. Depuis la loi du 21 avril 2021, ce délai peut même être prolongé si l'auteur commet un nouveau viol sur un autre mineur : c'est la « prescription glissante ».",
                    "## Le vote du 28 octobre",
                    "Le Sénat examinait le projet de loi sur la protection des enfants, en première lecture. Sa commission des lois avait supprimé l'article 11 bis A, ajouté par l'Assemblée nationale le 16 juillet. En séance, les sénateurs l'ont rétabli par 252 voix contre 80, sous une forme plus étroite : seuls les crimes sexuels sur mineurs, c'est-à-dire le viol, le viol aggravé et le viol incestueux, deviendraient imprescriptibles. La version des députés allait plus loin et visait aussi d'autres crimes graves contre les enfants. Le gouvernement a soutenu la version resserrée, jugée moins exposée à une censure.",
                    "## Les arguments pour et contre",
                    "Pour ses défenseurs, la mesure tient compte d'une réalité : beaucoup de victimes ne parlent que des décennies plus tard, parfois après une amnésie traumatique. L'imprescriptibilité ne garantit pas une condamnation, seulement qu'une plainte pourra être examinée, avec la présomption d'innocence et les droits de la défense. Les rapporteures, Agnès Canayer et Dominique Vérien, s'y opposaient : plus le temps passe, plus les preuves s'effacent, et plus le risque d'erreur judiciaire augmente. Elles craignent aussi qu'on étende ensuite l'imprescriptibilité à d'autres crimes.",
                    "## Et maintenant ?",
                    "Le Sénat doit voter l'ensemble du projet de loi le mardi 3 novembre, puis une commission mixte paritaire devra trouver un texte commun aux deux chambres. Le Conseil constitutionnel sera probablement saisi. En 2019, il a jugé que la prescription n'était pas un principe fondamental reconnu par les lois de la République, mais il vérifie que les règles retenues ne sont pas manifestement inadaptées à la gravité des infractions. Dernier point à retenir : une loi qui allonge la prescription s'applique aux faits qui ne sont pas encore prescrits, jamais à ceux qui le sont déjà (article 112-2 du code pénal).",
                    "Pour une dissertation sur la prescription, le temps et la justice pénale, ou sur la protection des mineurs, c'est l'actualité à citer cette année.",
                ],
                "source": ("Sénat, séance du 28 octobre 2026, art. 11 bis A du projet de loi sur la protection des enfants", "https://www.publicsenat.fr/actualites/parlementaire/protection-de-lenfance-le-senat-retablit-limprescriptibilite-des-crimes-sexuels-sur-mineurs"),
            },
            {
                "id": "hatvp", "matiere": "Droit administratif", "jour": "2026-10-29", "verdict": "Annulé",
                "mot": "HATVP", "photo": "img/actu/2026-11-01-hatvp.jpg",
                "legende": "Le Palais-Royal, siège du Conseil d'État. Photo : Conseil d'État, via Wikimedia Commons.",
                "titre": "La HATVP n'est pas un juge pénal",
                "chapo": "Pour la première fois, le Conseil d'État contrôle la façon dont la Haute Autorité pour la transparence de la vie publique encadre un ministre. Il annule ses délibérations visant Éric Lombard, ancien ministre de l'Économie et ancien directeur général de la Caisse des dépôts.",
                "citation": ("Il n'appartient pas à la HATVP de se prononcer sur l'existence d'un risque pénal.", "Conseil d'État, assemblée du contentieux, 29 octobre 2026, n° 505836"),
                "corps": [
                    "## Un ministre venu de la Caisse des dépôts",
                    "Éric Lombard dirigeait la Caisse des dépôts et consignations quand il est nommé ministre de l'Économie, le 23 décembre 2024. Comme tout ministre, il remet une déclaration d'intérêts à la HATVP. En 2025, celle-ci estime qu'il ne peut pas exercer toutes ses attributions à l'égard de la Caisse et de ses filiales, notamment à cause d'un risque de prise illégale d'intérêts. Plus tard, une fois sorti du gouvernement, elle s'oppose aussi à ce qu'il siège au conseil d'administration d'une filiale, en invoquant le risque de « pantouflage ».",
                    "## Premier point : la HATVP ne juge pas le risque pénal",
                    "Le Premier ministre attaque la première délibération. Le Conseil d'État, réuni dans sa formation la plus solennelle, précise le rôle de la HATVP. Elle doit vérifier si les intérêts d'un ministre ont une intensité suffisante pour faire douter de son impartialité. Mais dire s'il risque de commettre une infraction, c'est le travail du seul juge pénal. Elle s'est aussi trompée en considérant que toutes les filiales de la Caisse avaient forcément des intérêts opposés à ceux de l'État : il faut regarder, au cas par cas, leur objet, leurs statuts, leur capital et leur gouvernance.",
                    "## Second point : le pantouflage, c'est différent",
                    "Pour le départ vers le privé, la logique est inverse. La loi charge la HATVP de contrôler le risque de pantouflage (article 432-13 du code pénal). Elle n'a pas à prouver que l'infraction serait constituée, seulement à apprécier le risque qu'elle le soit, sous le contrôle du juge administratif. Un mandat d'administrateur, même bénévole, est bien une activité lucrative. Mais ici, la HATVP n'a pas démontré que M. Lombard avait présidé la filiale en tant qu'agent public, plutôt qu'en tant que représentant de l'actionnaire. Les trois délibérations sont annulées.",
                    "## Pourquoi c'est important",
                    "Créée en 2013 après l'affaire Cahuzac, la HATVP est une autorité administrative indépendante. Ses décisions peuvent donc être contestées devant le juge administratif, comme n'importe quel acte administratif. Cet arrêt fixe les limites de son pouvoir : elle prévient les conflits d'intérêts, elle ne juge pas les infractions.",
                    "À retenir pour un cours sur les autorités administratives indépendantes : indépendantes du gouvernement, oui, mais pas du juge.",
                ],
                "source": ("CE, Ass., 29 octobre 2026, n° 505836 et n° 514106", "https://conseil-etat.fr/actualites/prevention-des-conflits-d-interets-le-conseil-d-etat-precise-les-regles-et-l-office-de-la-haute-autorite-pour-la-transparence-de-la-vie-publique"),
            },
            {
                "id": "calot", "matiere": "Fonction publique", "jour": "2026-10-27", "verdict": "Sanction annulée",
                "mot": "Calot", "photo": "img/actu/2026-11-01-calot.jpg",
                "legende": "L'hôpital de la Pitié-Salpêtrière, à Paris. Photo : Marie-Lan Nguyen, CC BY 2.5, via Wikimedia Commons, recadrée.",
                "titre": "Infirmière au calot : la sanction de l'AP-HP est annulée",
                "chapo": "Une infirmière de la Pitié-Salpêtrière refusait d'ôter le calot en tissu qu'elle portait chaque jour. L'AP-HP l'avait exclue huit mois. Le tribunal administratif de Paris juge la sanction disproportionnée.",
                "citation": ("Un manquement à l'obligation d'obéissance hiérarchique [qui] peut faire l'objet d'une sanction disciplinaire.", "Tribunal administratif de Paris, 27 octobre 2026, cité par l'AFP"),
                "corps": [
                    "## Une affaire qui dure depuis un an",
                    "Infirmière à la Pitié-Salpêtrière depuis 2018, Majdouline B. porte tous les jours un calot, ce bonnet en tissu habituellement utilisé au bloc opératoire ou en réanimation. Après plusieurs refus de l'enlever, l'AP-HP la révoque en novembre 2025. En janvier, le juge des référés suspend la révocation et elle est réintégrée. L'AP-HP la remplace alors par une exclusion temporaire de huit mois, par un arrêté du 19 janvier 2026. C'est cette sanction que le tribunal vient d'annuler.",
                    "## Refuser un ordre reste une faute",
                    "Le tribunal ne donne pas entièrement raison à l'infirmière. L'ordre d'enlever le calot n'était pas manifestement illégal. Or un agent public doit se conformer aux instructions de sa hiérarchie, sauf ordre manifestement illégal et de nature à compromettre gravement un intérêt public. Ses refus répétés constituaient donc bien une faute disciplinaire.",
                    "## Mais pas une faute qui vaut huit mois",
                    "L'AP-HP invoquait des règles d'hygiène. Le tribunal constate qu'aucune règle interne n'interdisait le calot : les recommandations du comité de lutte contre les infections demandaient seulement d'attacher les cheveux et de porter un équipement particulier dans certains services. Le risque infectieux n'était pas démontré. Au vu de son ancienneté, de l'absence de préjudice prouvé pour le service et de ses compétences jamais contestées, huit mois d'exclusion, c'était trop. Sa carrière doit être reconstituée.",
                    "## Ce que le jugement ne tranche pas",
                    "L'affaire a été très médiatisée, certains y voyant un signe religieux déguisé, d'autres une discrimination. Le jugement ne se prononce ni sur la neutralité religieuse ni sur la discrimination : il ne statue que sur la sanction. L'AP-HP a annoncé qu'elle faisait appel.",
                    "C'est une illustration parfaite du contrôle de proportionnalité des sanctions disciplinaires, que le Conseil d'État exerce pleinement depuis l'arrêt Dahan de 2013 : le juge vérifie que la faute existe, puis que la sanction n'est pas trop lourde.",
                ],
                "source": ("TA Paris, 27 octobre 2026 (Acteurs publics, 28 octobre 2026)", "https://acteurspublics.fr/articles/port-du-calot-par-une-infirmiere-a-lhopital-le-juge-administratif-rappelle-le-principe-de-proportionnalite-des-sanctions-disciplinaires/"),
            },
            {
                "id": "reseaux-sociaux", "matiere": "Droit de l'Union", "jour": "2026-10-29", "verdict": "Gel d'un an",
                "mot": "Réseaux sociaux", "photo": "img/actu/2026-11-01-reseaux-sociaux.jpg",
                "legende": "Le Berlaymont, siège de la Commission européenne, à Bruxelles. Photo : Fred Romero, CC BY 2.0, via Wikimedia Commons, recadrée.",
                "titre": "Réseaux sociaux et mineurs : Bruxelles gèle les projets nationaux",
                "chapo": "L'Autriche voulait interdire les réseaux sociaux aux moins de 14 ans. La Commission européenne répond en reportant d'au moins un an tout projet national de ce type, le temps d'adopter une règle commune.",
                "citation": ("Tous les enfants dans l'UE méritent le même niveau de sécurité en ligne.", "Thomas Regnier, porte-parole de la Commission européenne"),
                "corps": [
                    "## Pourquoi Bruxelles peut bloquer une loi nationale",
                    "Un État qui veut adopter une règle technique touchant aux services en ligne doit d'abord la notifier à la Commission, en vertu de la directive (UE) 2015/1535. Pendant ce temps, il ne peut pas l'adopter : c'est la période de « statu quo ». Elle dure normalement trois mois, mais elle peut aller jusqu'à douze mois quand la Commission annonce qu'elle va proposer une législation européenne sur le même sujet. C'est ce qu'elle a fait le 29 octobre, après la notification autrichienne.",
                    "## Le « Kids Act » en préparation",
                    "La Commission a présenté mi-septembre un projet de texte sur la protection des enfants en ligne, surnommé « Kids Act ». Il doit encore être adopté dans les mêmes termes par le Parlement européen et par le Conseil, qui réunit les 27 États. Bruxelles veut éviter que chaque pays fixe son propre âge minimum : des règles différentes d'un État à l'autre seraient, selon elle, impossibles à faire respecter pour des plateformes qui opèrent partout dans l'Union.",
                    "## Et la France ?",
                    "Le Parlement avait voté cet été une loi interdisant les réseaux sociaux aux moins de 15 ans. Le Conseil constitutionnel l'a censurée le 14 août (décision n° 2026-911 DC) : l'interdiction portait « une atteinte disproportionnée à la liberté d'expression et de communication », parce qu'elle était indifférenciée et obligeait tous les internautes, majeurs compris, à prouver leur âge sans garanties suffisantes. Emmanuel Macron a promis un nouveau texte « juridiquement robuste » pour le printemps 2027. Selon l'AFP, la France ne devrait pas être concernée par le gel, car elle avait notifié son projet avant la présentation du Kids Act, mais ce point reste incertain.",
                    "## Une question de compétence",
                    "Derrière ce gel, il y a une question classique de droit de l'Union : qui est compétent ? Les plateformes relèvent déjà du règlement sur les services numériques (DSA), qui impose une protection renforcée des mineurs. Plus l'Union légifère sur un sujet, moins les États peuvent adopter leurs propres règles.",
                    "Un bon exemple pour illustrer l'harmonisation du marché intérieur, et la façon dont le droit européen encadre le pouvoir du législateur national.",
                ],
                "source": ("Commission européenne, annonce du 29 octobre 2026 (Le Club des juristes)", "https://www.leclubdesjuristes.com/en-bref/la-commission-europeenne-gele-toute-legislation-nationale-visant-a-interdire-les-reseaux-sociaux-aux-mineurs-18128/"),
            },
            {
                "id": "philippe", "matiere": "Procédure pénale", "jour": "2026-10-29", "verdict": "Témoin assisté",
                "mot": "Témoin assisté", "photo": "img/actu/2026-11-01-philippe.jpg",
                "legende": "Édouard Philippe en 2017, alors Premier ministre. Photo : Nicolas Richoffer, CC BY-SA 4.0, via Wikimedia Commons, recadrée.",
                "titre": "Édouard Philippe : témoin assisté, pas mis en examen",
                "chapo": "Entendu toute une journée par deux juges d'instruction sur des soupçons de détournement de fonds publics au Havre, l'ancien Premier ministre ressort avec le statut de témoin assisté. Un statut intermédiaire, qu'il faut savoir distinguer de la mise en examen.",
                "citation": ("Edouard Philippe se félicite de cette décision favorable qui confirme qu'il n'y a rien à lui reprocher dans cette affaire.", "Emmanuel Marsigny, avocat d'Édouard Philippe"),
                "corps": [
                    "## L'affaire de la Cité numérique",
                    "En juillet 2020, la communauté urbaine du Havre, présidée par Édouard Philippe, signe une convention avec l'association LH French Tech pour animer la Cité numérique de la ville, avec 2,154 millions d'euros de compensation. Une ancienne directrice générale adjointe alerte le Parquet national financier en 2023, puis porte plainte avec constitution de partie civile en 2025. Elle évoque un détournement de fonds publics, du favoritisme et une prise illégale d'intérêts. Une information judiciaire a été ouverte en mai 2026. Ces faits sont contestés et restent à établir.",
                    "## Le 29 octobre, devant les juges",
                    "Édouard Philippe a été entendu toute la journée par deux juges d'instruction financiers. À l'issue, il est placé sous le statut de témoin assisté, que son avocat qualifie de « décision favorable ». L'avocat de la plaignante, lui, rappelle que l'enquête continue.",
                    "## Témoin assisté ou mis en examen ?",
                    "Le témoin assisté (articles 113-1 et suivants du code de procédure pénale) est entre le simple témoin et le mis en examen. Une personne visée nommément par une plainte avec constitution de partie civile peut être entendue sous ce statut, tout comme celle contre qui il existe des indices rendant vraisemblable sa participation aux faits. Elle a droit à un avocat et accès au dossier. La mise en examen, elle, suppose des « indices graves ou concordants » (article 80-1). Elle seule permet un contrôle judiciaire, une détention provisoire ou un renvoi devant le tribunal.",
                    "## Ce n'est pas un non-lieu",
                    "Le statut de témoin assisté n'est pas définitif : si de nouveaux éléments apparaissent, les juges peuvent mettre la personne en examen plus tard (article 113-8). Mais tant qu'il reste témoin assisté, Édouard Philippe ne peut pas être renvoyé devant un tribunal dans cette affaire. Et dans tous les cas, il reste présumé innocent.",
                    "Retiens la différence : le témoin assisté a les droits d'une partie, sans les contraintes du mis en examen. Une question qui tombe souvent en procédure pénale.",
                ],
                "source": ("Information judiciaire ouverte en mai 2026, audition du 29 octobre 2026 (Journal du Net)", "https://www.journaldunet.com/business/action-publique/1557387-edouard-philippe-a-ete-place-sous-le-statut-de-temoin-assiste/"),
            },
        ],
    },
    {
        "id": "2026-11-08", "numero": 3, "du": "2", "au": "8 novembre 2026", "lecture": 11,
        "chapo": "Trump perd le Congrès, un contrôleur des prisons passe malgré une majorité de « non », l'assaillant d'Arras sera jugé par une cour d'assises sans jurés. Les six actus juridiques de la semaine, expliquées.",
        "actus": [
            {
                "id": "midterms", "matiere": "Droit constitutionnel", "jour": "2026-11-03", "verdict": "Congrès perdu",
                "mot": "Midterms", "photo": "img/actu/2026-11-08-midterms.jpg",
                "legende": "Le Capitole, siège du Congrès des États-Unis, à Washington. Photo : Architect of the Capitol, domaine public, via Wikimedia Commons.",
                "titre": "Midterms : Donald Trump perd le Congrès",
                "chapo": "Le 3 novembre, les Américains ont renouvelé toute la Chambre des représentants et un tiers du Sénat. Les démocrates reprennent les deux chambres. Pour comprendre ce que cela change, il faut revenir au régime présidentiel, au programme de L1.",
                "citation": None,
                "corps": [
                    "## Des élections au milieu du mandat",
                    "Aux États-Unis, le président est élu pour quatre ans, mais le Congrès est renouvelé plus souvent. Les 435 membres de la Chambre des représentants sont élus pour deux ans, les 100 sénateurs pour six ans, par tiers tous les deux ans. Les élections de mi-mandat, les « midterms », tombent donc au milieu du mandat présidentiel. Elles servent souvent de vote sanction : le parti du président y perd fréquemment des sièges.",
                    "## Ce que disent les résultats",
                    "Selon les résultats provisoires, les démocrates obtiennent la majorité à la Chambre des représentants (il faut 218 sièges) et au Sénat, alors que les républicains contrôlaient les deux chambres depuis janvier 2025. Le dépouillement se poursuivait encore dans plusieurs circonscriptions, et les États certifient officiellement les résultats dans les semaines qui suivent. Les nouveaux élus prendront leurs fonctions le 3 janvier 2027. Donald Trump, lui, reste président jusqu'en janvier 2029.",
                    "## Pourquoi le président ne peut pas dissoudre",
                    "C'est la logique du régime présidentiel, que tu étudies en droit constitutionnel : une séparation stricte des pouvoirs. Le président ne peut pas dissoudre le Congrès, et le Congrès ne peut pas renverser le président par un vote de défiance. Chacun reste en place jusqu'au bout de son mandat, même en cas de désaccord. Sous la Ve République, c'est l'inverse : le président peut dissoudre l'Assemblée nationale (article 12 de la Constitution) et l'Assemblée peut renverser le gouvernement par une motion de censure (article 49). Aux États-Unis, il faut cohabiter.",
                    "## Ce que le nouveau Congrès pourra faire",
                    "Le Congrès vote les lois et le budget : sans accord avec lui, le président ne peut pas faire adopter ses réformes. Le président garde un droit de veto sur les lois votées, mais le Congrès peut le surmonter à la majorité des deux tiers dans chaque chambre. Le Sénat doit aussi approuver les nominations importantes, comme celles des ministres et des juges fédéraux. Enfin, la Chambre des représentants peut mettre en accusation le président (impeachment) ; le Sénat le juge ensuite et ne peut le destituer qu'à la majorité des deux tiers. Quand la présidence et le Congrès ne sont pas du même camp, on parle de « gouvernement divisé ».",
                    "Retiens l'idée : dans un régime présidentiel, les pouvoirs sont séparés, mais condamnés à s'entendre. Les midterms de 2026 en sont une illustration parfaite pour une copie sur les régimes politiques.",
                ],
                "source": ("Le Club des juristes, « États-Unis : résultats des midterms 2026 », 4 novembre 2026", "https://www.leclubdesjuristes.com/en-bref/etats-unis-resultats-des-midterms-2026-18242/"),
            },
            {
                "id": "cglpl", "matiere": "Droit constitutionnel", "jour": "2026-11-04", "verdict": "Pas de veto",
                "mot": "Article 13", "photo": "img/actu/2026-11-08-cglpl.jpg",
                "legende": "Le mur d'enceinte de la prison de la Santé, à Paris. Photo : Lionel Allorge, CC BY-SA 3.0, via Wikimedia Commons, recadrée.",
                "titre": "Contrôleur des prisons : une majorité de « non » ne suffit pas à bloquer une nomination",
                "chapo": "Proposé par Emmanuel Macron pour contrôler les prisons et les autres lieux d'enfermement, Pierre Coppey a recueilli plus de votes contre que pour devant les parlementaires. Sa nomination n'est pas bloquée pour autant. L'explication tient dans l'article 13 de la Constitution.",
                "citation": ("Le Président de la République ne peut procéder à une nomination lorsque l'addition des votes négatifs dans chaque commission représente au moins trois cinquièmes des suffrages exprimés au sein des deux commissions.", "Article 13, alinéa 5, de la Constitution"),
                "corps": [
                    "## Un poste pour surveiller l'enfermement",
                    "Le Contrôleur général des lieux de privation de liberté (CGLPL) a été créé par une loi du 30 octobre 2007. C'est une autorité administrative indépendante : il peut visiter à tout moment les prisons, les centres de rétention administrative, les locaux de garde à vue ou les hôpitaux psychiatriques, pour vérifier que les droits fondamentaux des personnes enfermées sont respectés. Le poste compte : au 1er octobre 2026, la France comptait 90 937 détenus, pour un peu plus de 63 000 places.",
                    "## Ce que dit l'article 13",
                    "Depuis la révision constitutionnelle de 2008, certaines nominations du président de la République sont soumises à l'avis public des commissions compétentes de l'Assemblée nationale et du Sénat. Le candidat est auditionné, puis les parlementaires votent. Mais le président n'est bloqué que si les votes négatifs atteignent au moins les trois cinquièmes des suffrages exprimés dans les deux commissions réunies. Une simple majorité contre ne suffit pas.",
                    "## 49 contre, 40 pour, et pas de veto",
                    "Le 4 novembre, Pierre Coppey a été auditionné par la commission des lois de l'Assemblée nationale, puis par celle du Sénat. Résultat : 49 votes contre, 40 pour et 5 bulletins blancs, qui ne comptent pas comme suffrages exprimés. Sur 89 suffrages exprimés, il fallait 54 votes contre pour bloquer la nomination. Il en a manqué cinq. Selon la formule de la commission des lois de l'Assemblée, « le Parlement ne s'est pas opposé à cette proposition de nomination ».",
                    "## Un profil qui fait débat",
                    "Ancien président de Vinci Autoroutes, Pierre Coppey préside aussi depuis plus de vingt ans l'association Aurore, qui accompagne des personnes en grande précarité. Plusieurs députés se sont inquiétés de possibles conflits d'intérêts liés à son passé dans les concessions autoroutières. Il a répondu qu'il n'avait jamais travaillé sur des chantiers de prisons et promis une totale liberté de parole. Il succède à Dominique Simonnot, qui avait multiplié les alertes sur l'état des prisons françaises.",
                    "Pour ta copie sur la Ve République : l'article 13 est souvent présenté comme un progrès du contrôle parlementaire depuis 2008. Cette nomination en montre aussi la limite, puisque le seuil des trois cinquièmes protège le choix du président.",
                ],
                "source": ("Assemblée nationale, commission des lois, audition et avis du 4 novembre 2026", "https://www.assemblee-nationale.fr/dyn/17/organes/commissions-permanentes/lois/actualites/audition-de-pierre-coppey-et-vote-pour-avis-sur-sa-nomination-en-tant-que-controleur-general-des-lieux-de-privation-de-liberte"),
            },
            {
                "id": "arras", "matiere": "Procédure pénale", "jour": "2026-11-04", "verdict": "Renvoyé aux assises",
                "mot": "Assises", "photo": "img/actu/2026-11-08-arras.jpg",
                "legende": "Le tribunal de Paris, aux Batignolles, où siège la cour d'assises spéciale. Photo : Coppertarzan, CC0, via Wikimedia Commons.",
                "titre": "Attentat d'Arras : l'assaillant sera jugé par une cour d'assises sans jurés",
                "chapo": "Le 13 octobre 2023, le professeur de français Dominique Bernard était tué devant le lycée Gambetta-Carnot d'Arras. Trois ans plus tard, les juges d'instruction ordonnent le procès de l'assaillant devant la cour d'assises spéciale. Son frère et son cousin bénéficient d'un non-lieu.",
                "citation": None,
                "corps": [
                    "## Une attaque préparée",
                    "Mohammed Mogouchkov, fiché pour radicalisation islamiste, avait publié avant l'attaque une vidéo d'allégeance au groupe État islamique. Dominique Bernard a été tué, trois autres personnes ont été blessées. Pour les trois juges d'instruction, l'attaque résulte d'« un dessein préalable », avec « une minutieuse préparation », notamment des repérages et l'achat de couteaux. C'est la préméditation qui distingue l'assassinat du meurtre (article 221-3 du code pénal).",
                    "## Qu'est-ce qu'une ordonnance de mise en accusation ?",
                    "En matière criminelle, l'instruction est obligatoire : des juges d'instruction enquêtent à charge et à décharge. À la fin, ils décident. S'ils estiment qu'il existe des charges suffisantes, ils renvoient la personne devant la juridiction de jugement : pour un crime, c'est l'ordonnance de mise en accusation devant la cour d'assises (article 181 du code de procédure pénale). Sinon, ils rendent une ordonnance de non-lieu.",
                    "## Une cour d'assises sans jurés",
                    "D'ordinaire, une cour d'assises associe des magistrats et des jurés tirés au sort parmi les citoyens. Mais en matière de terrorisme, les accusés majeurs sont jugés par une cour d'assises spécialement composée, formée uniquement de magistrats professionnels (articles 706-25 et 698-6 du code de procédure pénale). Ce choix remonte à 1986, pour protéger les jurés des pressions et des menaces. La même cour juge aussi le trafic de stupéfiants en bande organisée.",
                    "## Non-lieu pour le frère et le cousin",
                    "Le frère et le cousin de l'assaillant étaient eux aussi poursuivis. Les juges ont prononcé un non-lieu à leur égard : en l'état, ils ne seront pas jugés. Le parquet national antiterroriste a annoncé faire appel, et c'est la chambre de l'instruction de la cour d'appel de Paris qui tranchera. La date du procès n'est pas encore connue.",
                    "À retenir : instruction obligatoire en matière criminelle, ordonnance de mise en accusation, composition spéciale de la cour d'assises en matière de terrorisme. Trois notions qui reviennent souvent en procédure pénale.",
                ],
                "source": ("Le Club des juristes, « Assassinat du professeur Dominique Bernard : renvoi de l'accusé en cour d'assises spéciale », 5 novembre 2026", "https://www.leclubdesjuristes.com/en-bref/assassinat-du-professeur-dominique-bernard-renvoi-de-laccuse-en-cour-dassises-speciale-18272/"),
            },
            {
                "id": "manifestation", "matiere": "Libertés publiques", "jour": "2026-11-04", "verdict": "Requête rejetée",
                "mot": "Manif", "photo": "img/actu/2026-11-08-manifestation.jpg",
                "legende": "La place de la République, à Paris, point de départ imposé au cortège. Photo : Pierre-Selim Huard, CC BY 4.0, via Wikimedia Commons, recadrée.",
                "titre": "Manif du 5 novembre : le juge valide le parcours imposé par la préfecture",
                "chapo": "L'intersyndicale voulait défiler de la Bastille à la Concorde. La préfecture de police de Paris a imposé un autre trajet, de la République à la Nation. Saisi par les syndicats, le tribunal administratif de Paris lui donne raison.",
                "citation": None,
                "corps": [
                    "## Un trajet imposé",
                    "Le jeudi 5 novembre, l'intersyndicale appelait à une journée de grève et de manifestations, avec des organisations étudiantes et lycéennes. À Paris, le cortège devait aller de la place de la Bastille à la place de la Concorde. La préfecture de police a pris un arrêté imposant un autre parcours, entre la place de la République et la place de la Nation, en invoquant un contexte social « extrêmement tendu », marqué notamment par des violences urbaines dans la capitale.",
                    "## Ce que vérifie le juge",
                    "La liberté de manifester est une liberté fondamentale. L'autorité de police ne peut la restreindre que si c'est nécessaire pour prévenir des troubles à l'ordre public, et la mesure doit être adaptée et proportionnée à ce risque. L'interdiction pure et simple n'est possible qu'en dernier recours. Entre les deux, le préfet peut modifier le trajet : c'est une mesure moins lourde, mais elle reste contrôlée par le juge.",
                    "## La décision du 4 novembre",
                    "Les syndicats demandaient au tribunal d'écarter l'arrêté. Le juge rejette leur demande : pour lui, l'alternative proposée par la préfecture « n'est ni inadaptée ni disproportionnée », et l'arrêté ne porte pas d'atteinte grave et manifestement illégale aux libertés invoquées. Cette formule est celle du référé-liberté, la procédure d'urgence qui permet au juge administratif de statuer en 48 heures (article L. 521-2 du code de justice administrative).",
                    "## Une série de décisions",
                    "Ce n'est pas la première fois que le parcours des cortèges parisiens finit devant le juge. Pour la manifestation du 31 octobre, le Conseil d'État avait annulé dans la nuit une ordonnance du tribunal administratif et maintenu l'interdiction du trajet Bastille-Nation. Le message des juges reste le même : ils contrôlent au cas par cas la proportionnalité de chaque mesure, sans interdire par principe ni tout autoriser.",
                    "Pour une copie de libertés fondamentales, c'est l'exemple type du contrôle de proportionnalité des mesures de police administrative, dans la lignée de l'arrêt Benjamin du Conseil d'État de 1933.",
                ],
                "source": ("Le Club des juristes, « Le tribunal administratif de Paris valide le parcours de la manifestation proposé par la préfecture de police de Paris », 5 novembre 2026", "https://www.leclubdesjuristes.com/en-bref/greve-le-tribunal-administratif-valide-le-parcours-de-la-manifestation-propose-par-la-prefecture-de-police-de-paris-18278/"),
            },
            {
                "id": "arcom", "matiere": "Droit de la presse", "jour": "2026-11-03", "verdict": "Signalé au parquet",
                "mot": "Arcom", "photo": "img/actu/2026-11-08-arcom.jpg",
                "legende": "Le pont Mirabeau et les tours du Front de Seine, où l'Arcom a son siège, à Paris. Photo : Guilhem Vellut, CC BY 2.0, via Wikimedia Commons, recadrée.",
                "titre": "Propos d'Éric Zemmour : l'Arcom saisit la justice",
                "chapo": "Le régulateur de l'audiovisuel a signalé au procureur de la République des propos tenus par Éric Zemmour sur plusieurs chaînes, au lendemain des violences du 17 octobre. Une démarche rare, qui aide à distinguer le rôle de l'Arcom de celui du juge.",
                "citation": None,
                "corps": [
                    "## Des propos tenus le 18 octobre",
                    "Au lendemain des violences du 17 octobre à Paris, Éric Zemmour, possible candidat à l'élection présidentielle de 2027, intervient sur LCI puis sur BFMTV. Il parle notamment de « hordes de barbares maghrébins et africains qui rentrent dans les villes » et appelle à la « remigration » des pilleurs. Des propos ont aussi été relevés sur CNews.",
                    "## Ce que peut faire l'Arcom",
                    "L'Arcom, l'Autorité de régulation de la communication audiovisuelle et numérique, est une autorité publique indépendante. Elle contrôle les chaînes : elle peut les mettre en demeure et les sanctionner si elles manquent à leurs obligations, comme la maîtrise de leur antenne. Mais elle ne juge pas les personnes. Quand des propos lui semblent constituer un délit, elle les signale au procureur de la République, comme toute autorité publique doit le faire (article 40 du code de procédure pénale). Son président, Martin Ajdari, a expliqué que ses services l'avaient fait pour des propos tenus sur plusieurs chaînes.",
                    "## Le délit de provocation à la discrimination",
                    "La liberté d'expression est protégée par l'article 11 de la Déclaration de 1789, mais la loi peut en sanctionner les abus. L'article 24 de la loi du 29 juillet 1881 sur la liberté de la presse punit d'un an d'emprisonnement et de 45 000 euros d'amende la provocation à la discrimination, à la haine ou à la violence envers un groupe de personnes à raison de leur origine ou de leur appartenance à une ethnie, une nation, une race ou une religion. La loi de 1881 vaut pour tous les moyens de communication, télévision comprise.",
                    "## Et maintenant ?",
                    "Le signalement ne vaut pas condamnation. C'est le procureur qui décidera d'ouvrir une enquête, de poursuivre ou de classer sans suite : c'est le principe de l'opportunité des poursuites (article 40-1 du code de procédure pénale). En cas de procès, ce sera au tribunal correctionnel de dire si les propos dépassent les limites de la liberté d'expression. D'ici là, Éric Zemmour est présumé innocent.",
                    "Retiens la distinction : l'Arcom régule les chaînes, le juge pénal juge les personnes. Un bon exemple pour un cours de libertés fondamentales sur les limites de la liberté d'expression.",
                ],
                "source": ("Le Club des juristes, « L'Arcom saisit la justice à la suite de propos tenus par Éric Zemmour », 3 novembre 2026", "https://www.leclubdesjuristes.com/en-bref/larcom-saisit-la-justice-a-la-suite-aux-propos-deric-zemmour-18226/"),
            },
            {
                "id": "cij", "matiere": "Droit international", "jour": "2026-11-03", "verdict": "Élu",
                "mot": "CIJ", "photo": "img/actu/2026-11-08-cij.jpg",
                "legende": "Le Palais de la Paix, siège de la Cour internationale de justice, à La Haye. Photo : CIRISORG, CC BY-SA 4.0, via Wikimedia Commons, recadrée.",
                "titre": "Un Français élu juge à la Cour internationale de justice",
                "chapo": "Le diplomate François Alabrune a été élu le 3 novembre juge à la Cour internationale de justice, à La Haye, pour neuf ans. L'occasion de revoir le fonctionnement de la juridiction qui tranche les différends entre États.",
                "citation": ("La Cour internationale de Justice constitue l'organe judiciaire principal des Nations Unies.", "Article 92 de la Charte des Nations unies"),
                "corps": [
                    "## Une élection devant deux organes",
                    "Les quinze juges de la Cour internationale de justice (CIJ) sont élus pour neuf ans, et la Cour est renouvelée par tiers tous les trois ans. Pour être élu, un candidat doit obtenir la majorité absolue à la fois à l'Assemblée générale et au Conseil de sécurité des Nations unies, qui votent séparément. Le 3 novembre, cinq juges ont été élus pour un mandat qui commencera le 6 février 2027 : François Alabrune et quatre juges venus du Royaume-Uni, de Singapour, de Jordanie et du Kenya.",
                    "## Qui peut être juge ?",
                    "François Alabrune est un diplomate et juriste français, actuellement ambassadeur de France aux Pays-Bas. Le Statut de la Cour exige des personnes « jouissant de la plus haute considération morale », qui peuvent exercer les plus hautes fonctions judiciaires dans leur pays ou qui sont reconnues en droit international (article 2). Une fois élus, les juges ne représentent pas leur État : ils siègent en toute indépendance.",
                    "## Que fait la Cour ?",
                    "Installée au Palais de la Paix, à La Haye, la CIJ a deux missions. Elle tranche les différends juridiques entre États, mais seulement si ceux-ci ont accepté sa compétence. Elle rend aussi des avis consultatifs à la demande des organes de l'ONU, comme celui de juillet 2025 sur les obligations des États face au changement climatique.",
                    "## CIJ ou CPI ?",
                    "Attention à la confusion classique. La CIJ juge des États, jamais des individus. La Cour pénale internationale, elle aussi installée à La Haye, juge des personnes pour les crimes les plus graves : génocide, crimes contre l'humanité, crimes de guerre et crime d'agression. Elle a été créée par un traité distinct, le Statut de Rome de 1998, et ne fait pas partie de l'ONU.",
                    "Pour une copie de droit international public, retiens trois chiffres : 15 juges, 9 ans de mandat, un renouvellement par tiers tous les 3 ans. Et une règle : la Cour ne juge un État que s'il y a consenti.",
                ],
                "source": ("Le Club des juristes, « Cour internationale de Justice : élection de M. François Alabrune », 5 novembre 2026", "https://www.leclubdesjuristes.com/en-bref/cour-internationale-de-justice-election-de-m-francois-alabrune-18270/"),
            },
        ],
    },
    {
        "id": "2026-12-06", "numero": 5, "du": "30 novembre", "au": "6 décembre 2026", "lecture": 10,
        "chapo": "Les députés ouvrent le chantier de la réparation de l'esclavage, les victimes des essais nucléaires obtiennent une présomption contre l'avis du gouvernement, et le test des embryons passe à l'Assemblée. Les six actus juridiques de la semaine, expliquées.",
        "actus": [
            {
                "id": "esclavage", "matiere": "Histoire du droit", "jour": "2026-12-03", "verdict": "Adopté en 1re lecture",
                "mot": "Réparation", "photo": None, "legende": "",
                "titre": "Esclavage : les députés lancent le chantier de la réparation",
                "chapo": "Vingt-cinq ans après la loi Taubira, l'Assemblée nationale vote un texte qui ne fixe aucune somme, mais crée deux comités : l'un pour évaluer le préjudice de l'esclavage, l'autre pour la rançon imposée à Haïti en 1825.",
                "citation": None,
                "corps": [
                    "## Ce que disait déjà la loi Taubira",
                    "La loi du 21 mai 2001 reconnaît la traite négrière et l'esclavage comme des crimes contre l'humanité. Sa version initiale prévoyait déjà un comité chargé d'examiner une réparation, mais cette partie avait été retirée avant le vote. La reconnaissance était restée symbolique.",
                    "## Deux comités, pas un chèque",
                    "La proposition de loi du député Steevy Gustave (groupe Écologiste et Social) crée un comité de personnalités qualifiées, chercheurs, associations et représentants des outre-mer, chargé de déterminer le préjudice lié à la participation de la France à ces crimes et d'examiner les conditions d'une réparation, dans un délai de 18 mois. Un second comité, franco-haïtien, doit évaluer les sommes dues au titre de la rançon de 150 millions de francs-or imposée à Haïti en 1825 en échange de la reconnaissance de son indépendance.",
                    "## Un vote sans opposition",
                    "Le texte est adopté le 3 décembre par 134 voix pour, aucune contre et 49 abstentions, celles notamment du RN, de la Droite républicaine et de l'UDR. Les objections portent sur la question de savoir qui paierait, alors que les victimes directes ont disparu, et sur la prescription, les faits ayant pris fin en 1848.",
                    "## Une objection juridique à connaître",
                    "C'est le cœur du débat pour un juriste : la réparation suppose en principe un préjudice personnel, une victime et un responsable identifiés. Or les crimes contre l'humanité sont imprescriptibles en droit pénal, mais la question d'un préjudice transmis aux descendants reste ouverte. Le texte doit encore passer au Sénat.",
                ],
                "source": ("Proposition de loi visant à la réparation des préjudices résultant de la traite et de l'esclavage, adoptée le 3 décembre 2026", "https://www.legiwatch.fr/loi/reparation-prejudices-resultant-traite-esclavage/"),
            },
            {
                "id": "essais-nucleaires", "matiere": "Responsabilité civile", "jour": "2026-12-01", "verdict": "Adoption définitive",
                "mot": "Nucléaire", "photo": None, "legende": "",
                "titre": "Essais nucléaires : les victimes indemnisées par une présomption",
                "chapo": "Pour être indemnisé, il fallait prouver une exposition d'au moins un millisievert. Ce seuil disparaît au profit d'une présomption que l'État ne pourra plus renverser. Le gouvernement s'y opposait, il a perdu.",
                "citation": None,
                "corps": [
                    "## Un régime né en 2010",
                    "Entre 1966 et 1996, la France a mené 193 essais nucléaires en Polynésie française. La loi Morin du 5 janvier 2010 a créé un régime d'indemnisation des personnes atteintes de certains cancers. Mais en pratique, l'administration exigeait de prouver une exposition minimale, ce qui rejetait une grande partie des demandes.",
                    "## Une présomption irréfragable",
                    "La proposition de loi du député Didier Le Gac remplace ce critère par une présomption irréfragable : si les conditions de lieu, de période et de maladie sont réunies, le lien avec les essais est tenu pour établi, et l'État ne peut plus apporter la preuve contraire. C'est toute la différence avec une présomption simple, qui peut être renversée.",
                    "## Le gouvernement mis en échec",
                    "À la demande du Premier ministre, six amendements voulaient limiter la présomption, l'indemnisation des ayants droit et le périmètre géographique. Ils ont tous été rejetés, à une trentaine de voix près. Le texte est adopté définitivement le 1er décembre en deuxième lecture, par 203 voix pour et aucune contre. Son coût est estimé à 2,3 milliards d'euros sur 15 à 20 ans.",
                    "Pour ta copie, c'est un exemple parfait de présomption légale utilisée pour alléger la charge de la preuve d'une victime, comme le droit le fait aussi pour les accidents du travail.",
                ],
                "source": ("Les Nouvelles Calédoniennes, adoption définitive du 1er décembre 2026", "https://www.lnc.nc/article/essais-nucleaires-en-polynesie-le-gouvernement-mis-en-echec-l-amelioration-des-indemnisations-des-victimes-definitivement-adoptee"),
            },
            {
                "id": "dpi-a", "matiere": "Bioéthique", "jour": "2026-12-02", "verdict": "Adopté en 1re lecture",
                "mot": "DPI-A", "photo": None, "legende": "",
                "titre": "PMA : les députés autorisent le test des embryons",
                "chapo": "Refusé par la loi de bioéthique de 2021, le diagnostic préimplantatoire des aneuploïdies est voté par l'Assemblée sous conditions. Il permet de compter les chromosomes d'un embryon avant de l'implanter.",
                "citation": None,
                "corps": [
                    "## Ce que permet le DPI-A",
                    "Pendant une fécondation in vitro, on prélève quelques cellules de l'embryon pour vérifier qu'il a le bon nombre de chromosomes. Un embryon qui en a trop ou pas assez a très peu de chances d'aboutir à une naissance. Le test vise à éviter des transferts voués à l'échec et des fausses couches.",
                    "## Ce que disait le droit",
                    "Aujourd'hui, le diagnostic préimplantatoire n'est autorisé que pour rechercher une maladie génétique grave déjà connue dans la famille. L'Assemblée avait refusé le DPI-A en 2020, et la loi de bioéthique du 2 août 2021 ne l'a pas retenu.",
                    "## Des conditions strictes",
                    "La proposition de Constance de Pélichy (LIOT), adoptée le 2 décembre par 121 voix contre 26, l'ouvre dans trois cas : un âge de la femme fixé par décret, au moins 35 ans ; des échecs d'implantation ou fausses couches répétés ; des anomalies qui augmentent le risque. Le test ne pourra servir qu'à compter les chromosomes, jamais à choisir le sexe ou un autre caractère.",
                    "Le lien avec ton cours de droit des personnes : l'article 16-4 du code civil interdit toute pratique eugénique tendant à l'organisation de la sélection des personnes. Toute la question est de savoir où passe la frontière. Le texte part maintenant au Sénat.",
                ],
                "source": ("Assemblée nationale, scrutin n° 10285 du 2 décembre 2026", "https://nosparlementaires.fr/actualites/dpi-a-test-embryons-pma-assemblee-amendements-droite"),
            },
            {
                "id": "parent-detention", "matiere": "Procédure pénale", "jour": "2026-12-04", "verdict": "Censuré",
                "mot": "Égalité", "photo": None, "legende": "",
                "titre": "Parent en détention : l'enfant doit être protégé dans tous les cas",
                "chapo": "Avant de placer en détention provisoire un parent qui vit avec un enfant de moins de 16 ans, la loi impose une enquête sociale. Mais pas pour tous les parents. Le Conseil constitutionnel supprime cette différence.",
                "citation": None,
                "corps": [
                    "## Ce que prévoit l'article 145-5",
                    "L'article 145-5 du code de procédure pénale impose une enquête sociale avant la détention provisoire d'une personne qui exerce l'autorité parentale sur un enfant de moins de 16 ans résidant chez elle, pour s'assurer que l'enfant sera pris en charge. Mais le texte visait seulement le parent qui exerce cette autorité « à titre exclusif », et distinguait selon qu'il s'agit d'un crime ou d'un délit.",
                    "## Deux parents détenus, aucune enquête",
                    "Dans l'affaire, la mère et le père, qui exerçaient ensemble l'autorité parentale, ont été placés en détention dans la même procédure. Comme aucun des deux n'avait l'autorité parentale seul, aucune enquête sociale n'a été faite. La mère a posé une QPC.",
                    "## Une rupture d'égalité",
                    "Le Conseil constitutionnel rappelle que le but de la loi est de protéger l'enfant quand le parent chez qui il vit est incarcéré. Or ni la façon dont l'autorité parentale est exercée, ni la gravité de l'infraction n'ont de rapport avec ce but. Les mots « à titre exclusif » et « en cas de crime » sont censurés, avec effet immédiat.",
                    "Retiens le raisonnement, il revient sans cesse en QPC : une différence de traitement n'est admise que si elle est en rapport direct avec l'objet de la loi.",
                ],
                "source": ("Cons. const., déc. n° 2026-1235 QPC du 4 décembre 2026", "https://www.conseil-constitutionnel.fr/decision/2026/20261235QPC.htm"),
            },
            {
                "id": "cedh-urssaf", "matiere": "Droits de l'homme", "jour": "2026-12-03", "verdict": "France condamnée",
                "mot": "Article 6", "photo": None, "legende": "",
                "titre": "La CEDH condamne la France pour formalisme excessif",
                "chapo": "Une entreprise avait été privée de la possibilité de prouver sa bonne foi devant le juge, parce qu'elle n'avait pas montré ses justificatifs pendant un contrôle URSSAF. Pour la Cour européenne, c'est trop rigide.",
                "citation": None,
                "corps": [
                    "## Un redressement de 1,3 million",
                    "Après un contrôle sur les années 2008 à 2010, l'URSSAF redresse un employeur, surtout pour des indemnités kilométriques. L'employeur paie, mais conteste, et met trois ans à réunir les justificatifs. Le tribunal puis la cour d'appel les examinent et annulent l'essentiel du redressement.",
                    "## La Cour de cassation ferme la porte",
                    "En 2019, la Cour de cassation casse : faute d'avoir produit les justificatifs pendant le contrôle, l'employeur ne pouvait plus contester ce point devant le juge. La cour de renvoi suit, et l'employeur doit rembourser.",
                    "## Une règle légitime, appliquée trop durement",
                    "La CEDH ne condamne pas la règle elle-même, qui lutte contre la fraude. Elle condamne son application : écarter toutes les pièces, alors qu'elles étaient décisives, que l'URSSAF avait été prévenue et que la jurisprudence avait changé après le contrôle, impose une exigence de preuve d'une rigueur excessive. Violation de l'article 6 § 1, le droit à un procès équitable.",
                    "C'est la notion de formalisme excessif : une règle de procédure ne doit pas empêcher, en pratique, d'accéder au juge.",
                ],
                "source": ("CEDH, 5e section, 3 décembre 2026, req. n° 23645/23", "https://kohenavocats.com/redressement-urssaf-justificatifs-ecartes-controle-arret-cedh-3-decembre-2026/"),
            },
            {
                "id": "animal-saisi", "matiere": "Droit constitutionnel", "jour": "2026-12-04", "verdict": "Conforme",
                "mot": "Animal", "photo": None, "legende": "",
                "titre": "Animal saisi : c'est au propriétaire de payer sa garde",
                "chapo": "Une éleveuse condamnée pour mauvais traitements contestait les frais de garde de ses chevaux saisis. Le Conseil constitutionnel valide la règle qui les met à sa charge.",
                "citation": None,
                "corps": [
                    "## La règle contestée",
                    "Quand un animal est saisi lors d'une procédure pénale, il est placé dans un lieu de dépôt, une fondation ou une association. L'article 99-1 du code de procédure pénale prévoit que les frais de garde sont à la charge du propriétaire.",
                    "## Le grief",
                    "La gérante d'un élevage de chevaux, condamnée et privée de ses animaux, soutenait que le juge ne pouvait ni contrôler le montant de ces frais, ni tenir compte de sa situation financière, en violation du droit de propriété et du droit au recours.",
                    "## Deux griefs inopérants",
                    "Le Conseil répond que la règle ne prive personne de sa propriété : elle en tire seulement les conséquences financières. Et ces frais ne sont pas des frais de justice : le propriétaire peut toujours saisir le juge, qui peut l'en exonérer selon sa situation. La disposition est déclarée conforme.",
                    "Un grief inopérant, c'est un argument qui ne peut pas jouer contre la loi attaquée parce que le droit invoqué n'est pas en cause. À ne pas confondre avec un grief infondé.",
                ],
                "source": ("Cons. const., déc. n° 2026-1237 QPC du 4 décembre 2026", "https://www.conseil-constitutionnel.fr/actualites/la-decision-en-bref-decision-n-2026-1237-qpc-du-4-decembre-2026"),
            },
        ],
    },
]

PAGES_NAV = [("./", "Accueil"), ("cours.html", "Les cours"), ("methodologie.html", "Méthodologie"), ("actu.html", "L'actu"), ("contact.html", "Contact")]


def page(fichier, titre, description, contenu, nav_actif=None, cachee=False):
    pages_nav = PAGES_NAV[:-1] + [("fiches.html", "Fiches gratuites")] + PAGES_NAV[-1:] if KIT_FORM_ID else PAGES_NAV
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if label == nav_actif else ""}>{label}</a>'
        for href, label in pages_nav
    )
    robots = '<meta name="robots" content="noindex, nofollow">\n' if cachee else ""
    canon = DOMAINE + "/" + ("" if fichier == "index.html" else fichier)
    stats = (
        f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{CLOUDFLARE_TOKEN}"}}\'></script>'
        if CLOUDFLARE_TOKEN else ""
    )
    titre_complet = titre if fichier == "index.html" else f"{titre} · Droit au Tableau"
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(titre_complet)}</title>
<meta name="description" content="{escape(description)}">
{robots}<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#1F3B33">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Droit au Tableau">
<meta property="og:title" content="{escape(titre_complet)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAINE}/img/partage.jpg">
<meta property="og:locale" content="fr_FR">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/poppins-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="./"><img class="brand-mark" src="img/balance.png" alt="" width="32" height="32">Droit au Tableau</a>
    <nav class="nav" aria-label="Menu principal">{nav}</nav>
  </div>
</header>
<main>
{contenu}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>© 2026 Droit au Tableau</p>
    <nav aria-label="Informations">
      <a href="mentions-legales.html">Mentions légales</a>
      <a href="confidentialite.html">Confidentialité</a>
      <a href="contact.html">Contact</a>
    </nav>
  </div>
</footer>
{stats}
</body>
</html>
"""
    (SORTIE / fichier).write_text(html, encoding="utf-8")


def badges(c):
    nom, _ = MATIERES[c["matiere"]]
    return f'<span class="badge {c["niveau"].lower()}">{c["niveau"]}</span><span class="badge matiere {c["matiere"]}">{nom}</span>'


def duree(c):
    return f'<span class="duration" aria-label="Durée {c["duree"]}">{c["duree"]}</span>'


def date_pub(c):
    return f'<time class="pub" datetime="{c["publie"]}">{c["date"]}</time>'


# Remplace la date par « il y a 3 heures » ou « hier », calculé chez le visiteur (rien à mettre à jour à la main)
SCRIPT_DATES = """<script>
(function () {
  var maintenant = new Date();
  function jour(d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime(); }
  document.querySelectorAll("time.pub").forEach(function (t) {
    var d = new Date(t.getAttribute("datetime"));
    if (isNaN(d) || d > maintenant) return;
    var ecart = Math.round((jour(maintenant) - jour(d)) / 86400000);
    if (ecart === 0) {
      var min = Math.floor((maintenant - d) / 60000), h = Math.floor(min / 60);
      t.textContent = h >= 1 ? "il y a " + h + (h > 1 ? " heures" : " heure") : min >= 1 ? "il y a " + min + " min" : "à l'instant";
    } else if (ecart === 1) {
      t.textContent = "hier";
    }
  });
})();
</script>"""


def annonce():
    """Deuxième ligne du bouton « S'abonner sur YouTube », masquée chez le visiteur après la date de fin."""
    if not ANNONCE:
        return ""
    a = ANNONCE
    return f"""<span class="annonce" data-fin="{a['fin']}"><span class="annonce-tag">{escape(a['etiquette'])}</span>{escape(a['texte'])}</span>
<script>
(function () {{
  var a = document.currentScript.previousElementSibling;
  if (new Date() >= new Date(a.dataset.fin)) {{ a.parentNode.classList.remove("avec-annonce"); a.remove(); }}
}})();
</script>"""


def rythme():
    """Phrase sous « Les cours » : l'annonce tant qu'elle court, puis le rythme habituel (bascule chez le visiteur)."""
    if not ANNONCE:
        return f'<p class="lead">{escape(RYTHME)}</p>'
    a = ANNONCE
    return f"""<p class="lead annonce-cours" data-fin="{a['fin']}" data-apres="{escape(RYTHME)}"><span class="annonce-tag">{escape(a['etiquette'])}</span>{escape(a['texte_cours'])}</p>
<script>
(function () {{
  var p = document.currentScript.previousElementSibling;
  if (new Date() >= new Date(p.dataset.fin)) {{ p.textContent = p.dataset.apres; p.classList.remove("annonce-cours"); }}
}})();
</script>"""


def carte(c, nouveau=False):
    pastille = '<span class="new-tag">Nouveau</span>' if nouveau else ""
    return f"""<article class="card">
  <a class="thumb" href="{c['url']}" target="_blank" rel="noopener"><img src="{c['image']}" alt="{escape(c['titre'])}" width="640" height="360" loading="lazy">{duree(c)}</a>
  <div class="meta">{badges(c)}{pastille}</div>
  <div class="when">{date_pub(c)}</div>
</article>"""


def liens_reseaux():
    return f"""<div class="links">
  <a class="link-btn primary{' avec-annonce' if ANNONCE else ''}" href="{YOUTUBE}" target="_blank" rel="noopener">{ICONES['youtube']}<span>S'abonner sur YouTube</span>{annonce()}</a>
  <a class="link-btn" href="fiches.html">{ICONES['fiche']}Mes fiches gratuites</a>
  <a class="link-btn" href="{TIKTOK}" target="_blank" rel="noopener">{ICONES['tiktok']}Suivre sur TikTok</a>
  <a class="link-btn" href="{INSTAGRAM}" target="_blank" rel="noopener">{ICONES['instagram']}Suivre sur Instagram</a>
  <a class="link-btn" href="cours.html">{ICONES['livre']}Tous les cours</a>
  <a class="link-btn" href="methodologie.html">{ICONES['stylo']}Méthodologie</a>
  <a class="link-btn" href="actu-{ACTUS[-1]['id']}.html">{ICONES['journal']}L'actu juridique de la semaine</a>
</div>"""


def accueil():
    cartes = "\n".join(carte(c, nouveau=(i == 0)) for i, c in enumerate(reversed(COURS)))
    contenu = f"""<section class="hero">
  <div class="wrap">
    <img class="avatar" src="img/logo.png" alt="Logo Droit au Tableau : une balance de la justice" width="160" height="160">
    <h1>Droit au Tableau</h1>
    <p class="lead">Tes cours de droit, expliqués au tableau. De la L1 au master.</p>
    {liens_reseaux()}
  </div>
</section>
<section class="section">
  <div class="wrap home-courses">
    <div class="section-head carousel-head">
      <h2>Derniers cours <span class="count">{len(COURS)} vidéos</span></h2>
      <div class="carousel-nav" hidden>
        <button type="button" data-dir="-1" aria-label="Vidéo précédente">‹</button>
        <button type="button" data-dir="1" aria-label="Vidéo suivante">›</button>
      </div>
    </div>
    <div class="carousel-frame">
      <div class="carousel" tabindex="0" aria-label="Derniers cours, du plus récent au plus ancien">{cartes}</div>
    </div>
    <div class="carousel-dots" hidden></div>
    <p class="more"><a class="more-btn" href="cours.html">{ICONES['livre']}Voir tous les cours<span class="arrow" aria-hidden="true">→</span></a></p>
  </div>
</section>
<script>
(function () {{
  var piste = document.querySelector(".carousel"), cadre = document.querySelector(".carousel-frame"),
      nav = document.querySelector(".carousel-nav"), points = document.querySelector(".carousel-dots");
  if (!piste || !nav) return;
  var cartes = Array.prototype.slice.call(piste.querySelectorAll(".card"));
  function pas() {{ return cartes.length > 1 ? cartes[1].offsetLeft - cartes[0].offsetLeft : piste.clientWidth; }}
  nav.hidden = false;
  nav.querySelectorAll("button").forEach(function (b) {{
    b.addEventListener("click", function () {{ piste.scrollBy({{ left: pas() * Number(b.dataset.dir), behavior: "smooth" }}); }});
  }});
  cartes.forEach(function (c, i) {{
    var d = document.createElement("button");
    d.type = "button";
    d.setAttribute("aria-label", "Vidéo " + (i + 1) + " sur " + cartes.length);
    d.addEventListener("click", function () {{ piste.scrollTo({{ left: c.offsetLeft - cartes[0].offsetLeft, behavior: "smooth" }}); }});
    points.appendChild(d);
  }});
  points.hidden = false;
  function maj() {{
    var max = piste.scrollWidth - piste.clientWidth - 2;
    var debut = piste.scrollLeft <= 2, fin = piste.scrollLeft >= max;
    nav.children[0].disabled = debut;
    nav.children[1].disabled = fin;
    cadre.classList.toggle("has-prev", !debut);
    cadre.classList.toggle("has-next", !fin);
    var actif = fin ? cartes.length - 1 : Math.round(piste.scrollLeft / pas());
    Array.prototype.forEach.call(points.children, function (d, i) {{ d.setAttribute("aria-current", i === actif ? "true" : "false"); }});
  }}
  piste.addEventListener("scroll", maj, {{ passive: true }});
  window.addEventListener("resize", maj);
  maj();
}})();
</script>""" + SCRIPT_DATES
    page("index.html", "Droit au Tableau · Cours de droit en vidéo, de la L1 au master",
         "Tes cours de droit expliqués au tableau, de la L1 au master : vidéos complètes par chapitre, résumés, auteurs et arrêts à citer, méthodologie.",
         contenu, "Accueil")


def cours():
    blocs = []
    for cle, (nom, couleur) in MATIERES.items():
        items = [c for c in COURS if c["matiere"] == cle]
        fiches = []
        for c in items:
            notions = "".join(f"<li>{escape(n)}</li>" for n in c["notions"])
            chap = "".join(f"<li><time>{t}</time> {escape(n)}</li>" for t, n in c["chapitres"])
            fiches.append(f"""<article class="course" id="{c['id']}">
  <a class="course-thumb" href="{c['url']}" target="_blank" rel="noopener"><img src="{c['image']}" alt="Miniature : {escape(c['titre'])}" width="640" height="360" loading="lazy">{duree(c)}</a>
  <div class="course-body">
    <div class="meta">{badges(c)}{date_pub(c)}</div>
    <h3>{escape(c['titre'])}</h3>
    <p>{escape(c['resume'])}</p>
    <details class="chapters"><summary>Ce qu'il faut retenir</summary><ul>{notions}</ul></details>
    <details class="chapters"><summary>Les chapitres</summary><ol>{chap}</ol></details>
    <p><a href="{c['url']}" target="_blank" rel="noopener">Regarder le cours sur YouTube</a>{f' · <a href="fiches.html?f={c["id"]}">La fiche gratuite</a>' if KIT_FORM_ID and c["id"] in FICHES_PAR_ID else ""}</p>
  </div>
</article>""")
        if fiches:
            blocs.append(f"""<h2 class="subject-title" style="--dot:{couleur}">{nom}</h2>
{''.join(fiches)}""")
    contenu = f"""<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h1>Les cours</h1>
      {rythme()}
    </div>
    {''.join(blocs)}
  </div>
</section>""" + SCRIPT_DATES
    page("cours.html", "Les cours", "Tous les cours de droit de Droit au Tableau classés par matière et niveau, avec un résumé de ce qu'il faut retenir pour le partiel.", contenu, "Les cours")


def methodologie():
    items = []
    for m in METHODES:
        pts = "".join(f"<li>{escape(p)}</li>" for p in m["points"])
        reseau = "YouTube" if "youtu" in m.get("url", "") else "TikTok"
        etat = f'<a href="{m.get("url", TIKTOK)}" target="_blank" rel="noopener">Voir la vidéo sur {reseau}</a>' if m["dispo"] else ""
        if KIT_FORM_ID and m.get("fiche") in FICHES_PAR_ID:
            etat += f' · <a href="fiches.html?f={m["fiche"]}">La fiche gratuite</a>'
        badge_dispo = "" if m["dispo"] else '<span class="badge soon">Bientôt</span>'
        items.append(f"""<article class="method" id="{m['id']}">
  <div class="meta"><span class="badge {m['niveau'].lower()}">{m['niveau']}</span><span class="badge methodo">Méthodologie</span>{badge_dispo}</div>
  <h3>{escape(m['titre'])}</h3>
  <p>{escape(m['resume'])}</p>
  {f'<p>{etat}</p>' if etat else ''}
</article>""")
    contenu = f"""<section class="section">
  <div class="wrap narrow">
    <div class="section-head">
      <h1>Méthodologie</h1>
      <p class="lead">Chaque méthode, montrée sur un vrai exemple.</p>
    </div>
    {''.join(items)}
  </div>
</section>"""
    page("methodologie.html", "Méthodologie", "Les méthodes de la fiche d'arrêt, du commentaire d'arrêt, de la dissertation, de son introduction et de sa problématique, du cas pratique et de l'utilisation du code civil en examen, montrées sur de vrais exemples.", contenu, "Méthodologie")


def insec(t):
    """Échappe le texte et met des espaces insécables là où le français l'exige (avant : ; ? ! et dans « »)."""
    t = escape(t)
    for a, b in ((" :", "\u00a0:"), (" ;", "\u202f;"), (" ?", "\u202f?"), (" !", "\u202f!"), ("« ", "«\u00a0"), (" »", "\u00a0»"), ("n° ", "n°\u00a0")):
        t = t.replace(a, b)
    return t


MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def date_fr(iso):
    a, m, j = (int(x) for x in iso.split("-"))
    return f"{j} {MOIS[m - 1]}"


def visuel(a, classe):
    """La photo de l'actu, ou à défaut un aplat de la couleur de la matière avec le mot-clé."""
    tampon = f'<span class="stamp">{insec(a["verdict"])}</span>'
    if a["photo"]:
        contenir = f' contain" style="--c:{COULEURS_ACTU[a["matiere"]]}' if a.get("fit") == "contain" else ""
        return f'<div class="{classe}{contenir}"><img src="{a["photo"]}" alt="{insec(a["legende"])}" loading="lazy">{tampon}</div>'
    return f'<div class="{classe} plain" style="--c:{COULEURS_ACTU[a["matiere"]]}"><span class="word">{insec(a["mot"])}</span>{tampon}</div>'


LICENCES = {
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/deed.fr",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/deed.fr",
    "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/deed.fr",
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/deed.fr",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/deed.fr",
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/deed.fr",
}


def licences(t):
    """Fait pointer chaque mention de licence Creative Commons d'une légende vers son texte."""
    for nom, url in LICENCES.items():
        t = t.replace(nom, f'<a href="{url}" target="_blank" rel="noopener license">{nom}</a>')
    return t


def actu_semaine(s):
    titre = f"L'actu juridique du {s['du']} au {s['au']}"
    tuiles = "".join(f"""<a class="tile" href="#{a['id']}">{visuel(a, 'tile-img')}<span class="tile-t">{insec(a['titre'])}</span></a>""" for a in s["actus"])
    blocs = []
    for i, a in enumerate(s["actus"], 1):
        citation = ""
        if a["citation"]:
            citation = f'<blockquote><p>«\u00a0{insec(a["citation"][0])}\u00a0»</p><cite>{insec(a["citation"][1])}</cite></blockquote>'
        corps = []
        for k, para in enumerate(a["corps"]):
            if k == 2 and citation:
                corps.append(citation)
            corps.append(f"<h3>{insec(para[3:])}</h3>" if para.startswith("## ") else f"<p>{insec(para)}</p>")
        legende = f'<figcaption>{licences(insec(a["legende"]))}</figcaption>' if a["photo"] and a["legende"] else ""
        blocs.append(f"""<article class="news" id="{a['id']}">
  <figure>{visuel(a, 'news-img')}{legende}</figure>
  <div class="meta"><span class="news-num">{i}</span><span class="badge matiere" style="background:{COULEURS_ACTU[a['matiere']]}">{insec(a['matiere'])}</span><span>{date_fr(a['jour'])}</span></div>
  <h2>{insec(a['titre'])}</h2>
  <p class="chapo">{insec(a['chapo'])}</p>
  <div class="body">{''.join(corps)}</div>
  <p class="src">Source : <a href="{a['source'][1]}" target="_blank" rel="noopener">{insec(a['source'][0])}</a> <button type="button" class="cite-copy" data-copy="{insec(a['source'][0])}">Copier la référence</button></p>
</article>""")
    contenu = f"""<div class="read-progress" aria-hidden="true"><span></span></div>
<section class="section actu-page">
  <div class="wrap narrow">
    <header class="actu-head">
      <span class="eyebrow">L'actu juridique de la semaine · n° {s['numero']}</span>
      <h1>Du {s['du']} au {s['au']}</h1>
      <p class="lead">{insec(s['chapo'])}</p>
      <p class="note">{len(s['actus'])} actus · {s['lecture']} min de lecture</p>
    </header>
    <nav class="tiles" aria-label="Les actus de la semaine">{tuiles}</nav>
    {''.join(blocs)}
    <div class="actu-end">
      <p>Une nouvelle sélection chaque dimanche soir, en carrousel sur <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a> et <a href="{TIKTOK}" target="_blank" rel="noopener">TikTok</a>.</p>
      <p><button type="button" class="share">Partager cette page</button> <a href="actu.html">Toutes les semaines</a></p>
    </div>
  </div>
</section>
<script>
(function () {{
  var barre = document.querySelector(".read-progress span");
  function lire() {{ var h = document.documentElement; barre.style.width = (100 * h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + "%"; }}
  addEventListener("scroll", lire, {{ passive: true }}); lire();
  document.querySelectorAll(".cite-copy").forEach(function (b) {{
    b.addEventListener("click", function () {{
      navigator.clipboard.writeText(b.dataset.copy).then(function () {{ b.textContent = "Copiée"; setTimeout(function () {{ b.textContent = "Copier la référence"; }}, 1600); }});
    }});
  }});
  var partage = document.querySelector(".share");
  partage.addEventListener("click", function () {{
    if (navigator.share) navigator.share({{ title: document.title, url: location.href }}).catch(function () {{}});
    else navigator.clipboard.writeText(location.href).then(function () {{ partage.textContent = "Lien copié"; }});
  }});
}})();
</script>"""
    resume = "; ".join(a["titre"] for a in s["actus"])
    page(f"actu-{s['id']}.html", titre, f"{titre} : {resume}.", contenu, "L'actu")


def actu():
    items = "".join(f"""<li><a href="actu-{s['id']}.html">Du {s['du']} au {s['au']}</a>
  <span class="note">{insec(' · '.join(a['titre'] for a in s['actus'][:3]))}…</span></li>""" for s in reversed(ACTUS))
    contenu = f"""<section class="section">
  <div class="wrap narrow">
    <div class="section-head">
      <h1>L'actu juridique de la semaine</h1>
      <p class="lead">Chaque dimanche, les décisions et les lois de la semaine qui comptent pour tes copies et tes oraux.</p>
    </div>
    <ol class="weeks">{items}</ol>
  </div>
</section>"""
    page("actu.html", "L'actu juridique de la semaine", "Chaque dimanche, l'actualité juridique de la semaine expliquée aux étudiants en droit, avec les références à citer en copie.", contenu, "L'actu")
    for s in ACTUS:
        actu_semaine(s)


def contact():
    contenu = f"""<section class="section">
  <div class="wrap narrow">
    <div class="section-head">
      <h1>Contact</h1>
      <p class="lead">Une question, un chapitre à proposer, une erreur repérée : écris-moi.</p>
    </div>
    <div class="contact-box">
      <div class="mail"><a id="mail" href="mailto:{MAIL}">{MAIL}</a><button class="copy" type="button" data-copy="{MAIL}">Copier</button></div>
      <p class="note">Partenariats : même adresse, objet « Partenariat ».</p>
    </div>
  </div>
</section>
<script>
document.querySelectorAll("button.copy").forEach(function (b) {{
  b.addEventListener("click", function () {{
    navigator.clipboard.writeText(b.dataset.copy).then(function () {{ b.textContent = "Copié"; }}, function () {{
      var r = document.createRange(); r.selectNodeContents(document.getElementById("mail"));
      var s = getSelection(); s.removeAllRanges(); s.addRange(r);
    }});
  }});
}});
</script>"""
    page("contact.html", "Contact", "Contacter Droit au Tableau : questions sur les cours, suggestions de chapitres, partenariats.", contenu, "Contact")


def mentions():
    contenu = f"""<section class="section">
  <div class="wrap">
    <div class="prose">
      <span class="eyebrow">Informations légales</span>
      <h1>Mentions légales</h1>
      <h2>Éditeur du site</h2>
      <p>Le site droitautableau.fr est édité à titre non professionnel par une personne physique. Conformément à la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique (LCEN), l'éditeur a choisi de préserver son anonymat : ses éléments d'identification ont été communiqués à l'hébergeur du site.</p>
      <p>Contact : <a href="mailto:{MAIL}">{MAIL}</a></p>
      <h2>Hébergement</h2>
      <p>GitHub, Inc. (service GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. Site : <a href="https://github.com" rel="noopener">github.com</a>.</p>
      <h2>Nom de domaine</h2>
      <p>Le nom de domaine droitautableau.fr est enregistré auprès d'Infomaniak Network SA, rue Eugène-Marziano 25, 1227 Genève, Suisse.</p>
      <h2>Propriété intellectuelle</h2>
      <p>Les textes, vidéos, miniatures, le logo et le nom « Droit au Tableau » sont protégés par le droit d'auteur. Toute reproduction sans autorisation est interdite, sauf les exceptions prévues par le Code de la propriété intellectuelle (courte citation avec la source, usage privé). Les textes de loi et les décisions de justice cités restent libres de droits.</p>
      <h2>Contenu pédagogique</h2>
      <p>Les vidéos et résumés sont des supports de révision. Ils ne remplacent ni ton cours ni les consignes de tes enseignants, et ne constituent pas un conseil juridique. Malgré le soin apporté, une erreur reste possible : signale-la à l'adresse ci-dessus.</p>
      <h2>Liens externes</h2>
      <p>Le site renvoie vers YouTube, TikTok et Instagram. Ces plateformes ont leurs propres conditions et leur propre politique de confidentialité.</p>
      <p class="note">Dernière mise à jour : 23 octobre 2026.</p>
    </div>
  </div>
</section>"""
    page("mentions-legales.html", "Mentions légales", "Mentions légales du site droitautableau.fr.", contenu)


def formulaire_mail():
    """Formulaire Kit en HTML simple (aucun script, aucun cookie sur le site)."""
    return f"""<form class="mail-form" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post">
  <label for="email">Ton adresse mail</label>
  <div class="mail-row">
    <input id="email" name="email_address" type="email" required autocomplete="email" placeholder="prenom@exemple.fr">
    <button type="submit">Recevoir les fiches</button>
  </div>
  <p class="note">Tu reçois un mail pour confirmer ton adresse, puis le lien vers les fiches. Ensuite, un mail quand une nouvelle fiche sort, rien d'autre. Désinscription en un clic en bas de chaque mail. <a href="confidentialite.html#liste-mail">Ce que je fais de ton adresse</a>.</p>
</form>"""


def fiches():
    if not KIT_FORM_ID:
        for f in ("fiches.html", PAGE_FICHES_RECUES):
            (SORTIE / f).unlink(missing_ok=True)
        return
    titres_js = ", ".join(f'"{f["id"]}": "{f["titre"].replace(chr(34), "")}"' for f in FICHES)
    def par_matiere(lien):
        out = []
        for cle, (nom, couleur) in MATIERES.items():
            fs = [f for f in FICHES if f["matiere"] == cle]
            if not fs:
                continue
            lignes = "".join(
                (f'<li id="f-{f["id"]}"><a href="{f["pdf"]}" download>{escape(f["titre"])}</a></li>' if lien
                 else f'<li id="f-{f["id"]}">{escape(f["titre"])}</li>') for f in fs)
            out.append(f'<h2 class="subject-title" style="--dot:{couleur}">{nom}</h2><ul class="fiches-liste">{lignes}</ul>')
        return "".join(out)
    # ?f=<id> : affiche le titre de la fiche demandée (lien sous chaque vidéo) et le garde pour la page reçue.
    script = f"""<script>(function(){{var T={{{titres_js}}};var f=new URLSearchParams(location.search).get('f');
if(f&&T[f]){{var e=document.getElementById('fiche-demandee');e.textContent='Ta fiche : '+T[f]+', et toutes les autres avec.';e.hidden=false;
var li=document.getElementById('f-'+f);if(li)li.className='demandee';try{{localStorage.setItem('fiche',f)}}catch(x){{}}}}}})();</script>"""
    contenu = f"""<section class="section">
  <div class="wrap narrow">
    <div class="section-head">
      <h1>Fiches gratuites</h1>
      <p class="lead">L'essentiel de chaque vidéo sur une page, à garder pour tes révisions. Tu laisses ton adresse, tu reçois toutes les fiches.</p>
      <p class="fiche-demandee" id="fiche-demandee" hidden></p>
    </div>
    {formulaire_mail()}
    <div class="fiches-apercu">
      <img src="fiches/apercu-etat.jpg" alt="Aperçu de la fiche « L'État »" width="700" height="990" loading="lazy">
      <div><h2>{len(FICHES)} fiches déjà disponibles</h2>{par_matiere(False)}<p class="note">Une nouvelle fiche à chaque nouvelle vidéo.</p></div>
    </div>
  </div>
</section>{script}"""
    page("fiches.html", "Fiches gratuites", "Reçois gratuitement la fiche « l'essentiel » de chaque cours de droit de L1 : une page par vidéo, pour réviser.", contenu, "Fiches gratuites")
    script = """<script>(function(){try{var f=localStorage.getItem('fiche');var li=f&&document.getElementById('f-'+f);
if(li){li.className='demandee';li.parentNode.insertBefore(li,li.parentNode.firstChild);li.scrollIntoView({block:'center'})}}catch(x){}})();</script>"""
    contenu = f"""<section class="section">
  <div class="wrap narrow">
    <div class="section-head">
      <h1>Tes fiches « l'essentiel »</h1>
      <p class="lead">Garde cette page dans tes favoris : chaque nouvelle fiche s'ajoute ici.</p>
    </div>
    {par_matiere(True) or "<p>La première fiche arrive très bientôt, tu recevras un mail.</p>"}
  </div>
</section>{script}"""
    page(PAGE_FICHES_RECUES, "Tes fiches", "Les fiches « l'essentiel » de Droit au Tableau.", contenu, cachee=True)


def confidentialite():
    stats = ("Le site utilise Cloudflare Web Analytics pour compter les visites. Cet outil ne dépose aucun cookie, ne suit pas les visiteurs d'un site à l'autre et ne conserve pas ton adresse IP : il donne seulement des chiffres globaux (nombre de visites, pages vues, pays, type d'appareil)."
             if CLOUDFLARE_TOKEN else
             "Le site ne mesure pas l'audience et n'utilise aucun outil de statistiques.")
    liste_mail = ("""      <h2 id="liste-mail">Liste mail (fiches gratuites)</h2>
      <p>Si tu demandes les fiches gratuites, ton adresse mail est enregistrée chez Kit (ConvertKit), le service qui envoie les mails. Elle sert uniquement à t'envoyer les fiches et à te prévenir quand une nouvelle fiche ou une nouvelle vidéo sort. Elle n'est ni revendue ni donnée à qui que ce soit.</p>
      <p>Base légale : ton consentement, donné en remplissant le formulaire puis en confirmant ton adresse. Tu peux le retirer à tout moment avec le lien de désinscription en bas de chaque mail, ou en m'écrivant. Ton adresse est alors supprimée de la liste.</p>
      <p>Kit est une entreprise américaine adhérente au Data Privacy Framework UE-États-Unis, qui encadre le transfert de tes données. Voir la <a href="https://kit.com/privacy" rel="noopener">politique de confidentialité de Kit</a>.</p>
""" if KIT_FORM_ID else "")
    contenu = f"""<section class="section">
  <div class="wrap">
    <div class="prose">
      <span class="eyebrow">Informations légales</span>
      <h1>Politique de confidentialité</h1>
      <p>{"En résumé : ce site ne dépose aucun cookie et n'a pas de compte utilisateur. La seule donnée qu'il peut te demander, c'est ton adresse mail si tu veux les fiches gratuites. Il n'y a pas de bandeau cookies." if KIT_FORM_ID else "En résumé : ce site ne dépose aucun cookie, n'a pas de compte utilisateur et ne te demande aucune donnée. Il n'y a donc pas de bandeau cookies."}</p>
      <h2>Cookies</h2>
      <p>Aucun cookie n'est déposé. Les vidéos ne sont pas intégrées dans les pages : un clic sur une vidéo t'emmène sur YouTube ou TikTok, qui appliquent alors leurs propres règles.</p>
      <h2>Statistiques de visite</h2>
      <p>{stats}</p>
      <h2>Hébergement</h2>
      <p>Comme tout hébergeur, GitHub (GitHub Pages) enregistre des données techniques au moment de la visite (adresse IP, type de navigateur, page demandée) pour faire fonctionner et sécuriser le service. Voir la <a href="https://docs.github.com/fr/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">déclaration de confidentialité de GitHub</a>.</p>
      <h2>Si tu m'écris</h2>
      <p>Quand tu écris à {MAIL}, ton adresse et ton message servent uniquement à te répondre. Ils ne sont ni revendus ni utilisés pour de la publicité, et sont supprimés quand ils ne sont plus utiles.</p>
{liste_mail}      <h2>Tes droits</h2>
      <p>Selon le RGPD, tu peux demander l'accès, la rectification ou la suppression de tes données à {MAIL}. Tu peux aussi saisir la CNIL (<a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>).</p>
      <p class="note">Dernière mise à jour : 23 octobre 2026.</p>
    </div>
  </div>
</section>"""
    page("confidentialite.html", "Confidentialité", "Politique de confidentialité de droitautableau.fr : aucun cookie" + (", adresse mail seulement si tu demandes les fiches." if KIT_FORM_ID else ", aucune donnée collectée."), contenu)


def introuvable():
    contenu = """<section class="section">
  <div class="wrap narrow">
    <div class="section-head">
      <span class="eyebrow">Erreur 404</span>
      <h1>Cette page n'existe pas</h1>
      <p class="lead">Le lien est peut-être ancien ou mal recopié.</p>
    </div>
    <p><a href="/">Retour à l'accueil</a> · <a href="/cours.html">Tous les cours</a></p>
  </div>
</section>"""
    page("404.html", "Page introuvable", "Cette page n'existe pas.", contenu)


def annexes():
    (SORTIE / "CNAME").write_text("droitautableau.fr\n", encoding="utf-8")
    (SORTIE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAINE}/sitemap.xml\n", encoding="utf-8")
    urls = ["", "cours.html", "methodologie.html", "actu.html"] + [f"actu-{s['id']}.html" for s in ACTUS] + (["fiches.html"] if KIT_FORM_ID else []) + ["contact.html", "mentions-legales.html", "confidentialite.html"]
    plan = "".join(f"  <url><loc>{DOMAINE}/{u}</loc></url>\n" for u in urls)
    (SORTIE / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{plan}</urlset>\n',
        encoding="utf-8")


if __name__ == "__main__":
    SORTIE.mkdir(exist_ok=True)
    accueil(); cours(); methodologie(); actu(); contact(); mentions(); confidentialite(); fiches(); introuvable(); annexes()
    print("Site construit dans", SORTIE)
