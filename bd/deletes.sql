set FOREIGN_KEY_CHECKS = 0;

-- Tables d’associations (liens)
delete from OBTENIR_CRITERE_GROUPE;
delete from OBTENIR_CRITERE;
delete from OBTENIR_BONUS_GROUPE;
delete from OBTENIR_BONUS;
delete from OBTENIR_TOTAL;
delete from OBTENIR_LIVRABLE_GROUPE;
delete from OBTENIR_LIVRABLE;
delete from REMPLIR;
delete from RECEVOIR;
delete from APPARTENIR;
delete from POSSEDER;

-- Entités faibles liées à EVALUATION
delete from CRITERE;
delete from BONUS;
delete from LIVRABLE;

-- Tables principales
delete from EVALUATION;
delete from RESSOURCE;
delete from APPRENTISSAGE;
delete from COMPETENCE;

-- Tables de base
delete from GROUPE;
delete from ETUDIANT;
delete from ENSEIGNANT;

set FOREIGN_KEY_CHECKS = 1;