insert into COMPETENCE (nom_competence) values
('Programmer'),
('Analyser'),
('Communiquer');

insert into APPRENTISSAGE (num_apprentissage, desc_apprentissage, num_competence) values
('AC1', 'Coder une application', 1),
('AC2', 'Analyser un besoin', 2),
('AC3', 'Présenter un projet', 3);

insert into RESSOURCE (nom_ressource, promo_cible, est_sae, est_en_groupe, semestre_ressource) values
('SAE Dev Web', 1, true, true, 2),
('Algorithmique', 2, false, false, 1);

insert into EVALUATION
(nom_evaluation, description_evaluation, date_creation, coef_evaluation, git_demande, id_ressource) values
('SAE Web', 'Projet web', '2022-02-01', 2.00, true, 1),
('DS Algo', 'Devoir surveillé', '2025-12-25', 1.00, false, 2);

insert into ETUDIANT (nom_etudiant, prenom_etudiant, annee_but) values
('Dupont', 'Alice', 1),
('Martin', 'Bob', 1),
('Durand', 'Chloe', 2);

insert into ENSEIGNANT (id_enseignant, nom_enseignant, prenom_enseignant) values
(1, 'Bernard', 'Luc'),
(2, 'Petit', 'Emma');

insert into GROUPE
(nom_groupe, note_groupe, nb_etu_max_groupe, lien_git, num_evaluation) values
('Groupe A', 15.50, 3, 'https://github.com/groupeA', 1),
('Groupe B', 14.00, 3, 'https://github.com/groupeB', 1);

insert into CRITERE
(id_critere, num_evaluation, nom_critere, num_apprentissage, bareme_critere, critere_individuel) values
(1, 1, 'Qualité du code', 'AC1', 10, false),
(2, 1, 'Analyse du besoin', 'AC2', 10, false),
(3, 2, 'Algorithmes corrects', 'AC1', 20, true);

insert into BONUS
(id_bonus, num_evaluation, description_bonus, bareme_bonus) values
(1, 1, 'Fonctionnalité bonus', 2),
(2, 1, 'Interface soignée', 1);

insert into LIVRABLE
(num_evaluation, description_livrable, bareme_livrable) values
(1, 'Code source', 10),
(1, 'Rapport', 10);

insert into POSSEDER (num_competence, id_ressource, coeff_ressource) values
(1, 1, 2),
(2, 1, 1),
(1, 2, 1);

insert into APPARTENIR (id_etudiant, id_groupe) values
(1, 1),
(2, 1),
(3, 2);

insert into REMPLIR
(num_evaluation, id_etudiant, id_enseignant, note_individuelle_choisi) values
(1, 1, 1, 15),
(1, 2, 1, 14),
(2, 3, 2, 12);

insert into OBTENIR_CRITERE_GROUPE
(id_critere, num_evaluation, id_groupe, note_critere_groupe) values
(1, 1, 1, 8),
(2, 1, 1, 7),
(3, 2, 2, 7);

insert into OBTENIR_CRITERE
(id_critere, num_evaluation, id_etudiant, note_critere_etudiant) values
(1, 1, 1, 8),
(2, 1, 1, 7),
(1, 1, 2, 7),
(3, 2, 3, 12);

insert into OBTENIR_BONUS_GROUPE
(id_bonus, id_groupe, note_bonus_groupe) values
(1, 1, 2),
(2, 1, 1);

insert into OBTENIR_BONUS
(id_bonus, id_etudiant, note_bonus_etudiant) values
(1, 1, 1),
(2, 2, 1);

insert into OBTENIR_TOTAL
(num_evaluation, id_etudiant, note_etu, note_auto_eval) values
(1, 1, 15.5, 14),
(1, 2, 14, 13),
(2, 3, 12, 12);

insert into OBTENIR_LIVRABLE_GROUPE
(id_groupe, id_livrable, note_livrable_groupe) values
(1, 1, 9),
(1, 2, 8);

insert into OBTENIR_LIVRABLE
(id_livrable, id_etudiant, note_livrable_etudiant) values
(1, 1, 9),
(2, 1, 8),
(1, 2, 8),
(2, 2, 7);

insert into RECEVOIR
(num_evaluation, id_etudiant, note_finale, feedback) values
(1, 1, 15.5, 'Bon travail'),
(1, 2, 14, 'Correct'),
(2, 3, 12, 'Peut mieux faire');
