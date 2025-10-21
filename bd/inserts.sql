-- ======================
-- TABLES DE RÉFÉRENCE
-- ======================

insert into ACTIVITEGIT values
(1, 'Initialisation du dépôt'),
(2, 'Création des branches'),
(3, 'Fusion via Pull Request');

insert into ETUDIANT values
(101, 'Ping', 'Alex', 2),
(102, 'Serpent', 'Ilan', 2),
(103, 'Singe', 'Sileye', 2),
(104, 'Maquette', 'Bastien', 2),
(105, 'Titi', 'Toto', 1);

insert into GROUPE values
(1, 'Le zoo'),
(2, 'Feur');

insert into ENSEIGNANT values
(10, 'Dalaigre', 'Cricri'),
(11, 'Arsouze', 'Julien');

insert into GRILLE values
(1),
(2);

insert into COMPETENCE values
(1, 'Réaliser'),
(2, 'Optimiser');

insert into APPRENTISSAGE values
('AC1.01', 'Utiliser Git pour le travail collaboratif'),
('AC2.01', 'Appliquer une gestion de version efficace'),
('AC3.10', 'Analyser le code d’un autre étudiant');

insert into RESSOURCE values
(1, 'SAE 3.01 - Web', true),
(2, 'R3.01 Dev Web', false);

insert into ELEMENT values
(1, 'Code source'),
(2, 'Documentation technique');

-- ======================
-- ÉVALUATIONS ET BONUS
-- ======================

insert into EVALUATION values
(1001, 'SAE Git', 20),
(1002, 'Mini-projet Python', 30);

insert into BONUS values
(1001, 1, 'Automatisation des tests', 3, 3),
(1001, 2, 'Documentation complète', 2, 2),
(1002, 1, 'Interface graphique bonus', 5, 4);

-- ======================
-- APPRENTISSAGE ET CRITÈRES
-- ======================

insert into CRITERE values
('AC1.01', 1, 'Commits réguliers', 50),
('AC1.01', 2, 'Messages clairs', 50),
('AC2.01', 1, 'Branches bien nommées', 60),
('AC3.10', 1, 'Code review pertinente', 40);

-- ======================
-- ASSOCIATIONS COMPÉTENCE / APPRENTISSAGE / ÉVALUATION
-- ======================

insert into ASSOCIER_AU_COUPLE_CS_ACS values
(1, 'AC1.01', 1001, 'Faire des commits atomiques et clairs', 'Bon respect du processus', 0.50),
(2, 'AC2.01', 1001, 'Créer des branches logiques', 'Bonne organisation de groupe', 0.50),
(1, 'AC3.10', 1002, 'Analyser du code tiers', 'Feedback constructif', 0.40);

-- ======================
-- ASSOCIATIONS GROUPE / ÉVALUATION / GRILLE
-- ======================

insert into ASSOCIER_AU_GROUPE values
(1001, 1, 1, 15.50, 2.00, 17.50),
(1001, 2, 2, 14.00, 1.50, 15.50),
(1002, 1, 1, 13.00, 1.00, 14.00);

-- ======================
-- APPARTENANCE GROUPE / ÉTUDIANTS
-- ======================

insert into APPARTENIR values
(1, 101, 17.50),
(1, 102, 17.00),
(1, 103, 15.50),
(1, 104, 15.00),
(2, 105, 12.00);
