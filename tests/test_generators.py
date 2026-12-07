import logic as l
import pytest

def test_get_all_clues(): 
    result = l.get_all_clues()
    assert None not in result and len(result)>0

@pytest.mark.parametrize("mock_interviewed", [
    set(),
    {"petrov"},
    set(l.gd.SUSPECTS),
])
def test_uninterviewed(mock_interviewed):
    l.gd.interviewed = mock_interviewed
    result = l.get_uninterviewed_witnesses()
    for name in mock_interviewed:
        assert name not in result

def test_get_suspect_status():
    few_clues = ["1"]
    many_clues = ["1", "2", "3"]
    statuses_few = l.get_suspect_status(few_clues)
    statuses_many = l.get_suspect_status(many_clues)
    for status in statuses_few:
        assert "виновен" not in status
    for status in statuses_many:
        assert "виновен" in status

def test_clue_descriptions():
    input_clues = ["нож", "записка"]
    expected = ["Улика: нож", "Улика: записка"]
    result = l.get_clue_descriptions(input_clues)
    assert result == expected