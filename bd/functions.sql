delimiter |

-- Renvoie true si une évaluation est associée à une SAE sinon false
create or replace function evaluationEstEnSAE(num_eval int) returns boolean
begin
    declare est_en_sae boolean default false;
    select est_sae into est_en_sae from RESSOURCE where id_ressource in (select id_ressource from EVALUATION where num_evaluation=num_eval);
    return est_en_sae;
end|

-- Récupère le nom de la ressource associée à une évaluation
create or replace function getNomRessourceFromNumEval(num_eval int) returns varchar(50)
begin
    declare nom_r varchar(50) default '';
    select nom_ressource into nom_r from RESSOURCE where id_ressource in (select id_ressource from EVALUATION where num_evaluation=num_eval);
    return nom_r;
end|

-- Récupère le nombre d'étudiants présents dans un groupe
create or replace function getNbEtuGroupe(id_g int) returns int
begin
    declare nb_etu int default 0;
    select count(id_etudiant) into nb_etu from APPARTENIR where id_groupe=id_g;
    return nb_etu;
end|

-- Renvoie le prénom et le nom d'un étudiant à partir de son id
create or replace function getNomCompletEtu(id_etu int) returns varchar(61)
begin
    declare nom_complet varchar(61) default '';
    select concat(prenom_etudiant, ' ', nom_etudiant) into nom_complet from ETUDIANT where id_etudiant=id_etu;
    return nom_complet;
end|

-- Procédures liées aux triggers
-- Vérifie qu'un étudiant est dans un groupe qui a des étudiants de sa promotion
create or replace procedure verifierEtudiantsGroupeMemePromo(id_etu int, id_g int)
begin
    declare promo_groupe int;
    declare promo_etu int;
    declare nom_complet_etu varchar(61) default '';
    declare nom_g varchar(20) default '';
    declare nb_etu_dans_groupe int default 0;
    set nb_etu_dans_groupe=getNbEtuGroupe(id_g);
    if nb_etu_dans_groupe>0 then
        select annee_but into promo_groupe from ETUDIANT join APPARTENIR a where a.id_groupe=id_g order by a.id_etudiant limit 1;
        select annee_but into promo_etu from ETUDIANT where id_etudiant=id_etu;
        if promo_groupe!=promo_etu then
            select nom_groupe into nom_g from GROUPE where id_groupe=id_g;
            set nom_complet_etu=getNomCompletEtu(id_etu);
            call signalerErreur(concat("L'étudiant ", nom_complet_etu, " n'est pas dans la même promotion que le groupe ", nom_g, ". Promotion Etu:", promo_etu, ", Groupe:", promo_groupe));
        end if;
    end if;
end|

-- Vérifie qu'un étudiant est inscrit à une évaluation de sa promotion
create or replace procedure verifierEvaluationAvecEtudiantsMemePromo(id_etu int, num_eval int)
begin
    declare promo_eval int;
    declare nom_eval varchar(20) default '';
    declare promo_etu int;
    declare nom_complet_etu varchar(61) default '';
    declare id_r int;
    select annee_but into promo_etu from ETUDIANT where id_etudiant=id_etu;
    select id_ressource, nom_evaluation into id_r, nom_eval from EVALUATION where num_evaluation=num_eval;
    select promo_cible into promo_eval from RESSOURCE where id_ressource=id_r;
    if promo_eval!=promo_etu then
        set nom_complet_etu=getNomCompletEtu(id_etu);
        call signalerErreur(concat("L'étudiant ", nom_complet_etu, " n'est pas dans la promotion de l'évaluation ", nom_eval, ". Promotion Etu:", promo_etu, ", Evaluation:", promo_eval));
    end if;
end|

-- Vérifie qu'une évaluation qui n'est pas lié à une SAE ne puisse pas être faite en groupe
create or replace procedure verifierSaeEnGroupeUniquement(num_eval int)
begin
    declare est_en_sae boolean default false;
    declare nom_r varchar(50) default '';
    declare nom_eval varchar(20) default '';
    set est_en_sae=evaluationEstEnSAE(num_eval);
    if not est_en_sae then
        select nom_evaluation into nom_eval from EVALUATION where num_evaluation=num_eval;
        set nom_r=getNomRessourceFromNumEval(num_eval);
        call signalerErreur(concat("La ressource ",  nom_r, " n'est pas une SAE. Il ne peut pas avoir de groupe pour l'évaluation ", nom_eval));
    end if;
end|

-- Vérifie que le groupe dans lequel l'étudiant est n'est pas plein
create or replace procedure verifierNbEtudiantsGroupeDepassePasNbMax(id_g int, id_etu int)
begin
    declare nom_complet_etu varchar(61) default '';
    declare nb_max_etu_g int;
    declare nb_actuel_etu_g int;
    declare nom_g varchar(20) default '';
    set nb_actuel_etu_g=getNbEtuGroupe(id_g);
    select nb_etu_max_groupe into nb_max_etu_g from GROUPE where id_groupe=id_g;
    if nb_actuel_etu_g+1>nb_max_etu_g then
        select nom_groupe into nom_g from GROUPE where id_groupe=id_g;
        set nom_complet_etu=getNomCompletEtu(id_etu);
        call signalerErreur(concat("L'étudiant ", nom_complet_etu, " ne peut pas rejoindre le groupe ", nom_g, " car ce groupe est plein"));
    end if;
end|

-- Méthode appelée pour déclencher un trigger avec un message d'erreur personnalisé
create or replace procedure signalerErreur(message_erreur varchar(200))
begin
    signal SQLSTATE '45000' set MESSAGE_TEXT=message_erreur;
end|

delimiter ;