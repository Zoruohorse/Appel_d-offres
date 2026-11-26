# Maintenance de l'atlas – instructions de mise à jour

Objectif : éclairer l'évolution des appels d'offres offshore et des raccordements sans confondre preuve, déclaration, prévision et analyse. Ne jamais inventer de position, chiffre, date, projet ou source.

1. Lire README, docs/methode.md et les JSON avant toute modification. Comparer les nouvelles ressources avec les événements existants ; les reprises de presse sans nouveauté ne doivent pas créer de doublon.
2. Distinguer la date de collecte de la date réelle du fait et de l'échéance prévisionnelle. Ne jamais transformer une annonce en réalisation.
3. Référencer chaque affirmation nouvelle par un identifiant de source stable et une URL publique accessible (ou mention explicite d'une référence interne sans URL). Éviter les contenus intégraux ou données confidentielles. Les sources militantes sont des prises de position attribuées, pas des preuves indépendantes de leurs allégations.
4. Qualifier la portée : projet, façade, programme. Une critique de l'AO10 ne s'applique pas automatiquement à chacun de ses lots. Une opposition au tracé ne vaut pas opposition au parc ou à la technologie.
5. Pour les changements d'avancement, privilégier CRE, ministère, RTE, CNDP, préfectures, décisions juridiques et porteurs. Distinguer raccordement, construction et mise en service. Dater les nouvelles positions et conserver les anciennes dans la chronologie.
6. Ne pas compter deux fois les capacités des AO7/AO9 repris dans AO10. Conserver les identifiants des lots. Si un nouveau lot est créé, documenter sa filiation. Coordonnées indicatives ; préférer des géométries officielles avec attribution si une précision supérieure devient nécessaire.
7. Mettre à jour les champs pertinents, et non la présentation, sauf demande spécifique. En cas d'information non confirmée, documenter le point à vérifier. Ne pas inférer l'absence d'opposition à partir d'une absence de sources.
8. Après chaque modification, actualiser meta.updated et docs/changelog.md ; exécuter validate.py et build.py, contrôler les filtres et fiches, puis soumettre le diff. Distinguer les modifications factuelles et les corrections de données. Le bundle est généré, jamais édité à la main.
