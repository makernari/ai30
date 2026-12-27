import pytest
from cli import main

def test_offline_saves(tmp_path):
    code = main(["코비", "물병자리", "--offline", "--data", str(tmp_path)])
    assert code == 0
    assert (tmp_path / "history.csv").exists()

def test_wrong_sign(tmp_path):
    with pytest.raises(SystemExit) as error:
        main(["코비", "고양이자리", "--offline", "--data", str(tmp_path)])
    assert error.value.code == 2
