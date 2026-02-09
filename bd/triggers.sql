delimiter |

create or replace trigger etudiantsGroupeMemePromoBeforeInsert before insert on APPARTENIR for each row
begin
    call verifierEtudiantsGroupeMemePromo(new.id_etudiant, new.id_groupe);
end|

create or replace trigger etudiantsGroupeMemePromoBeforeUpdate before update on APPARTENIR for each row
begin
    call verifierEtudiantsGroupeMemePromo(new.id_etudiant, new.id_groupe);
end|

create or replace trigger evaluationAvecEtudiantsMemePromoBeforeInsert before insert on RECEVOIR for each row
begin
    call verifierEvaluationAvecEtudiantsMemePromo(new.id_etudiant, new.num_evaluation);
end|

create or replace trigger evaluationAvecEtudiantsMemePromoBeforeUpdate before update on RECEVOIR for each row
begin
    call verifierEvaluationAvecEtudiantsMemePromo(new.id_etudiant, new.num_evaluation);
end|

create or replace trigger nbEtuGroupeDepassePasNbMaxBeforeInsert before insert on APPARTENIR for each row
begin
    call verifierNbEtudiantsGroupeDepassePasNbMax(new.id_groupe, new.id_etudiant);
end|

create or replace trigger nbEtuGroupeDepassePasNbMaxBeforeUpdate before update on APPARTENIR for each row
begin
    call verifierNbEtudiantsGroupeDepassePasNbMax(new.id_groupe, new.id_etudiant);
end|

delimiter ;