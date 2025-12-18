from EvalO.app import db, app
from EvalO.model.bonus import Bonus


def test_bonus_init(testapp):
    with testapp.app_context():
        b = Bonus("Bonus Test", 10.0, 1)

        assert b.get_description_bonus() == "Bonus Test"
        assert b.get_bareme_bonus() == 10.0
        assert b.get_num_evaluation() == 1
        assert isinstance(b.id_bonus, int)


def test_bonus_repr(testapp):
    with testapp.app_context():
        b = Bonus("Bonus Test", 10.0, 1)
        assert repr(b) == "<Bonus Bonus Test>"


def test_bonus_db(testapp):
    with testapp.app_context():
        b = Bonus("DB Test Bonus", 5.0, 2)
        db.session.add(b)
        db.session.commit()

        found = db.session.query(Bonus).first()
        assert found is not None
        assert found.get_description_bonus() == "DB Test Bonus"
        assert found.get_bareme_bonus() == 5.0
        assert found.get_num_evaluation() == 2
        assert isinstance(found.get_id_bonus(), int)
