# Méthode et modèle de données

## Entités
| Fichier | Champs principaux | Règles |
|---|---|---|
| projects.json | id, name, ao, history[], facade, mw, technology, status, lon, lat, group, sources[], asOf, note, grid, watch, opposition, oppositionNote | Un objet par lot, id permanent ; group permet un marqueur commun. developer et tariff facultatifs. |
| events.json | id, date, dateKind, title, summary, category, projects[], sources[], scope | Dates ISO AAAA, AAAA-MM ou AAAA-MM-JJ selon précision ; dateKind fait/collecte/prévision. scope projet/façade/programme. |
| actors.json | id, name, position, projects[], source, detail, scope, date | Une observation par acteur/position datée ; pas de classification politique générale. Date = collecte ou consultation de la source. |
| sources.json | id, title, url, kind, origin, collected ou checked | URL http(s) ou URL vide avec access explicite. |
| library.json | id, title, url, date, dateKind, domain, ao[] | Métadonnées de veille initiales. Les AO issus des tags ne sont pas des relations vérifiées. |
| meta.json | version, updated, status, facades, history | Référentiels et historique des procédures. |

## Qualification
- service : mise en service documentée ; raccorde : raccordé ou en cours d'installation sans confirmation ici de mise en service intégrale ; developpement : lauréat désigné ; instruction : offres remises, non attribuées dans cette version.
- documentee : opposition locale explicitement attestée par une source (y compris historique) ; signaux : inquiétudes ou critiques non assimilables à une opposition locale structurée ; non_documentee : manque de preuve dans le corpus.
- Catégories de veille : Avancement, Raccordement, Concertation, Opposition, Contentieux, Industrie, Politique. Une déclaration relative à l'avenir d'un consortium ne prouve pas son retrait. Une prévision n'est jamais une décision.
- Priorité de revue humaine : prochaines décisions administratives, contentieux nouveaux, évolution du raccordement, offres non attribuées, retrait/actionnariat, contestations locales nouvelles et évolution de la réglementation.

## Delta attendu (exemple de consigne pour une IA)
« À partir du dernier export, identifie uniquement les faits et déclarations nouveaux, en les comparant aux JSON existants. Pour chaque changement : projet, date du fait ou de collecte, statut de preuve, source URL, catégorie, portée, impact potentiel à examiner pour RTE. Ne modifie le statut d'un projet que si une preuve le justifie. Conserve le reste. »

## Améliorations envisagées
Polygones officiels de concessions et raccordement (GéoLittoral), suivi distinct des autorisations et ouvrages RTE par jalon, journal de changement par projet, calendrier des décisions à échéance, qualification des sources par niveau de preuve, observatoire des industriels et suivi des coûts. Aucune de ces données n'est présumée disponible dans la V1.
