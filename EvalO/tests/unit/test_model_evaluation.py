from EvalO.model.evaluation import Evaluation
from EvalO.model.recevoir import Recevoir

def test_moyenne_evaluation():
    # --- Création d'une évaluation ---
    eval1 = Evaluation("DS1", "Description DS1", "2025-11-05", 1, False, 0)

    # --- Création des "recevoir" avec des notes ---
    r1 = Recevoir(id_etudiant=1, num_evaluation=1, note_finale=12.0)
    r2 = Recevoir(id_etudiant=2, num_evaluation=1, note_finale=15.0)
    r3 = Recevoir(id_etudiant=3, num_evaluation=1, note_finale=18.0)

    # --- Liaison manuelle à l'évaluation ---
    eval1.relation_recevoir = [r1, r2, r3]

    # --- Calcul de la moyenne ---
    moyenne = eval1.moyenne_evaluation()

    # --- Vérifications ---
    assert moyenne == (12.0 + 15.0 + 18.0) / 3
    assert moyenne == 15.0

    # --- Cas d'une évaluation sans notes ---
    eval2 = Evaluation("DS2", "Description DS2", "2025-11-05", 1, False, 0)
    eval2.relation_recevoir = []

    assert eval2.moyenne_evaluation() is None
