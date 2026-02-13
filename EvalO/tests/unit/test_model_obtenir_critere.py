# from EvalO.model.obtenir_critere import ObtenirCritere


# def test_init_obtenir_critere():
#     obt = ObtenirCritere(1, 10, 15, 1)

#     assert obt.get_id_etudiant() == 1
#     assert obt.get_id_critere() == 10
#     assert obt.get_note_critere_etudiant() == 15


# def test_get_id_etudiant():
#     obt = ObtenirCritere(2, 20, 12, 1)

#     assert obt.get_id_etudiant() == 2


# def test_get_note_critere_etudiant():
#     obt = ObtenirCritere(3, 30, 18, 5)

#     assert obt.get_note_critere_etudiant() == 18


# def test_repr_obtenir_critere():
#     obt = ObtenirCritere(42, 5, 10, 2)

#     rep = repr(obt)
#     assert isinstance(rep, str)
#     assert "Note Etudiant" in rep
#     assert "42" in rep
