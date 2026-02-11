create or replace table COMPETENCE(
    num_competence int primary key auto_increment,
    nom_competence varchar(20) default ''
);

create or replace table APPRENTISSAGE(
    num_apprentissage varchar(10) primary key,
    desc_apprentissage varchar(200) default '',
    num_competence int,
    cree_par_enseignant boolean
);

create or replace table RESSOURCE(
    id_ressource int primary key auto_increment,
    nom_ressource varchar(100) default '',
    promo_cible int check (promo_cible between 1 and 3),
    est_sae boolean default false,
    est_en_groupe boolean default false,
    semestre_ressource int check (semestre_ressource between 1 and 6)
);

create or replace table EVALUATION(
    num_evaluation int primary key auto_increment,
    nom_evaluation varchar(50) default '',
    description_evaluation varchar(100) default '',
    date_creation date default null,
    coef_evaluation decimal(4, 2) default 1 check (coef_evaluation>0),
    git_demande boolean default false,
    id_ressource int
);

create or replace table ETUDIANT(
    id_etudiant int primary key auto_increment,
    nom_etudiant varchar(30) default '',
    prenom_etudiant varchar(30) default '',
    annee_but int check (annee_but between 1 and 3),
    mot_de_passe varchar(100) default ''
);

create or replace table ENSEIGNANT(
    id_enseignant int primary key,
    nom_enseignant varchar(30) default '',
    prenom_enseignant varchar(30) default '',
    mot_de_passe varchar(100) default''
);

create or replace table GROUPE(
    id_groupe int primary key auto_increment,
    nom_groupe varchar(100),
    note_git decimal(4, 2) default null check (note_git >= 0 and note_git <= 20),
    note_groupe decimal(4, 2) default 0 check (note_groupe >= 0 and note_groupe <= 20),
    nb_etu_max_groupe int default 2 check (nb_etu_max_groupe>=2),
    lien_git varchar(100),
    num_evaluation int
);

-- Entités faibles dépendant de EVALUATION

create or replace table CRITERE(
    id_critere int,
    num_evaluation int,
    nom_critere varchar(100) default '',
    num_apprentissage varchar(10),
    bareme_critere decimal(4, 2) default 0 check (bareme_critere >= 0 and bareme_critere <= 20),
    mode_evaluation enum('individuel', 'groupe', 'mixte') not null default 'mixte',
    primary key(id_critere, num_evaluation)
);

create or replace table BONUS(
    id_bonus int,
    num_evaluation int,
    description_bonus varchar(100) default '',
    bareme_bonus decimal(4, 2) default 0 check (bareme_bonus >= 0 and bareme_bonus <= 20),
    mode_evaluation enum('individuel', 'groupe', 'mixte') not null default 'mixte',
    primary key(id_bonus, num_evaluation)
);

create or replace table LIVRABLE(
    id_livrable int,
    num_evaluation int,
    description_livrable varchar(100),
    bareme_livrable decimal(4, 2) default 0 check (bareme_livrable >= 0 and bareme_livrable <= 20),
    mode_evaluation enum('individuel', 'groupe', 'mixte') not null default 'mixte',
    primary key(id_livrable, num_evaluation)
);

-- Tables associations

create or replace table POSSEDER(
    num_competence int,
    id_ressource int,
    coeff_ressource int default 1 check (coeff_ressource>0),
    primary key(num_competence, id_ressource)
);

create or replace table OBTENIR_CRITERE_GROUPE(
    id_critere int,
    num_evaluation int,
    id_groupe int,
    note_critere_groupe decimal(4, 2) check (note_critere_groupe >= 0 and note_critere_groupe <= 20),
    primary key(id_critere, num_evaluation, id_groupe)
);

create or replace table REMPLIR(
    num_evaluation int,
    id_etudiant int,
    id_enseignant int,
    note_individuelle_choisi enum('groupe', 'individuelle', 'equitable') not null default 'individuelle',
    primary key(num_evaluation, id_etudiant, id_enseignant)
);

create or replace table OBTENIR_CRITERE(
    id_critere int,
    num_evaluation int,
    id_etudiant int,
    note_critere_etudiant decimal(4, 2) check (note_critere_etudiant >= 0 and note_critere_etudiant <= 20),
    feedback_critere varchar(500),
    primary key(id_critere, num_evaluation, id_etudiant)
);

create or replace table OBTENIR_BONUS_GROUPE(
    id_bonus int,
    id_groupe int,
    note_bonus_groupe decimal(4, 2) check (note_bonus_groupe >= 0 and note_bonus_groupe <= 20),
    primary key(id_bonus, id_groupe)
);

