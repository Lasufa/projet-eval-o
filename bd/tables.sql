create or replace table COMPETENCE(
    numCompetence int primary key auto_increment,
    nomCompetence varchar(20) default ''
);

create or replace table APPRENTISSAGE(
    numApprentissage varchar(10) primary key,
    descriptionApprentissage varchar(100) default '',
    numCompetence int
);

create or replace table RESSOURCE(
    idRessource int primary key auto_increment,
    nomRessource varchar(50) default '',
    estSAE boolean default false,
    estEnGroupe boolean default false,
    semestreRessource int check (semestreRessource between 1 and 6)
);

create or replace table EVALUATION(
    numEvaluation int primary key auto_increment,
    nomEvaluation varchar(20) default '',
    descriptionEvaluation varchar(100) default '',
    dateCreation date default null,
    promoCible int check (promoCible between 1 and 3),
    coefEvaluation decimal(4, 2) default 1 check (coefEvaluation>0),
    gitDemande boolean default false,
    idRessource int
);

create or replace table ETUDIANT(
    idEtudiant int primary key auto_increment,
    nomEtudiant varchar(30) default '',
    prenomEtudiant varchar(30) default '',
    anneeBUT int check (anneeBUT between 1 and 3)
);

create or replace table ENSEIGNANT(
    idEnseignant int primary key,
    nomEnseignant varchar(30) default '',
    prenomEnseignant varchar(30) default ''
);

create or replace table GROUPE(
    idGroupe int primary key auto_increment,
    nomGroupe varchar(20)
);

-- Entités faibles dépendant de EVALUATION

create or replace table CRITERE(
    idCritere int auto_increment,
    numEvaluation int,
    nomCritere varchar(100) default '',
    numApprentissage varchar(10),
    baremeCritere decimal(4, 2) default 0 check (baremeCritere between 0 and 20),
    critereIndividuel boolean default false,
    primary key(idCritere, numEvaluation)
);

create or replace table BONUS(
    idBonus int auto_increment,
    numEvaluation int,
    descriptionBonus varchar(100) default '',
    baremeBonus decimal(4, 2) default 0 check (baremeBonus between 0 and 20),
    primary key(idBonus, numEvaluation)
);

create or replace table LIVRABLE(
    idLivrable int auto_increment,
    numEvaluation int,
    descriptionLivrable varchar(100),
    baremeLivrable decimal(4, 2) default 0 check (baremeLivrable between 0 and 20),
    primary key(idLivrable, numEvaluation)
);

-- Tables associations

create or replace table POSSEDER(
    numCompetence int,
    idRessource int,
    coeffRessource int default 1 check (coeffRessource>0),
    primary key(numCompetence, idRessource)
);

create or replace table OBTENIR_CRITERE_GROUPE(
    idCritere int,
    idGroupe int,
    noteCritereGroupe decimal(4, 2) check (noteCritereGroupe between 0 and 20),
    primary key(idCritere, idGroupe)
);

create or replace table REMPLIR(
    numEvaluation int,
    idEtudiant int,
    idEnseignant int,
    noteIndividuelleChoisi decimal(4, 2) check (noteIndividuelleChoisi between 0 and 20),
    primary key(numEvaluation, idEtudiant)
);

create or replace table OBTENIR_CRITERE(
    idCritere int,
    idEtudiant int,
    noteCritere decimal(4, 2) check (noteCritere between 0 and 20),
    primary key(idCritere, idEtudiant)
);

create or replace table OBTENIR_BONUS_GROUPE(
    idBonus int,
    idGroupe int,
    noteBonusGroupe decimal(4, 2) check (noteBonusGroupe between 0 and 20),
    primary key(idBonus, idGroupe)
);

create or replace table OBTENIR_BONUS(
    idBonus int,
    idEtudiant int,
    noteBonus decimal(4, 2) check (noteBonus between 0 and 20),
    primary key(idBonus, idEtudiant)
);

create or replace table OBTENIR_TOTAL_GROUPE(
    numEvaluation int,
    idGroupe int,
    noteGroupe decimal(4, 2) check (noteGroupe between 0 and 20),
    nbEtuMaxGroupe int default 2 check (nbEtuMaxGroupe>= 2),
    primary key(numEvaluation, idGroupe)
);

