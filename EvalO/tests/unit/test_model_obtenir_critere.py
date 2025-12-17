import pytest
from EvalO.model.obtenir_critere import ObtenirCritere


def test_init_obtenir_critere():
    obt = ObtenirCritere(
        id_etudiant=1,
        id_critere=10,
        note_critere_etudiant=15
    )

    assert obt.get_id_etudiant() == 1
    assert obt.get_id_critere() == 10
    assert obt.get_note_critere_etudiant() == 15


def test_get_id_etudiant():
    obt = ObtenirCritere(
        id_etudiant=2,
        id_critere=20,
        note_critere_etudiant=12
    )

    assert obt.get_id_etudiant() == 2


def test_get_note_critere_etudiant():
    obt = ObtenirCritere(
        id_etudiant=3,
        id_critere=30,
        note_critere_etudiant=18
    )

    assert obt.get_note_critere_etudiant() == 18


def test_repr_obtenir_critere():
    obt = ObtenirCritere(
        id_etudiant=42,
        id_critere=5,
        note_critere_etudiant=10
    )

    rep = repr(obt)
    assert isinstance(rep, str)
    assert "Note Etudiant" in rep
    assert "42" in rep
