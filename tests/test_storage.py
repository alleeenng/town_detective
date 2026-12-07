import storage as s
import pytest

def test_save_load(tmp_path):
    file = tmp_path / "test_save.json"
    test_data = {"place": "flat", "clues": ["a", "b"]}
    s.save_game(test_data, file)
    loaded = s.load_game(file)
    assert loaded == test_data

@pytest.mark.parametrize("test_state", [
    {"clues": []},
    {"clues": ["a"]},
    {"clues": ["a", "b", "c"], "place": "street"}
])
def test_save_load_params(tmp_path, test_state):
    file = tmp_path / "test_save.json"
    s.save_game(test_state, file)
    loaded = s.load_game(file)
    assert loaded == test_state

def test_bad_json(tmp_path):
    bad_file = tmp_path / "bad.json"
    bad_file.write_text("это не json", encoding="utf-8")
    result = s.load_game(bad_file)
    assert result is None