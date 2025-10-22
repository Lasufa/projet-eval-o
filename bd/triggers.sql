delimiter |
create or replace trigger etudiantsGroupeMemePromo before insert on APPARTENIR for each row
begin
    declare messageErreur varchar(200);
    declare promoGroupe int;
    declare promoEtu int;
    declare nomEtu varchar(30) default '';
    declare prenomEtu varchar(30) default '';
    declare nomG varchar(20) default '';
    declare nbEtuDansGroupe int default 0;
    select count(idEtudiant) into nbEtuDansGroupe from APPARTENIR where idGroupe=new.idGroupe;
    if nbEtuDansGroupe>0 then
        select anneeBUT into promoGroupe from ETUDIANT join APPARTENIR a where a.idGroupe=new.idGroupe order by a.idEtudiant limit 1;
        select anneeBUT, nomEtudiant, prenomEtudiant into promoEtu, nomEtu, prenomEtu from ETUDIANT where idEtudiant=new.idEtudiant;
        if promoGroupe!=promoEtu then
            select nomGroupe into nomG from GROUPE where idGroupe=new.idGroupe;
            set messageErreur=concat("L'étudiant ", prenomEtu, " ", nomEtu, " n'est pas dans la même promotion que le groupe ", nomG);
            signal SQLSTATE '45000' set MESSAGE_TEXT=messageErreur;
        end if;
    end if;
end|

delimiter ;