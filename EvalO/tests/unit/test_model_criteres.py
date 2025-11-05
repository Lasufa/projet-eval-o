from EvalO.app import app
from EvalO.model.criteres import Criteres
from EvalO.model.critere import Critere
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.obtenir_critere import ObtenirCritere
from EvalO.model.obtenir_critere_groupe import ObtenirCritereGroupe


def test_put_critere_etudiant():
    c = Criteres()
    c1 = Competence("Réaliser"); c1.num_competence = 1
    c2 = Competence("Optimiser"); c2.num_competence = 2
    c3 = Competence("Traiter"); c3.num_competence = 3

    a1 = Apprentissage("Boucles", num_competence=1); a1.num_apprentissage = "A1"
    a2 = Apprentissage("Arbres", num_competence=2); a2.num_apprentissage = "A2"

    c.criteres = {
        c1.get_num_competence(): {a1.get_num_apprentissage(): []},
        c2.get_num_competence(): {a2.get_num_apprentissage(): []},
        c3.get_num_competence(): {}
    }

    with app.app_context():
        critere = Critere("Lisibilité", 10.0, "O", num_apprentissage="A1", num_evaluation=1)
    obtention = ObtenirCritere(id_etudiant=10, id_critere=critere.id_critere, note_critere_etudiant=15)

    critere.relation_obtenir_critere = [obtention]

    Criteres.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a1])
    Criteres.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c1])

    c.put_critere_etudiant_in_criteres(10, critere)

    assert 1 in c.criteres
    assert "A1" in c.criteres[1]
    assert len(c.criteres[1]["A1"]) == 1
    assert c.criteres[1]["A1"][0] is critere
    assert c.criteres[1]["A1"][0].nom_critere == "Lisibilité"


def test_put_critere_groupe():
    c = Criteres()
    c1 = Competence("Réaliser"); c1.num_competence = 1
    c2 = Competence("Optimiser"); c2.num_competence = 2
    c3 = Competence("Traiter"); c3.num_competence = 3

    a1 = Apprentissage("Boucles", num_competence=1); a1.num_apprentissage = "A1"
    a2 = Apprentissage("Arbres", num_competence=2); a2.num_apprentissage = "A2"

    c.criteres = {
        c1.get_num_competence(): {a1.get_num_apprentissage(): []},
        c2.get_num_competence(): {a2.get_num_apprentissage(): []},
        c3.get_num_competence(): {}
    }

    with app.app_context():
        critere = Critere("Structure", 5.0, "N", num_apprentissage="A2", num_evaluation=2)
    obtention_groupe = ObtenirCritereGroupe(id_groupe=20, id_critere=critere.id_critere, note_critere_groupe=14)

    critere.relation_obtenir_critere_groupe = [obtention_groupe]

    Criteres.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a2])
    Criteres.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c2])

    c.put_critere_groupe_in_criteres(20, critere)

    assert 2 in c.criteres
    assert "A2" in c.criteres[2]
    assert len(c.criteres[2]["A2"]) == 1
    assert c.criteres[2]["A2"][0] is critere
    assert c.criteres[2]["A2"][0].nom_critere == "Structure"
    print(c.get_criteres())
