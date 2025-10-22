delimiter |

create or replace function evaluationEstEnSAE(numEval int) returns boolean
begin
    declare estEnSAE boolean default false;
    select estSAE into estEnSAE from RESSOURCE where idRessource in (select idRessource from EVALUATION where numEvaluation=numEval);
    return estEnSAE;
end|

create or replace function getNomRessourceFromNumEval(numEval int) returns varchar(50)
begin
    declare nomR varchar(50) default '';
    select nomRessource into nomR from RESSOURCE where idRessource in (select idRessource from EVALUATION where numEvaluation=numEval);
    return nomR;
end|

create or replace function getNbEtuGroupe(idG int) returns int
begin
    declare nbEtu int default 0;
    select count(idEtudiant) into nbEtu from APPARTENIR where idGroupe=idG;
    return nbEtu;
end|

-- Vérifie qu'un étudiant est dans un groupe qui a des étudiants de sa promotion
create or replace procedure verifierEtudiantsGroupeMemePromo(idEtu int, idG int)
begin
    declare messageErreur varchar(200) default '';
    declare promoGroupe int;
    declare promoEtu int;
    declare nomEtu varchar(30) default '';
    declare prenomEtu varchar(30) default '';
    declare nomG varchar(20) default '';
    declare nbEtuDansGroupe int default 0;
    set nbEtuDansGroupe=getNbEtuGroupe(idG);
    if nbEtuDansGroupe>0 then
        select anneeBUT into promoGroupe from ETUDIANT join APPARTENIR a where a.idGroupe=idG order by a.idEtudiant limit 1;
        select anneeBUT, nomEtudiant, prenomEtudiant into promoEtu, nomEtu, prenomEtu from ETUDIANT where idEtudiant=idEtu;
        if promoGroupe!=promoEtu then
            select nomGroupe into nomG from GROUPE where idGroupe=idG;
            set messageErreur=concat("L'étudiant ", prenomEtu, " ", nomEtu, " n'est pas dans la même promotion que le groupe ", nomG, ". Promotion Etu:", promoEtu, ", Groupe:", promoGroupe);
            signal SQLSTATE '45000' set MESSAGE_TEXT=messageErreur;
        end if;
    end if;
end|

-- Vérifie qu'un étudiant est inscrit à une évaluation de sa promotion
create or replace procedure verifierEvaluationAvecEtudiantsMemePromo(idEtu int, numEval int)
begin
    declare messageErreur varchar(200) default '';
    declare promoEval int;
    declare nomEval varchar(20) default '';
    declare promoEtu int;
    declare nomEtu varchar(30) default '';
    declare prenomEtu varchar(30) default '';
    select anneeBUT, nomEtudiant, prenomEtudiant into promoEtu, nomEtu, prenomEtu from ETUDIANT where idEtudiant=idEtu;
    select promoCible, nomEvaluation into promoEval, nomEval from EVALUATION where numEvaluation=numEval;
    if promoEval!=promoEtu then
        set messageErreur=concat("L'étudiant ", prenomEtu, " ", nomEtu, " n'est pas dans la promotion de l'évaluation ", nomEval, ". Promotion Etu:", promoEtu, ", Evaluation:", promoEval);
        signal SQLSTATE '45000' set MESSAGE_TEXT=messageErreur;
    end if;
end|

-- Vérifie qu'une évaluation qui n'est pas lié à une SAE ne puisse pas être faite en groupe
create or replace procedure verifierSaeEnGroupeUniquement(numEval int)
begin
    declare messageErreur varchar(200) default '';
    declare estEnSAE boolean default false;
    declare nomR varchar(50) default '';
    declare nomEval varchar(20) default '';
    set estEnSAE=evaluationEstEnSAE(numEval);
    if not estEnSAE then
        select nomEvaluation into nomEval from EVALUATION where numEvaluation=numEval;
        set nomR=getNomRessourceFromNumEval(numEval);
        set messageErreur=concat("La ressource ",  nomR, " n'est pas une SAE. Il ne peut pas avoir de groupe pour l'évaluation ", nomEval);
        signal SQLSTATE '45000' set MESSAGE_TEXT=messageErreur;
    end if;
end|

delimiter ;