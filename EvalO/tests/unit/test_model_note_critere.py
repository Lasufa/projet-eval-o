# import pytest
# from EvalO.model.note_critere import NoteCritere


# def test_note_critere_init():
#     nc = NoteCritere()

#     assert nc.get_id_groupe() is None
#     assert nc.get_note_groupe() is None
#     assert nc.get_notes_etudiants() == {}


# def test_note_critere_init_with_values():
#     nc = NoteCritere(id_groupe=1, note_groupe=15.0)

#     assert nc.get_id_groupe() == 1
#     assert nc.get_note_groupe() == 15.0
#     assert isinstance(nc.get_notes_etudiants(), dict)


# def test_put_and_get_note_etudiant():
#     nc = NoteCritere()

#     nc.put_note_etudiant(1, 12.5)
#     nc.put_note_etudiant(2, 18.0)

#     assert nc.get_note_etudiant(1) == 12.5
#     assert nc.get_note_etudiant(2) == 18.0


# def test_put_note_etudiant_overwrite():
#     """
#     Vérifie qu'une note existante est écrasée
#     """
#     nc = NoteCritere()

#     nc.put_note_etudiant(1, 10.0)
#     nc.put_note_etudiant(1, 15.0)

#     assert nc.get_note_etudiant(1) == 15.0


# def test_get_note_groupe():
#     nc = NoteCritere(id_groupe=3, note_groupe=14.0)

#     assert nc.get_note_groupe() == 14.0


# def test_get_note_etudiant_key_error():
#     """
#     Accès à un étudiant inexistant → KeyError attendu
#     """
#     nc = NoteCritere()

#     assert nc.get_note_etudiant(1)==0
