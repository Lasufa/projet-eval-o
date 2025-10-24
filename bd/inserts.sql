-- ======================
-- TABLES DE BASE
-- ======================

-- COMPETENCE
insert into COMPETENCE (nomCompetence) values
('Développement'),
('Gestion de projet'),
('Communication');

-- APPRENTISSAGE
insert into APPRENTISSAGE (numApprentissage, descriptionApprentissage, numCompetence) values
('AC1.01', 'Utiliser un framework web moderne', 1),
('AC2.03', 'Collaborer sur un projet en équipe', 1),
('AC3.11', 'Présenter un projet à l’oral', 3);

-- RESSOURCE
insert into RESSOURCE (nomRessource, estSAE, estEnGroupe, semestreRessource) values
('R3.01 Dev Web', false, false, 3),
('R1.01 Initiation au développement', false, false, 1),
('SAE Mobile', true, true, 4),
('SAE Web', true, false, 3);

-- EVALUATION
insert into EVALUATION (nomEvaluation, descriptionEvaluation, dateCreation, promoCible, coefEvaluation, gitDemande, idRessource) values
('Eval Flask', 'Projet web avec Flask', '2025-05-10', 1, 1.0, false, 1),
('Eval Agile', 'Rapport Scrum', '2025-06-01', 2,1.5, false, 2),
('SAE Mobile1', 'Application complète', '2025-07-15', 3, 2.0, true, 3),
('SAE Mobile2', 'Décrypter des messages', '2025-08-12', 2, 3.5, true, 3);

-- ETUDIANT
insert into ETUDIANT (nomEtudiant, prenomEtudiant, anneeBUT) values
('Durand', 'Alice', 1),
('Martin', 'Bob', 1),
('Nguyen', 'Vincent', 3);

-- ENSEIGNANT
insert into ENSEIGNANT (idEnseignant, nomEnseignant, prenomEnseignant) values
(1, 'Lefevre', 'Paul'),
(2, 'Rossi', 'Claire');

-- GROUPE
insert into GROUPE (nomGroupe) values
('Groupe A'),
('Groupe B');

-- ======================
-- ENTITÉS DÉPENDANTES
-- ======================

-- CRITERE
insert into CRITERE (numEvaluation, nomCritere, numApprentissage, baremeCritere ,critereIndividuel) values
(1, 'Code fonctionnel', 'AC1.01', 1, false),
(1, 'Respect du framework', 'AC1.01', 2, false),
(2, 'Clarté du sprint report', 'AC2.03', 3, true),
(3, 'Application complète et documentée','AC1.01', 3.5, true),
(3, 'Présentation claire', 'AC3.11', 10, false);

-- BONUS
insert into BONUS (numEvaluation, descriptionBonus, baremeBonus) values
(1, 'Design exceptionnel', 2),
(3, 'Livraison anticipée', 1);

-- LIVRABLE
insert into LIVRABLE (numEvaluation, descriptionLivrable, baremeLivrable) values
(1, 'Code source sur GitHub', 10),
(2, 'Rapport PDF', 10),
(3, 'Appli + Présentation orale', 20);

-- ======================
-- ASSOCIATIONS
-- ======================

-- POSSEDER
insert into POSSEDER (numCompetence, idRessource, coeffRessource) values
(1, 1, 2),
(2, 2, 1),
(3, 3, 3);

-- ENVOYER
insert into ENVOYER (numEvaluation, idGroupe, lienGithub) values
(1, 1, 'https://github.com/groupeA/flask-project'),
(3, 2, 'https://github.com/groupeB/webapp-sae');

-- REMPLIR
insert into REMPLIR (numEvaluation, idEtudiant, idEnseignant, noteIndividuelleChoisi) values
(1, 1, 1, 15.5),
(1, 2, 1, 14.0),
(3, 3, 2, 17.0);

-- OBTENIR_CRITERE
insert into OBTENIR_CRITERE (idCritere, idEtudiant, noteCritere) values
(1, 1, 16.0),
(2, 1, 15.0),
(3, 2, 14.0),
(4, 3, 18.0),
(5, 3, 19.0);

-- OBTENIR_CRITERE_GROUPE
insert into OBTENIR_CRITERE_GROUPE (idCritere, idGroupe, noteCritereGroupe) values
(1, 1, 15.5),
(2, 1, 14.5),
(3, 2, 16.0),
(4, 2, 17.0),
(5, 2, 18.0);

-- OBTENIR_BONUS
insert into OBTENIR_BONUS (idBonus, idEtudiant, noteBonus) values
(1, 1, 2.0),
(2, 3, 1.0);

-- OBTENIR_BONUS_GROUPE
insert into OBTENIR_BONUS_GROUPE (idBonus, idGroupe, noteBonusGroupe) values
(1, 1, 1.5),
(2, 2, 0.5);

-- OBTENIR_LIVRABLE
insert into OBTENIR_LIVRABLE (idLivrable, idEtudiant, noteLivrable) values
(1, 1, 17.0),
(2, 2, 13.5),
(3, 3, 18.5);

-- OBTENIR_LIVRABLE_GROUPE
insert into OBTENIR_LIVRABLE_GROUPE (idGroupe, idLivrable, noteLivrableGroupe) values
(1, 1, 16.0),
(2, 3, 18.0);

-- OBTENIR_TOTAL
insert into OBTENIR_TOTAL (numEvaluation, idEtudiant, noteEtu, noteAutoEvaluation) values
(1, 1, 16.5, 15.0),
(1, 2, 14.0, 14.5),
(3, 3, 18.0, 17.5);

-- OBTENIR_TOTAL_GROUPE
insert into OBTENIR_TOTAL_GROUPE (numEvaluation, idGroupe, noteGroupe, nbEtuMaxGroupe) values
(4, 1, 15.5, 2),
(3, 2, 17.5, 4);

-- APPARTENIR
insert into APPARTENIR (idEtudiant, idGroupe) values
(1, 1),
(2, 1),
(3, 2);

-- RECEVOIR
insert into RECEVOIR (numEvaluation, idEtudiant, noteFinale) values
(1, 1, 16.5),
(1, 2, 14.0),
(3, 3, 18.0);
