delimiter |

-- Renvoie true si une évaluation est associée à une SAE sinon false
create or replace function evaluationEstEnSAE(numEval int) returns boolean
begin
    declare estEnSAE boolean default false;
    select estSAE into estEnSAE from RESSOURCE where idRessource in (select idRessource from EVALUATION where numEvaluation=numEval);
    return estEnSAE;
end|

-- Récupère le nom de la ressource associée à une évaluation
create or replace function getNomRessourceFromNumEval(numEval int) returns varchar(50)
begin
    declare nomR varchar(50) default '';
    select nomRessource into nomR from RESSOURCE where idRessource in (select idRessource from EVALUATION where numEvaluation=numEval);
    return nomR;
end|

-- Récupère le nombre d'étudiants présents dans un groupe
create or replace function getNbEtuGroupe(idG int) returns int
begin
    declare nbEtu int default 0;
    select count(idEtudiant) into nbEtu from APPARTENIR where idGroupe=idG;
    return nbEtu;
end|

-- Renvoie le prénom et le nom d'un étudiant à partir de son id
create or replace function getNomCompletEtu(idEtu int) returns varchar(61)
begin
    declare nomComplet varchar(61) default '';
    select concat(prenomEtudiant, ' ', nomEtudiant) into nomComplet from ETUDIANT where idEtudiant=idEtu;
    return nomComplet;
end|

-- Procédures liées aux triggers
-- Vérifie qu'un étudiant est dans un groupe qui a des étudiants de sa promotion
create or replace procedure verifierEtudiantsGroupeMemePromo(idEtu int, idG int)
begin
    declare promoGroupe int;
    declare promoEtu int;
    declare nomCompletEtu varchar(61) default '';
    declare nomG varchar(20) default '';
    declare nbEtuDansGroupe int default 0;
    set nbEtuDansGroupe=getNbEtuGroupe(idG);
    if nbEtuDansGroupe>0 then
        select anneeBUT into promoGroupe from ETUDIANT join APPARTENIR a where a.idGroupe=idG order by a.idEtudiant limit 1;
        select anneeBUT into promoEtu from ETUDIANT where idEtudiant=idEtu;
        if promoGroupe!=promoEtu then
            select nomGroupe into nomG from GROUPE where idGroupe=idG;
            set nomCompletEtu=getNomCompletEtu(idEtu);
            call signalerErreur(concat("L'étudiant ", nomCompletEtu, " n'est pas dans la même promotion que le groupe ", nomG, ". Promotion Etu:", promoEtu, ", Groupe:", promoGroupe));
        end if;
    end if;
end|

-- Vérifie qu'un étudiant est inscrit à une évaluation de sa promotion
create or replace procedure verifierEvaluationAvecEtudiantsMemePromo(idEtu int, numEval int)
begin
    declare promoEval int;
    declare nomEval varchar(20) default '';
    declare promoEtu int;
    declare nomCompletEtu varchar(61) default '';
    select anneeBUT into promoEtu from ETUDIANT where idEtudiant=idEtu;
    select promoCible, nomEvaluation into promoEval, nomEval from EVALUATION where numEvaluation=numEval;
    if promoEval!=promoEtu then
        set nomCompletEtu=getNomCompletEtu(idEtu);
        call signalerErreur(concat("L'étudiant ", nomCompletEtu, " n'est pas dans la promotion de l'évaluation ", nomEval, ". Promotion Etu:", promoEtu, ", Evaluation:", promoEval));
    end if;
end|

-- Vérifie qu'une évaluation qui n'est pas lié à une SAE ne puisse pas être faite en groupe
create or replace procedure verifierSaeEnGroupeUniquement(numEval int)
begin
    declare estEnSAE boolean default false;
    declare nomR varchar(50) default '';
    declare nomEval varchar(20) default '';
    set estEnSAE=evaluationEstEnSAE(numEval);
    if not estEnSAE then
        select nomEvaluation into nomEval from EVALUATION where numEvaluation=numEval;
        set nomR=getNomRessourceFromNumEval(numEval);
        call signalerErreur(concat("La ressource ",  nomR, " n'est pas une SAE. Il ne peut pas avoir de groupe pour l'évaluation ", nomEval));
    end if;
end|

-- Vérifie que le groupe dans lequel l'étudiant est n'est pas plein
create or replace procedure verifierNbEtudiantsGroupeDepassePasNbMax(idG int, idEtu int)
begin
    declare nomCompletEtu varchar(61) default '';
    declare nbMaxEtuG int;
    declare nbActuelEtuG int;
    declare nomG varchar(20) default '';
    set nbActuelEtuG=getNbEtuGroupe(idG);
    select nbEtuMaxGroupe into nbMaxEtuG from OBTENIR_TOTAL_GROUPE where idGroupe=idG;
    if nbActuelEtuG+1>nbMaxEtuG then
        select nomGroupe into nomG from GROUPE where idGroupe=idG;
        set nomCompletEtu=getNomCompletEtu(idEtu);
        call signalerErreur(concat("L'étudiant ", nomCompletEtu, " ne peut pas rejoindre le groupe ", nomG, " car ce groupe est plein"));
    end if;
end|

-- Méthode appelée pour déclencher un trigger avec un message d'erreur personnalisé
create or replace procedure signalerErreur(messageErreur varchar(200))
begin
    signal SQLSTATE '45000' set MESSAGE_TEXT=messageErreur;
end|

delimiter ;