delimiter |

create or replace trigger etudiantsGroupeMemePromoBeforeInsert before insert on APPARTENIR for each row
begin
    call verifierEtudiantsGroupeMemePromo(new.idEtudiant, new.idGroupe);
end|

create or replace trigger etudiantsGroupeMemePromoBeforeUpdate before update on APPARTENIR for each row
begin
    call verifierEtudiantsGroupeMemePromo(new.idEtudiant, new.idGroupe);
end|

create or replace trigger evaluationAvecEtudiantsMemePromoBeforeInsert before insert on RECEVOIR for each row
begin
    call verifierEvaluationAvecEtudiantsMemePromo(new.idEtudiant, new.numEvaluation);
end|

create or replace trigger evaluationAvecEtudiantsMemePromoBeforeUpdate before update on RECEVOIR for each row
begin
    call verifierEvaluationAvecEtudiantsMemePromo(new.idEtudiant, new.numEvaluation);
end|

create or replace trigger saeEnGroupeUniquementBeforeInsert before insert on OBTENIR_TOTAL_GROUPE for each row
begin
    call verifierSaeEnGroupeUniquement(new.numEvaluation);
end|

create or replace trigger saeEnGroupeUniquementBeforeUpdate before update on OBTENIR_TOTAL_GROUPE for each row
begin
    call verifierSaeEnGroupeUniquement(new.numEvaluation);
end|

create or replace trigger nbEtuGroupeDepassePasNbMaxBeforeInsert before insert on APPARTENIR for each row
begin
    call verifierNbEtudiantsGroupeDepassePasNbMax(new.idGroupe, new.idEtudiant);
end|

create or replace trigger nbEtuGroupeDepassePasNbMaxBeforeUpdate before update on APPARTENIR for each row
begin
    call verifierNbEtudiantsGroupeDepassePasNbMax(new.idGroupe, new.idEtudiant);
end|

delimiter ;