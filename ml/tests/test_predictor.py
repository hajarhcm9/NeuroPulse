import pytest

from predictor import EpilepsyPredictor


@pytest.fixture(scope="module")
def predictor():
    return EpilepsyPredictor()


def test_resultat_valide(predictor):
    resultat = predictor.predict(40.0)
    assert 0.0 <= resultat["probability"] <= 1.0
    assert isinstance(resultat["is_seizure"], bool)


def test_entree_invalide(predictor):
    assert "error" in predictor.predict("abc")


def test_modele_absent(tmp_path):
    with pytest.raises(FileNotFoundError):
        EpilepsyPredictor(tmp_path / "absent.h5")
