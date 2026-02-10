-- --------------------
-- COMPETENCE
-- --------------------
insert into COMPETENCE (num_competence, nom_competence) values
(1, 'Programmation'),
(2, 'Base de données');

-- --------------------
-- APPRENTISSAGE
-- --------------------
insert into APPRENTISSAGE (num_apprentissage, desc_apprentissage, num_competence, cree_par_enseignant) values
('A1', 'Savoir écrire des fonctions simples', 1, true),
('A2', 'Savoir faire des jointures SQL', 2, true);

-- --------------------
-- RESSOURCE
-- --------------------
insert into RESSOURCE (id_ressource, nom_ressource, promo_cible, est_sae, est_en_groupe, semestre_ressource) values
(1, 'Cours SQL', 1, false, false, 1),
(2, 'TP Programmation', 1, true, true, 2);

-- --------------------
-- EVALUATION
-- --------------------
insert into EVALUATION (num_evaluation, nom_evaluation, description_evaluation, date_creation, coef_evaluation, git_demande, id_ressource) values
(1, 'Projet 1', 'Premier projet', '2025-12-16', 1, true, 2);

-- --------------------
-- ETUDIANT
-- --------------------
insert into ETUDIANT (id_etudiant, nom_etudiant, prenom_etudiant, annee_but, mot_de_passe) values
(1, 'Dupont', 'Alice', 1, SHA2('password1',256)),
(2, 'Martin', 'Bob', 1, SHA2('password2',256)),
(3, 'etu', 'a', 1, SHA2('12',256));


-- --------------------
-- ENSEIGNANT
-- --------------------
insert into ENSEIGNANT (id_enseignant, nom_enseignant, prenom_enseignant, mot_de_passe) values
(1, 'Durand', 'Claire', SHA2('password1',256)),
(2, 'ens', 'a', SHA2('12',256));

-- --------------------
-- GROUPE
-- --------------------
insert into GROUPE (id_groupe, nom_groupe, note_git, note_groupe, nb_etu_max_groupe, lien_git, num_evaluation) values
(1, 'Groupe A', null, 0, 2, 'https://gitlab.com/groupeA', 1);

-- --------------------
-- CRITERE
-- --------------------
insert into CRITERE (id_critere, num_evaluation, nom_critere, num_apprentissage, bareme_critere, mode_evaluation) values
(1, 1, 'Respect consignes', 'A1', 5, 'mixte'),
(2, 1, 'Qualité code', 'A2', 5, 'mixte');

-- --------------------
-- BONUS
-- --------------------
insert into BONUS (id_bonus, num_evaluation, description_bonus, mode_evaluation) values
(1, 1, 'Bonus documentation', 'mixte'),
(2, 1, 'Bonus tests', 'mixte');

-- --------------------
-- LIVRABLE
-- --------------------
insert into LIVRABLE (id_livrable, num_evaluation, description_livrable, mode_evaluation) values
(1, 1, 'Code source', 'mixte'),
(2, 1, 'Rapport', 'mixte');

-- --------------------
-- POSSEDER
-- --------------------
insert into POSSEDER (num_competence, id_ressource, coeff_ressource) values
(1, 2, 1),
(2, 1, 1);

-- --------------------
-- OBTENIR_CRITERE_GROUPE
-- --------------------
insert into OBTENIR_CRITERE_GROUPE (id_critere, num_evaluation, id_groupe, note_critere_groupe) values
(1, 1, 1, 4),
(2, 1, 1, 5);

-- --------------------
-- REMPLIR
-- --------------------
insert into REMPLIR (num_evaluation, id_etudiant, id_enseignant, note_individuelle_choisi) values
(1, 1, 1, 'individuelle'),
(1, 2, 1, 'groupe');

-- --------------------
-- OBTENIR_CRITERE
-- --------------------
insert into OBTENIR_CRITERE (id_critere, num_evaluation, id_etudiant, note_critere_etudiant, feedback_critere) values
(1, 1, 1, 4, 'assez bien'),
(2, 1, 1, 5, 'bien'),
(1, 1, 2, 3, 'bien'),
(2, 1, 2, 4, 'parfait');

-- --------------------
-- OBTENIR_BONUS_GROUPE
-- --------------------
insert into OBTENIR_BONUS_GROUPE (id_bonus, id_groupe, note_bonus_groupe) values
(1, 1, 2),
(2, 1, 3);

-- --------------------
-- OBTENIR_BONUS
-- --------------------
insert into OBTENIR_BONUS (id_bonus, id_etudiant, note_bonus_etudiant) values
(1, 1, 2),
(2, 1, 3),
(1, 2, 2),
(2, 2, 3);

-- --------------------
-- OBTENIR_TOTAL
-- --------------------
insert into OBTENIR_TOTAL (num_evaluation, id_etudiant, note_etu, note_git, note_auto_eval) values
(1, 1, 15, 5, 14),
(1, 2, 12, 3, 13);

-- --------------------
-- OBTENIR_LIVRABLE_GROUPE
-- --------------------
insert into OBTENIR_LIVRABLE_GROUPE (id_groupe, id_livrable, note_livrable_groupe) values
(1, 1, 9),
(1, 2, 8);

-- --------------------
-- OBTENIR_LIVRABLE
-- --------------------
insert into OBTENIR_LIVRABLE (id_livrable, id_etudiant, note_livrable_etudiant) values
(1, 1, 9),
(2, 1, 8),
(1, 2, 8),
(2, 2, 7);

-- --------------------
-- RECEVOIR
-- --------------------
insert into RECEVOIR (num_evaluation, id_etudiant, note_finale, feedback) values
(1, 1, 16, 'Bon travail'),
(1, 2, 13, 'Peut mieux faire');

-- --------------------
-- APPARTENIR
-- --------------------
insert into APPARTENIR (id_etudiant, id_groupe) values
(1, 1),
(2, 1);
