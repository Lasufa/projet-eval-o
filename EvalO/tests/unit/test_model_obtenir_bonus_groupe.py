import pytest
from EvalO.model.obtenir_bonus_groupe import ObtenirBonusGroupe


def test_init_and_get_note_bonus_groupe():
    obt = ObtenirBonusGroupe(
        id_groupe=1,
        id_bonus=2,
        note_bonus_groupe=3.5
    )

    assert obt.id_groupe == 1
    assert obt.id_bonus == 2
    assert obt.note_bonus_groupe == 3.5
    assert obt.get_note_bonus_groupe() == 3.5


def test_repr_obtenir_bonus_groupe():
    obt = ObtenirBonusGroupe(
        id_groupe=10,
        id_bonus=20,
        note_bonus_groupe=4.0
    )

    rep = repr(obt)
    assert isinstance(rep, str)
    assert "NoteBonusGroupe" in rep
    assert "4" in rep