create or replace table OBTENIR_BONUS(
    id_bonus int,
    id_etudiant int,
    note_bonus_etudiant decimal(4, 2) check (note_bonus_etudiant >= 0 and note_bonus_etudiant <= 20),
    primary key(id_bonus, id_etudiant)
);

create or replace table OBTENIR_TOTAL(
    num_evaluation int,
    id_etudiant int,
    note_etu decimal(4, 2) check (note_etu >= 0 and note_etu <= 20),
    note_git decimal(4, 2) check (note_git >= 0 and note_git <= 20),
    note_auto_eval decimal(4, 2) check (note_auto_eval >= 0 and note_auto_eval <= 20),
    primary key(num_evaluation, id_etudiant)
);

create or replace table OBTENIR_LIVRABLE_GROUPE(
    id_groupe int,
    id_livrable int,
    note_livrable_groupe decimal(4, 2) check (note_livrable_groupe >= 0 and note_livrable_groupe <= 20),
    primary key(id_groupe, id_livrable)
);

create or replace table OBTENIR_LIVRABLE(
    id_livrable int,
    id_etudiant int,
    note_livrable_etudiant decimal(4, 2) check (note_livrable_etudiant >= 0 and note_livrable_etudiant <= 20),
    primary key(id_livrable, id_etudiant)
);

create or replace table RECEVOIR(
    num_evaluation int,
    id_etudiant int,
    note_finale decimal(4, 2) check (note_finale >= 0 and note_finale <= 20),
    feedback varchar(500),
    primary key(num_evaluation, id_etudiant)
);

create or replace table APPARTENIR(
    id_etudiant int,
    id_groupe int,
    primary key(id_etudiant, id_groupe)
);

alter table APPRENTISSAGE add foreign key (num_competence) references COMPETENCE (num_competence);
alter table EVALUATION add foreign key (id_ressource) references RESSOURCE (id_ressource);
alter table GROUPE add foreign key (num_evaluation) references  EVALUATION (num_evaluation);
alter table CRITERE add foreign key (num_apprentissage) references APPRENTISSAGE (num_apprentissage);
alter table CRITERE add foreign key (num_evaluation) references EVALUATION (num_evaluation);
alter table BONUS add foreign key (num_evaluation) references EVALUATION (num_evaluation);
alter table LIVRABLE add foreign key (num_evaluation) references EVALUATION (num_evaluation);
alter table POSSEDER add foreign key (num_competence) references COMPETENCE (num_competence);
alter table POSSEDER add foreign key (id_ressource) references RESSOURCE (id_ressource);
alter table OBTENIR_CRITERE_GROUPE add foreign key (id_critere, num_evaluation) references CRITERE (id_critere, num_evaluation);
alter table OBTENIR_CRITERE_GROUPE add foreign key (id_groupe) references GROUPE (id_groupe);
alter table REMPLIR add foreign key (num_evaluation) references EVALUATION (num_evaluation);
alter table REMPLIR add foreign key (id_enseignant) references ENSEIGNANT (id_enseignant);
alter table REMPLIR add foreign key (id_etudiant) references ETUDIANT (id_etudiant);
alter table OBTENIR_CRITERE add foreign key (id_critere, num_evaluation) references CRITERE (id_critere, num_evaluation);
alter table OBTENIR_CRITERE add foreign key (id_etudiant) references ETUDIANT (id_etudiant);
alter table OBTENIR_BONUS_GROUPE add foreign key (id_bonus) references BONUS (id_bonus);
alter table OBTENIR_BONUS_GROUPE add foreign key (id_groupe) references GROUPE (id_groupe);
alter table OBTENIR_BONUS add foreign key (id_bonus) references BONUS (id_bonus);
alter table OBTENIR_BONUS add foreign key (id_etudiant) references ETUDIANT (id_etudiant);
alter table OBTENIR_TOTAL add foreign key (num_evaluation) references EVALUATION (num_evaluation);
alter table OBTENIR_TOTAL add foreign key (id_etudiant) references ETUDIANT (id_etudiant);
alter table OBTENIR_LIVRABLE_GROUPE add foreign key (id_livrable) references LIVRABLE (id_livrable);
alter table OBTENIR_LIVRABLE_GROUPE add foreign key (id_groupe) references GROUPE (id_groupe);
alter table OBTENIR_LIVRABLE add foreign key (id_livrable) references LIVRABLE (id_livrable);
alter table OBTENIR_LIVRABLE add foreign key (id_etudiant) references ETUDIANT (id_etudiant);
alter table RECEVOIR add foreign key (num_evaluation) references EVALUATION (num_evaluation);
alter table RECEVOIR add foreign key (id_etudiant) references ETUDIANT (id_etudiant);
alter table APPARTENIR add foreign key (id_groupe) references GROUPE (id_groupe);
alter table APPARTENIR add foreign key (id_etudiant) references ETUDIANT (id_etudiant);