create or replace table OBTENIR_TOTAL(
    numEvaluation int,
    idEtudiant int,
    noteEtu decimal(4, 2) check (noteEtu between 0 and 20),
    noteAutoEvaluation decimal(4, 2) check (noteAutoEvaluation between 0 and 20),
    primary key(numEvaluation, idEtudiant)
);

create or replace table OBTENIR_LIVRABLE_GROUPE(
    idGroupe int,
    idLivrable int,
    noteLivrableGroupe decimal(4, 2) check (noteLivrableGroupe between 0 and 20),
    primary key(idGroupe, idLivrable)
);

create or replace table OBTENIR_LIVRABLE(
    idLivrable int,
    idEtudiant int,
    noteLivrable decimal(4, 2) check (noteLivrable between 0 and 20),
    primary key(idLivrable, idEtudiant)
);

create or replace table RECEVOIR(
    numEvaluation int,
    idEtudiant int,
    noteFinale decimal(4, 2) check (noteFinale between 0 and 20),
    primary key(numEvaluation, idEtudiant)
);

create or replace table ENVOYER(
    numEvaluation int,
    idGroupe int,
    lienGithub varchar(100) default ''
);

create or replace table APPARTENIR(
    idEtudiant int,
    idGroupe int,
    primary key(idEtudiant, idGroupe)
);

alter table APPRENTISSAGE add foreign key (numCompetence) references COMPETENCE (numCompetence);
alter table EVALUATION add foreign key (idRessource) references RESSOURCE (idRessource);
alter table CRITERE add foreign key (numApprentissage) references APPRENTISSAGE (numApprentissage);
alter table CRITERE add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table BONUS add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table LIVRABLE add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table POSSEDER add foreign key (numCompetence) references COMPETENCE (numCompetence);
alter table POSSEDER add foreign key (idRessource) references RESSOURCE (idRessource);
alter table OBTENIR_CRITERE_GROUPE add foreign key (idCritere) references CRITERE (idCritere);
alter table OBTENIR_CRITERE_GROUPE add foreign key (idGroupe) references GROUPE (idGroupe);
alter table REMPLIR add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table REMPLIR add foreign key (idEnseignant) references ENSEIGNANT (idEnseignant);
alter table REMPLIR add foreign key (idEtudiant) references ETUDIANT (idEtudiant);
alter table OBTENIR_CRITERE add foreign key (idCritere) references CRITERE (idCritere);
alter table OBTENIR_CRITERE add foreign key (idEtudiant) references ETUDIANT (idEtudiant);
alter table OBTENIR_BONUS_GROUPE add foreign key (idBonus) references BONUS (idBonus);
alter table OBTENIR_BONUS_GROUPE add foreign key (idGroupe) references GROUPE (idGroupe);
alter table OBTENIR_BONUS add foreign key (idBonus) references BONUS (idBonus);
alter table OBTENIR_BONUS add foreign key (idEtudiant) references ETUDIANT (idEtudiant);
alter table OBTENIR_TOTAL_GROUPE add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table OBTENIR_TOTAL_GROUPE add foreign key (idGroupe) references GROUPE (idGroupe);
alter table OBTENIR_TOTAL add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table OBTENIR_TOTAL add foreign key (idEtudiant) references ETUDIANT (idEtudiant);
alter table OBTENIR_LIVRABLE_GROUPE add foreign key (idLivrable) references LIVRABLE (idLivrable);
alter table OBTENIR_LIVRABLE_GROUPE add foreign key (idGroupe) references GROUPE (idGroupe);
alter table OBTENIR_LIVRABLE add foreign key (idLivrable) references LIVRABLE (idLivrable);
alter table OBTENIR_LIVRABLE add foreign key (idEtudiant) references ETUDIANT (idEtudiant);
alter table RECEVOIR add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table RECEVOIR add foreign key (idEtudiant) references ETUDIANT (idEtudiant);
alter table ENVOYER add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table ENVOYER add foreign key (idGroupe) references GROUPE (idGroupe);
alter table APPARTENIR add foreign key (idGroupe) references GROUPE (idGroupe);
alter table APPARTENIR add foreign key (idEtudiant) references ETUDIANT (idEtudiant);