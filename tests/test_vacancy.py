from src.vacancy import Vacancy

def test_vacancy_repr():
    v = Vacancy("Python Developer", 100000, "RUR", 2)
    text = repr(v)
    assert "Python Developer" in text
    assert "100000" in text
    assert "RUR" in text
    assert "2" in text
