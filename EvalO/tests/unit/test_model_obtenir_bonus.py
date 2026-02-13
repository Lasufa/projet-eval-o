# from EvalO.model.obtenir_bonus import ObtenirBonus


# def test_obtenir_bonus_init():
#     ob = ObtenirBonus(id_etudiant=1, id_bonus=2, note_bonus_etudiant=3.5)

#     assert ob.get_id_etudiant() == 1
#     assert ob.get_id_bonus() == 2
#     assert ob.get_note_bonus_etudiant() == 3.5


# def test_get_note_bonus_etudiant():
#     ob = ObtenirBonus(id_etudiant=10, id_bonus=5, note_bonus_etudiant=2.0)

#     assert ob.get_note_bonus_etudiant() == 2.0


# def test_repr_obtenir_bonus():
#     ob = ObtenirBonus(id_etudiant=1, id_bonus=1, note_bonus_etudiant=4.0)

#     rep = repr(ob)

#     assert isinstance(rep, str)
#     assert "NoteBonusEtudiant" in rep
#     assert "4" in rep
