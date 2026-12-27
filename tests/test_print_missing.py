import pytest

from utils import NATIVE_TOXENV, TOX4, modify_config, tox


@pytest.mark.parametrize("key", ["deps", "extras"])
def test_print_missing_setting(projdir, tmp_path, key):
    with modify_config(projdir / "tox.ini") as config:
        del config["testenv"][key]

    output = tmp_path / key
    tox("-e", NATIVE_TOXENV, f"--print-{key}-to", str(output))

    # tox 4 includes tox itself even without any test dependencies.
    expected = ["tox"] if TOX4 and key == "deps" else []
    assert output.read_text().split() == expected
