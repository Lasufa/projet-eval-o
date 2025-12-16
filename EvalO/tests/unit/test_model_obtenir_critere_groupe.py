import pytest

# -------------------------
# Fakes / Mocks
# -------------------------

class FakeGroupe:
    def __init__(self, id_groupe):
        self.id_groupe = id_groupe
    def get_id_groupe(self):
        return self.id_groupe

class FakeObtenirCritereGroupe:
    def __init__(self, id_groupe, id_critere, note_critere_groupe, groupes=None):
        self.id_groupe = id_groupe
        self.id_critere = id_critere
        self.note_critere_groupe = note_critere_groupe
        self.relation_groupe = groupes or []

    def get_id_groupe(self):
        return self.id_groupe

    def get_note_critere_groupe(self):
        return self.note_critere_groupe

    def get_groupe_in_list(self, id_groupe):
        for g in self.relation_groupe:
            if g.get_id_groupe() == id_groupe:
                return g
        return None

    def __repr__(self):
        return f"<Note Groupe {self.id_groupe}>"

class FakeObtenirBonusGroupe:
    def __init__(self, id_groupe, note_bonus_groupe):
        self.id_groupe = id_groupe
        self.note_bonus_groupe = note_bonus_groupe
    def get_id_groupe(self):
        return self.id_groupe
    def get_note_bonus_groupe(self):
        return self.note_bonus_groupe

class FakeObtenirCritere:
    def __init__(self, id_etudiant, id_critere, note_critere_etudiant):
        self.id_etudiant = id_etudiant
        self.id_critere = id_critere
        self.note_critere_etudiant = note_critere_etudiant
    def get_id_etudiant(self):
        return self.id_etudiant
    def get_note_critere_etudiant(self):
        return self.note_critere_etudiant
    def __repr__(self):
        return f"<Note Etudiant {self.id_etudiant}>"

class FakeObtenirBonus:
    def __init__(self, id_etudiant, id_bonus, note_bonus_etudiant):
        self.id_etudiant = id_etudiant
        self.id_bonus = id_bonus
        self.note_bonus_etudiant = note_bonus_etudiant
    def get_note_bonus_etudiant(self):
        return self.note_bonus_etudiant
    def __repr__(self):
        return f"<NoteBonusEtudiant {int(self.note_bonus_etudiant)}>"

class FakeNoteCritere:
    def __init__(self, id_groupe=None, note_groupe=None):
        self.id_groupe = id_groupe
        self.note_groupe = note_groupe
        self.notes_etudiants = {}
    def get_note_groupe(self):
        return self.note_groupe
    def put_note_etudiant(self, id_etudiant, note):
        self.notes_etudiants[id_etudiant] = note
    def get_note_etudiant(self, id_etudiant):
        if id_etudiant not in self.notes_etudiants:
            raise KeyError(f"Etudiant {id_etudiant} non trouvé")
        return self.notes_etudiants[id_etudiant]

# -------------------------
# Fixtures
# -------------------------

@pytest.fixture
def obt_critere_groupe():
    g1 = FakeGroupe(1)
    g2 = FakeGroupe(2)
    return FakeObtenirCritereGroupe(1, 10, 15, groupes=[g1, g2])

@pytest.fixture
def obt_bonus_groupe():
    return FakeObtenirBonusGroupe(1, 8)

# -------------------------
# Tests ObtenirCritere
# -------------------------

def test_obtenir_critere_init_and_methods():
    oc = FakeObtenirCritere(1, 10, 12)
    assert oc.get_id_etudiant() == 1
    assert oc.get_note_critere_etudiant() == 12
    assert repr(oc) == "<Note Etudiant 1>"

# -------------------------
# Tests ObtenirCritereGroupe
# -------------------------

def test_get_groupe_in_list_found(obt_critere_groupe):
    groupe = obt_critere_groupe.get_groupe_in_list(1)
    assert groupe is not None
    assert groupe.get_id_groupe() == 1

def test_get_groupe_in_list_not_found(obt_critere_groupe):
    groupe = obt_critere_groupe.get_groupe_in_list(99)
    assert groupe is None

def test_obtenir_critere_groupe_repr_and_getters(obt_critere_groupe):
    obt = obt_critere_groupe
    assert obt.get_id_groupe() == 1
    assert obt.get_note_critere_groupe() == 15
    assert repr(obt) == "<Note Groupe 1>"

def test_obtenir_critere_groupe_get_id_groupe(obt_critere_groupe):
    obt = obt_critere_groupe
    assert obt.get_id_groupe() == 1  # Test explicite du getter

# -------------------------
# Tests ObtenirBonus
# -------------------------

def test_obtenir_bonus_init_and_methods():
    ob = FakeObtenirBonus(1, 5, 12.5)
    assert ob.get_note_bonus_etudiant() == 12.5
    assert repr(ob) == "<NoteBonusEtudiant 12>"

# -------------------------
# Tests ObtenirBonusGroupe
# -------------------------

def test_obtenir_bonus_groupe_getters(obt_bonus_groupe):
    obg = obt_bonus_groupe
    assert obg.get_id_groupe() == 1
    assert obg.get_note_bonus_groupe() == 8

def test_obtenir_bonus_groupe_get_id(obt_bonus_groupe):
    obg = obt_bonus_groupe
    assert obg.get_id_groupe() == 1  # Test explicite du getter

# -------------------------
# Tests NoteCritere
# -------------------------

def test_note_critere_put_get():
    nc = FakeNoteCritere(1, 10)
    assert nc.get_note_groupe() == 10
    nc.put_note_etudiant(1, 12)
    nc.put_note_etudiant(2, 15)
    assert nc.get_note_etudiant(1) == 12
    assert nc.get_note_etudiant(2) == 15

def test_note_critere_empty_dict():
    nc = FakeNoteCritere()
    with pytest.raises(KeyError):
        nc.get_note_etudiant(99)
