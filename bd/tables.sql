create or replace table ACTIVITEGIT(
    numActivite int primary key,
    descriptionActivite varchar(100)
);

create or replace table ETUDIANT(
    idEtudiant int primary key,
    nomEtudiant varchar(30),
    prenomEtudiant varchar(40),
    anneeBUT int check (anneeBUT between 1 and 3)
);

create or replace table GROUPE(
    idGroupe int primary key,
    nomGroupe varchar(20)
);

create or replace table ENSEIGNANT(
    idEnseignant int primary key,
    nomEnseignant varchar(30),
    prenomEnseignant varchar(40)
);

create or replace table GRILLE(
    idGrille int primary key
);

create or replace table EVALUATION(
    numEvaluation int primary key,
    descriptionEvaluation varchar(100),
    bareme int -- Peut être à changer
);

create or replace table BONUS(
    numEvaluation int,
    idBonus int,
    fonctionnalite varchar(50),
    baremeBonus int,
    noteBonus int check (noteBonus>=0),
    primary key(numEvaluation, idBonus)
);

create or replace table COMPETENCE(
    numCompetence int primary key,
    nomCompetence varchar(20)
);

create or replace table APPRENTISSAGE(
    numApprentissage varchar(10) primary key,
    descriptionApprentissage varchar(100)
);

create or replace table CRITERE(
    numApprentissage varchar(10),
    idCritere int,
    nomCritere varchar(30),
    ponderation int,
    primary key(numApprentissage, idCritere)
);

create or replace table RESSOURCE(
    idRessource int primary key,
    nomRessource varchar(30),
    estSAE boolean 
);

create or replace table ELEMENT(
    numElement int primary key,
    descriptionElement varchar(100)
);

create or replace table ASSOCIER_AU_COUPLE_CS_ACS(
    numCompetence int,
    numApprentissage varchar(10),
    numEvaluation int,
    consignes varchar(500),
    commentaires varchar(200),
    coef decimal(4,2),
    primary key(numCompetence, numApprentissage, numEvaluation)
);

create or replace table ASSOCIER_AU_GROUPE(
    numEvaluation int,
    idGroupe int,
    idGrille int,
    sousTotalEvaluation decimal(4, 2),
    sousTotalBonus decimal(4, 2),
    noteTotale decimal(4, 2) check (noteTotale between 0 and 20),
    primary key(numEvaluation, idGroupe, idGrille)
);

create or replace table APPARTENIR(
    idGroupe int,
    idEtudiant int,
    noteEtu decimal(4, 2) check (noteEtu between 0 and 20),
    primary key(idGroupe, idEtudiant)
);

alter table BONUS add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table CRITERE add foreign key (numApprentissage) references APPRENTISSAGE (numApprentissage);
alter table ASSOCIER_AU_COUPLE_CS_ACS add foreign key (numCompetence) references COMPETENCE (numCompetence);
alter table ASSOCIER_AU_COUPLE_CS_ACS add foreign key (numApprentissage) references APPRENTISSAGE (numApprentissage);
alter table ASSOCIER_AU_COUPLE_CS_ACS add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table ASSOCIER_AU_GROUPE add foreign key (numEvaluation) references EVALUATION (numEvaluation);
alter table ASSOCIER_AU_GROUPE add foreign key (idGroupe) references GROUPE (idGroupe);
alter table ASSOCIER_AU_GROUPE add foreign key (idGrille) references GRILLE (idGrille);
alter table APPARTENIR add foreign key (idGroupe) references GROUPE (idGroupe);
alter table APPARTENIR add foreign key (idEtudiant) references ETUDIANT (idEtudiant);